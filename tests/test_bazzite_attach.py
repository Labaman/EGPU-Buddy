"""Replay the automatic attach decision without calling systemd or opening a GPU."""
from pathlib import Path
import re
import subprocess
import tempfile
import unittest

SOURCE = Path(__file__).resolve().parents[1] / "system/usr/local/sbin/egpu-generic"


class Attach(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.root = Path(tmp.name)
        for name, value in {
            "etc/nv-egpu-buddy/track": "stable", "etc/os-release": "ID=bazzite", "sys/class/dmi/id/product_name": "83N6",
            "sys/class/drm/card12/device/vendor": "0x1002",
            "sys/class/drm/card12/device/device": "0x7590",
            "sys/class/drm/card12/device/removable": "removable",
            "sys/class/drm/card12-DP-8/status": "connected",
            "sys/class/drm/card12-DP-8/enabled": "enabled",
            "sys/class/drm/card12-DP-8/dpms": "On",
            "proc/42/environ": "VULKAN_ADAPTER=1002:7590\0OUTPUT_CONNECTOR=DP-8,eDP-2\0",
        }.items():
            self.write(name, value)
        fd = self.root / "proc/42/fd/13"
        fd.parent.mkdir()
        fd.symlink_to("/dev/dri/card12")

    def write(self, name, value):
        path = self.root / name
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(value)

    def decision(self, **overrides):
        src = SOURCE.read_text()
        functions = src[src.index("session_on_card(){"):src.index("# The NVIDIA path's dock")]
        start = src.index('  [ -n "$out" ] || { log "no display on the eGPU')
        end = src.index("    # as on NVIDIA:", start)
        body = functions + "\n" + src[start:end] + '    echo switch\n  else echo desktop; fi\n'
        body = re.sub(r"/(?:etc|proc|sys|var)/", lambda m: str(self.root) + m[0], body)
        env = dict(PATH="/usr/bin:/bin", U="1000", card="card12", vendor="amd", verb="attach",
                   manual="0", force="", out="DP-8", fake_pid="42", gm="1", MOVED=str(self.root / "moved"))
        stub = """
set -u
log(){ :; }
pgrep(){ echo "$fake_pid"; }
game_mode(){ [[ $gm = 1 ]]; }
"""
        return subprocess.check_output(["bash", "--noprofile", "--norc", "-c", stub + body], env=env | overrides,
                                       text=True, timeout=5).strip()

    def test_running_on_dock_without_moved_marker(self):
        self.assertEqual(self.decision(), "")
        self.assertFalse((self.root / "moved").exists())

    def test_real_attach(self):
        (self.root / "proc/42/fd/13").unlink()
        self.assertEqual(self.decision(), "switch")

    def test_manual_and_force(self):
        for changes in [dict(manual="1"), dict(force="--force"), dict(verb="bringup")]:
            self.assertEqual(self.decision(**changes), "switch")

    def test_scope_and_output(self):
        for changes in [dict(vendor="intel"), dict(vendor="nvidia"), dict(fake_pid="43"), dict(out="DP-1")]:
            self.assertEqual(self.decision(**changes), "switch")
        self.assertEqual(self.decision(gm="0"), "desktop")
        self.assertEqual(self.decision(out=""), "")

    def test_wrong_route_or_unavailable_monitor(self):
        for name, value in [
            ("etc/nv-egpu-buddy/track", "nv-gpu-buddy"),
            ("etc/os-release", "ID=steamos"), ("etc/os-release", "ID=cachyos"),
            ("sys/class/dmi/id/product_name", "other"),
            ("sys/class/drm/card12/device/removable", "fixed"),
            ("sys/class/drm/card12/device/device", "0x1234"),
            ("sys/class/drm/card12-DP-8/status", "disconnected"),
            ("sys/class/drm/card12-DP-8/enabled", "disabled"),
            ("sys/class/drm/card12-DP-8/dpms", "Off"),
            ("proc/42/environ", "VULKAN_ADAPTER=1002:15bf\0OUTPUT_CONNECTOR=DP-8\0"),
            ("proc/42/environ", "VULKAN_ADAPTER=1002:7590\0OUTPUT_CONNECTOR=DP-80\0"),
        ]:
            with self.subTest(name=name, value=value):
                old = (self.root / name).read_text()
                self.write(name, value)
                self.assertEqual(self.decision(), "switch")
                self.write(name, old)
        self.write("var/lib/nvegpu/game-screen", "eDP-2")
        self.assertEqual(self.decision(), "switch")


if __name__ == "__main__":
    unittest.main()
