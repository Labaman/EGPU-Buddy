"""Simulate the AMD session, DRM calls and pipe lifetime. Never open a GPU."""
import contextlib
import io
import os
from pathlib import Path
import re
import stat
import subprocess
import sys
import tempfile
import unittest
from unittest.mock import patch, Mock

SBIN = Path(__file__).resolve().parents[1] / "system/usr/local/sbin"
HELPER = SBIN / "egpu-crtc-off.py"


class Panel(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.root = Path(tmp.name)
        self.apu = "sys/class/drm/card13"
        self.panel = self.apu + "-eDP-2"
        self.dock = "sys/class/drm/card7"
        self.ext = self.dock + "-DP-8"
        self.write("etc/nv-egpu-buddy/track", "stable")
        self.write("etc/os-release", "ID=bazzite")
        self.write("etc/nv-egpu-buddy/gpu-vendor", "amd")
        self.write(self.panel + "/status", "connected")
        for card in (self.apu, self.dock):
            self.write(card + "/device/uevent", "DRIVER=amdgpu")
        self.write(self.panel + "/connector_id", "76")
        self.write(self.ext + "/status", "connected")
        self.write(self.dock + "/device/removable", "removable")
        self.write(self.dock + "/device/vendor", "0x1002")
        self.write(self.dock + "/device/device", "0x7590")
        self.write(self.apu + "/device/vendor", "0x1002")
        self.write(self.apu + "/device/device", "0x15bf")
        self.power(self.panel, True)
        self.power(self.ext, True)
        self.log = "opening DRM node '/dev/dri/card7'\nselecting connector DP-8"
        self.modes = "Encoders:\n82 94 DAC\nConnectors:\n76 82 connected eDP-2"
        self.children = []

    def write(self, name, data):
        p = self.root / name
        p.parent.mkdir(parents=True, exist_ok=True)
        p.write_text(data + "\n")

    def power(self, name, on):
        self.write(name + "/dpms", "On" if on else "Off")
        self.write(name + "/enabled", "enabled" if on else "disabled")

    def redirect(self, text):
        return re.sub(r"/(?:etc|sys|run|proc)/", lambda m: str(self.root) + m[0], text)

    def simulate(self, event="detach"):
        def launch(args, stdin):
            self.assertEqual(args[-3:], ["/dev/dri/card13", "94", "--hold-pipe"])
            self.assertEqual(stdin, subprocess.PIPE)
            child = Mock()
            child.poll.return_value = None
            self.children.append(child)
            self.power(self.panel, False)
            return contextlib.nullcontext(child)

        def tick(delay):
            nonlocal event
            if len(self.children) > 3:
                self.fail("unbounded retry")
            if delay == .4:
                if event == "sleep":
                    self.power(self.ext, False)
                    event = "wake"
                elif event == "touch":
                    self.write("run/egpu-touchpad-picture", "")
                elif event == "loss":
                    self.write(self.ext + "/status", "disconnected")
                else:
                    self.write("egpu-detach-mode", "")
            elif event == "wake":
                self.children[0].stdin.close.assert_called_once()
                self.power(self.ext, True)
                self.power(self.panel, True)
                event = "detach"

        env = dict(XDG_RUNTIME_DIR=str(self.root), INVOCATION_ID="a" * 32)
        with (patch.dict(os.environ, env, clear=True), patch.object(sys, "argv", ["test", "--amd-session"]),
              patch("os.geteuid", return_value=1000), patch("os.access", return_value=True),
              patch("os.getppid", return_value=45), patch("time.sleep", side_effect=tick),
              patch("subprocess.check_output", side_effect=lambda a, **kw: self.log if "journalctl" in a[0] else self.modes),
              patch("subprocess.Popen", side_effect=launch), contextlib.redirect_stdout(io.StringIO()),
              self.assertRaises(SystemExit) as stopped):
            exec(self.redirect(HELPER.read_text()), {"__file__": str(HELPER)})
        self.assertEqual(stopped.exception.code, 0)
        for child in self.children:
            child.stdin.close.assert_called_once()

    def shell(self, script, *args, **values):
        # Commands that could operate on the system are replaced with stand-ins.
        stub = """
set -u
sleep(){ :; }
pgrep(){ echo "$PID"; }
fuser(){ return 1; }
log(){ echo "$*"; }
systemd-run(){ echo "$*" > "$HOME/unit"; }
modetest(){ echo "$*" >> "$HOME/modes"; }
python3(){ exit 99; }
panel(){ echo "$1" >> "$HOME/calls"; }
"""
        body = self.redirect(script.replace("/usr/local/sbin/egpu-panel ", "panel "))
        self.write("query.py", self.redirect(HELPER.read_text()))
        body = body.replace("/usr/local/sbin/egpu-crtc-off.py", str(self.root / "query.py"))
        env = dict(PATH="/usr/bin:/bin", HOME=str(self.root), PID="452", EGPU_PANEL_FORCE="1", amd_watch="1",
                   DMODE=str(self.root / "detach"), PENDING=str(self.root / "pending"))
        return subprocess.check_output(["bash", "-c", stub + body, "fixture", *args],
                                       env=env | values, text=True, timeout=4)

    def generic(self, target):
        source = (SBIN / "egpu-generic").read_text()
        functions = source[source.index("amd_pair(){"):source.index("game_mode(){")]
        if target == "watch":
            body = source.split("\npanel-watch)\n")[1].split("\n  ;;")[0]
            return self.shell(functions + body, "panel-watch", "452", "card7", "DP-8", PID=self.pid)
        if target == "detach":
            return self.shell(functions + 'card=card7\n' + source.split('log "start: $bdf ($card)"\n')[1].split("  clear_boot_vga;")[0])
        body = source[source.index('  if amd_pair "$card"; then'):].split("\n  ;;")[0]
        result = self.shell(functions + "g=452; card=card7; oc=DP-8,eDP-2\n" + body)
        unit = self.root / "unit"
        return result + (unit.read_text() if unit.exists() else "")

    def test_nv_track_keeps_original_panel_path(self):
        self.write("etc/nv-egpu-buddy/track", "nv-gpu-buddy")
        self.power(self.panel, False)
        self.assertNotIn("already disabled", self.generic("resume"))
        self.assertNotIn("already disabled", self.shell((SBIN / "egpu-panel").read_text(), "off"))

    def test_wake_guard(self):
        self.pid = "452"
        calls = self.root / "calls"
        self.power(self.panel, False)
        self.assertIn("already disabled", self.generic("resume"))
        self.generic("watch")
        self.power(self.panel, True)
        self.assertIn("panel-watch 452 card7 DP-8", self.generic("resume"))
        self.pid = "453"
        self.generic("watch")
        self.pid = "452"
        for marker in ["detach", "pending", "run/egpu-touchpad-picture"]:
            self.write(marker, "")
            self.generic("watch")
            (self.root / marker).unlink()
        self.power(self.ext, False)
        self.generic("watch")
        self.assertFalse(calls.exists())
        self.power(self.ext, True)
        self.generic("watch")
        self.assertEqual(calls.read_text().splitlines(), ["off"] * 10)

    def test_lost_dock_does_not_trigger_legacy_watch(self):
        panel = (SBIN / "egpu-panel").read_text()
        self.write(self.ext + "/status", "disconnected")
        self.shell(panel, "off", EGPU_AMD_WATCH="card7-DP-8")
        self.write(self.dock + "/device/removable", "fixed")
        self.shell(panel, "off", EGPU_AMD_WATCH="card7-DP-8")
        self.assertFalse((self.root / "modes").exists())

    def test_watch_does_not_blank_another_apu_output(self):
        self.write(self.apu + "-DP-2/enabled", "enabled")
        brightness = "sys/class/backlight/amdgpu_bl1/brightness"
        self.write(brightness, "86")
        self.shell((SBIN / "egpu-panel").read_text(), "off", EGPU_AMD_WATCH="card7-DP-8")
        self.assertEqual((self.root / brightness).read_text().strip(), "86")

    def test_preserve_brightness_and_restore_on_detach(self):
        panel = (SBIN / "egpu-panel").read_text()
        brightness = "sys/class/backlight/amdgpu_bl1/brightness"
        saved = "run/nvegpu/panel-brightness.amdgpu_bl1"
        self.write(brightness, "86")
        self.power(self.panel, False)
        self.assertIn("already disabled", self.shell(panel, "off"))
        self.assertEqual((self.root / brightness).read_text().strip(), "86")
        self.assertFalse((self.root / saved).exists())
        self.generic("detach")
        self.assertFalse((self.root / "calls").exists())
        self.power(self.panel, True)
        self.shell(panel, "off", EGPU_AMD_WATCH="card7-DP-8")
        self.assertIn("76:DPMS:3", (self.root / "modes").read_text())
        self.assertEqual((self.root / saved).read_text().strip(), "86")
        self.generic("detach")
        self.assertEqual((self.root / "calls").read_text().strip(), "on")
        self.shell(panel, "on")
        self.assertEqual((self.root / brightness).read_text().strip(), "86")
        self.assertFalse((self.root / saved).exists())

    def test_other_hardware_keeps_original_resume(self):
        self.write(self.dock + "/device/vendor", "0x8086")
        self.assertIn("panel-watch", self.generic("resume"))
        self.assertEqual((self.root / "calls").read_text().strip(), "off")

    def test_other_amd_pair_without_dmi(self):
        self.write(self.apu + "/device/device", "0x150e")
        self.write(self.dock + "/device/device", "0x73bf")
        self.simulate()
        self.assertEqual(len(self.children), 1)
        self.assertIn("already disabled", self.generic("resume"))
        self.assertIn("already disabled", self.shell((SBIN / "egpu-panel").read_text(), "off"))

    def test_reject_ambiguous_pair(self):
        for path, value in [(self.apu + "/device/removable", "removable"),
                            (self.panel + "/status", "disconnected"),
                            (self.dock + "/device/vendor", "0x8086"),
                            ("sys/class/drm/card8/device/removable", "removable"),
                            ("sys/class/drm/card13-eDP-3/status", "connected")]:
            with self.subTest(path=path):
                self.write(path, value)
                self.simulate()
                self.assertFalse(self.children)
                (self.root / path).unlink()
        self.write(self.panel + "/status", "connected")

    def test_suspend_resume_detach(self):
        self.simulate("sleep")
        self.assertEqual(len(self.children), 2)

    def test_touch(self):
        self.simulate("touch")
        self.assertEqual(len(self.children), 1)

    def test_disconnect(self):
        self.simulate("loss")
        self.assertEqual(len(self.children), 1)

    def test_ambiguous_crtc(self):
        self.modes = self.modes.replace("Connectors:", "81 94 DAC\nConnectors:")
        self.simulate()
        self.assertFalse(self.children)

    def test_wrong_device_or_stale_log(self):
        self.log += "\nopening DRM node '/dev/dri/card8'"
        self.simulate()
        self.log = self.log.splitlines()[0] + "\nselecting connector DP-8"
        for path, value in [("etc/nv-egpu-buddy/track", "nv-gpu-buddy"),
                            ("etc/os-release", "ID=steamos"), (self.apu + "/device/uevent", "DRIVER=radeon"),
                            ("etc/nv-egpu-buddy/gpu-vendor", "nvidia"), (self.dock + "/device/removable", "fixed"),
                            (self.ext + "/dpms", "Off"), (self.dock + "/device/uevent", "DRIVER=vfio-pci")]:
            old = (self.root / path).read_text()
            self.write(path, value)
            self.simulate()
            self.write(path, old.strip())
        self.assertFalse(self.children)

    def test_hold_rejects_other_installs_before_open(self):
        code = self.redirect(HELPER.read_text())
        argv = ["test", "/dev/dri/card13", "94", "--hold-pipe"]
        for path, value in [("etc/os-release", "ID=steamos"), ("etc/os-release", "ID=cachyos"),
                            ("etc/nv-egpu-buddy/gpu-vendor", "nvidia"),
                            ("etc/nv-egpu-buddy/track", "nv-gpu-buddy"),
                            (self.apu + "/device/uevent", "DRIVER=radeon"),
                            (self.apu + "/device/vendor", "0x8086")]:
            target = self.root / path
            original = target.read_text() if target.exists() else ""
            self.write(path, value)
            with (self.subTest(path=path, value=value), patch.object(sys, "argv", argv),
                  patch("os.geteuid", return_value=1000),
                  patch("os.fstat", return_value=Mock(st_mode=stat.S_IFIFO)),
                  patch("os.open") as opened, self.assertRaises(SystemExit) as stopped):
                exec(code, {})
            opened.assert_not_called()
            self.assertEqual(stopped.exception.code, 1)
            target.write_text(original)

    def test_drop_before_wait_and_cleanup_on_error(self):
        code = self.redirect(HELPER.read_text())
        for hold, fail in [(False, 0), (False, 2), (False, 3), (True, 0), (True, 2), (True, 3)]:
            events = []

            def ioctl(fd, op, *args):
                events.append(op)
                if len(events) == fail:
                    raise OSError("fake failure")

            argv = ["test", "/dev/dri/card13", "94"] + (["--hold-pipe"] if hold else [])
            with (patch.object(sys, "argv", argv), patch("os.geteuid", return_value=1000),
                  patch("os.fstat", return_value=Mock(st_mode=stat.S_IFIFO)),
                  patch("os.open", return_value=99), patch("fcntl.ioctl", side_effect=ioctl),
                  patch("os.read", side_effect=lambda *_: events.append("wait")),
                  patch("os.close", side_effect=lambda *_: events.append("close")),
                  contextlib.redirect_stdout(io.StringIO()),
                  self.assertRaises(OSError) if fail and (hold or fail != 3) else contextlib.nullcontext()):
                exec(code, {})
            self.assertEqual(events[0], 0x641e)
            self.assertEqual(events[2:], [0x641f] + (["wait"] if hold and not fail else []) + ["close"])


if __name__ == "__main__":
    unittest.main()
