"""Simulate the AMD session, DRM calls and pipe lifetime. Never open a GPU."""
import contextlib
import ctypes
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

    def external(self, event="exit", master=True, error=0, log=None, modes=None, source="a"*32,
                 state="", result=(0, 0), dock=None):
        self.write(self.ext + "/connector_id", "103")
        self.write(self.panel + "/status", "connected")
        self.write("var/lib/nvegpu/game-screen", "eDP-2")
        route = ("selecting physical device 'AMD Ryzen Z1 Extreme (RADV PHOENIX)'\n"
                 "opening DRM node '/dev/dri/card13'\nselecting connector eDP-2")
        props = ("70 0 disconnected DP-1 0x0\n   3 DPMS:\n"
                 "103 82 connected DP-8 530x300\n   17 DPMS:\n"
                 "       enums: On=0 Standby=1 Suspend=2 Off=3\n")
        def command(args, **kw):
            if args[0].endswith("pgrep"):
                return "432"
            if args[0].endswith("modetest"):
                self.assertIn("/dev/dri/card7", args)
                if "-p" in args:
                    return state
                self.assertIsNone(dock, "SteamOS must query DPMS on the dock fd")
                return props if modes is None else modes
            self.assertIn("_PID=432", args)
            self.assertIn("_SYSTEMD_INVOCATION_ID=" + "a"*32, args)
            return route if log is None else log

        lib = Mock()
        self.lib = lib
        if dock is not None:
            def connector(fd, conn):
                self.assertEqual((fd, conn), (53, 103))
                if dock == "missing":
                    return None
                c = lib.drmModeGetConnectorCurrent.restype._type_()
                c.id, c.kind, c.number, c.connection = 103, 10, 8, 1
                c.count = 2
                c.props = (ctypes.c_uint32 * 2)(3, 17)
                c.values = (ctypes.c_uint64 * 2)(0, int(dock == "off") * 3)
                if dock == "wrong-port":
                    c.number = 1
                if dock == "unplugged":
                    c.connection = 2
                return ctypes.pointer(c)

            def get_property(fd, pid):
                self.assertEqual(fd, 53)
                if dock == "unreadable":
                    return None
                p = lib.drmModeGetProperty.restype._type_()
                p.id, p.flags, p.count = pid, 8, 4
                p.name = b"DPMS" if pid == 17 or dock == "duplicate" else b"OTHER"
                enum = p.enums._type_
                p.enums = (enum * 4)(*(enum(i, name) for i, name in enumerate(
                    [b"On", b"Standby", b"Suspend", b"Off"])))
                if dock == "bad-enum":
                    p.enums[3].value = 4
                return ctypes.pointer(p)

            lib.drmModeGetConnectorCurrent.side_effect = connector
            lib.drmModeGetProperty.side_effect = get_property
        if state:
            def set_dpms(fd, conn, prop, value):
                self.write(self.ext + "/dpms", "Off" if value else "On")
                return error
            lib.drmModeConnectorSetProperty.side_effect = set_dpms
            lib.drmSetClientCap.return_value = 0
            lib.drmModeAtomicAlloc.return_value = 777
            lib.drmModeAtomicAddProperty.return_value = 0
            lib.drmModeAtomicCommit.side_effect = result
        lib.drmIsMaster.return_value = int(master)
        lib.drmModeConnectorSetProperty.return_value = error
        poll = Mock()
        def wake(delay):
            if not delay:
                return []
            if event == "exit":
                return [(52, 1)]
            if event == "detach":
                self.write("egpu-detach-mode", "")
            elif event == "lost":
                self.write(self.ext + "/status", "disconnected")
            elif event == "panel":
                self.power(self.panel, False)
            else:
                raise OSError("poll error")
            return []
        poll.poll.side_effect = wake
        env = dict(XDG_RUNTIME_DIR=str(self.root), INVOCATION_ID="b"*32,
                   EGPU_GAMESCOPE_INVOCATION=source)
        code = self.redirect(HELPER.read_text()).replace("/var/lib/nvegpu/", str(self.root)+"/var/lib/nvegpu/")
        with (patch.dict(os.environ, env, clear=True), patch.object(sys, "argv", ["test", "--amd-external"]),
              patch("os.geteuid", return_value=1000), patch("os.access", return_value=True),
              patch("os.getppid", return_value=45), patch("time.sleep"), patch("signal.signal"),
              patch("os.pidfd_open", return_value=52), patch("select.poll", return_value=poll),
              patch("ctypes.CDLL", return_value=lib), patch("os.open", return_value=53) as op,
              patch("os.close") as close, patch("subprocess.check_output", side_effect=command),
              contextlib.redirect_stdout(io.StringIO()), self.assertRaises(SystemExit) as stopped):
            exec(code, {"__file__": str(HELPER)})
        self.assertEqual(stopped.exception.code, 0)
        if op.called:
            self.assertEqual(op.call_args.args[0], "/dev/dri/card7")
            self.assertEqual([x.args[0] for x in close.call_args_list], [53, 52])
        return [c.args for c in lib.drmModeConnectorSetProperty.call_args_list]

    @staticmethod
    def pq_frame():
        return ("Encoders:\n82 41 TMDS\nConnectors:\n103 82 connected DP-8 530x300\n"
                "  7 Colorspace:\n    value: 9\n"
                "  8 HDR_OUTPUT_METADATA:\n    value:\n      0000000002" + "01"*27 + "\n"
                "CRTCs:\n41 61 (0,0)\n  71 AMD_CRTC_REGAMMA_TF:\n    value: 10\n"
                "Planes:\n90 0 0\n91 41 61\n  12 type:\n    value: 1\n"
                "  72 AMD_PLANE_DEGAMMA_TF:\n    value: 1\n"
                "  73 AMD_PLANE_SHAPER_TF:\n    value: 8\n"
                "  74 AMD_PLANE_BLEND_TF:\n    value: 3\n"
                "  75 AMD_PLANE_SHAPER_LUT:\n    value:\n" + "      0123456789abcdef\n"*4096 +
                "  76 AMD_PLANE_LUT3D:\n    value:\n" + "      fedcba9876543210\n"*4913)

    def test_steam_dock_dpms(self):
        self.write("etc/os-release", 'ID="steamos"')
        self.write("etc/nv-egpu-buddy/amd-display-test", "")
        self.assertEqual(self.external(dock="ok"), [(53, 103, 17, 3), (53, 103, 17, 0)])
        self.lib.drmModeFreeConnector.assert_called_once()
        self.assertEqual(self.lib.drmModeFreeProperty.call_count, 2)
        self.assertEqual(self.external(dock="ok", event="lost"), [(53, 103, 17, 3)])

    def test_steam_dock_guards(self):
        self.write("etc/os-release", "ID=steamos")
        self.assertEqual(self.external(dock="ok"), [])
        self.write("etc/nv-egpu-buddy/amd-display-test", "")
        self.assertEqual(self.external(dock="ok", master=False), [])
        for fault in ("missing", "wrong-port", "off", "unplugged", "unreadable", "duplicate", "bad-enum"):
            with self.subTest(fault=fault):
                self.assertEqual(self.external(dock=fault), [])

    def test_external_pq_reset(self):
        for result in ((0, 0), (-1, 0), (0, -1)):
            with self.subTest(result=result):
                self.assertEqual(self.external(state=self.pq_frame(), result=result),
                                 [(53, 103, 17, 3), (53, 103, 17, 0)])
                lib = self.lib
                self.assertEqual([x.args for x in lib.drmModeAtomicAddProperty.call_args_list],
                                 [(777, 41, 71, 0)] + [(777, 91, i, 0) for i in range(72, 77)])
                commits = [(53, 777, 256, None)]
                if result[0] == 0:
                    commits.append((53, 777, 0, None))
                self.assertEqual([x.args for x in lib.drmModeAtomicCommit.call_args_list], commits)
                lib.drmModeAtomicFree.assert_called_once_with(777)
                self.assertEqual([x.args for x in lib.drmSetClientCap.call_args_list],
                                 [(53, 3, 1), (53, 3, 0)])

    def test_external_pq_skips_ambiguous_frames(self):
        for before, after in (("connected", "disconnected"), ("DP-8", "DP-9"),
                              ("82 41", "82 42"), ("0000000002", "0000000000"),
                              ("value: 9", "value: 0"), ("value: 10", "value: 0"),
                              ("91 41 61", "92 41 40\n91 41 61"), ("91 41 61", "91 41 60"),
                              ("type:", "unknown:"), ("0123456789abcdef", "01"),
                              ("AMD_PLANE_LUT3D:", "unknown:")):
            with self.subTest(before=before, after=after):
                state = self.pq_frame().replace(before, after, 1)
                self.assertEqual(self.external(state=state), [(53, 103, 17, 3), (53, 103, 17, 0)])
                self.lib.drmSetClientCap.assert_not_called()
                self.lib.drmModeAtomicCommit.assert_not_called()

    def test_external_other_amd_pair(self):
        self.write(self.apu + "/device/device", "0x150e")
        self.write(self.dock + "/device/device", "0x73bf")
        log = ("selecting physical device 'AMD Radeon Graphics (RADV)'\n"
               "opening DRM node '/dev/dri/card13'\nselecting connector eDP-2")
        self.assertEqual(self.external(log=log), [(53, 103, 17, 3), (53, 103, 17, 0)])
        self.assertEqual(self.external(log=log.replace("card13", "card7")), [])
        self.write("sys/class/drm/card8/device/removable", "removable")
        self.assertEqual(self.external(log=log), [])

    def test_external_restore(self):
        for event in ("exit", "error", "panel", "detach"):
            with self.subTest(event=event):
                self.assertEqual(self.external(event), [(53, 103, 17, 3), (53, 103, 17, 0)])
                self.power(self.panel, True)

    def test_external_unplug(self):
        self.assertEqual(self.external("lost"), [(53, 103, 17, 3)])

    def test_external_requires_separate_session_identity(self):
        for source in ("", "bad", "b"*32):
            with self.subTest(source=source):
                self.assertEqual(self.external(source=source), [])

    def test_external_fail_closed(self):
        self.assertEqual(self.external(master=False), [])
        self.assertEqual(self.external(error=-1), [(53, 103, 17, 3)])
        self.assertEqual(self.external(modes="103 82 connected DP-8 0x0\n"), [])
        self.assertEqual(self.external(log="selecting connector eDP-2"), [])
        self.write(self.dock + "-HDMI-A-1/status", "connected")
        self.assertEqual(self.external(), [])

    def test_external_scope(self):
        for path, value in [("etc/nv-egpu-buddy/track", "nv-gpu-buddy"),
                            ("etc/os-release", "ID=steamos"), (self.apu + "/device/uevent", "DRIVER=radeon"),
                            ("etc/nv-egpu-buddy/gpu-vendor", "nvidia"), (self.dock+"/device/removable", "fixed"),
                            (self.ext+"/dpms", "Off"), (self.dock+"/device/vendor", "0x8086")]:
            old = (self.root / path).read_text()
            self.write(path, value)
            self.assertEqual(self.external(), [])
            self.write(path, old.strip())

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
