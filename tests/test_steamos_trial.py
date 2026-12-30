"""SteamOS trial with isolated sysfs and stub launchers."""
import os
from pathlib import Path
import subprocess
import tempfile
import unittest

ROOT = Path(__file__).resolve().parents[1]


class SteamTrial(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.root = Path(tmp.name)
        self.config = self.root / "etc/nv-egpu-buddy"
        self.config.mkdir(parents=True)
        (self.config / "gpu-vendor").write_text("amd")
        (self.root / "etc/os-release").write_text('ID="steamos"\n')
        self.flag = self.config / "amd-display-test"
        self.flag.touch()
        drm = self.root / "sys/class/drm"
        for card in ("card2", "card7"):
            d = drm / card / "device"
            d.mkdir(parents=True)
            (d / "vendor").write_text("0x1002")
            (d / "uevent").write_text("DRIVER=amdgpu")
        (drm / "card7/device/removable").write_text("removable")
        (drm / "card2-eDP-2").mkdir()
        (drm / "card2-eDP-2/status").write_text("connected")

    def test_pair(self):
        helper = self.root / "probe.py"
        code = (ROOT / "system/usr/local/sbin/egpu-crtc-off.py").read_text()
        helper.write_text(code.replace("/etc/", str(self.root)+"/etc/").replace("/sys/", str(self.root)+"/sys/"))
        def eligible():
            return subprocess.run(["python3", "-I", str(helper), "--amd-pair", "dock", "card7"]).returncode == 0
        self.assertTrue(eligible())
        self.flag.unlink()
        self.assertFalse(eligible())
        self.flag.touch()
        (self.root / "etc/os-release").write_text("ID=cachyos")
        self.assertFalse(eligible())

    def test_wrapper(self):
        wrapper = (ROOT / "user/.local/bin/nv-egpu-gamescope-session").read_text()
        code = wrapper.split("# Labaman SteamOS trial.", 1)[1].split("\n", 1)[1].split("# End Labaman")[0]
        stub = self.root / "stub"
        stub.write_text('#!/bin/bash\ncase "$*" in *--amd-pair*) exit 0;; *) echo "$*";; esac\n')
        stub.chmod(0o755)
        for name in ("python3", "modetest", "systemd-run", "timeout"):
            code = code.replace("/usr/bin/"+name, str(stub))
        code = code.replace("/etc/", str(self.root)+"/etc/")
        def run(port, handheld="0", device="1002:73bf"):
            return subprocess.check_output(["bash", "-euc", "steamos-readonly(){ :; }\n"+code+"\nwait"],
                env=dict(PATH="/usr/bin:/bin", gen_card="card7", PANEL="eDP-2", OUTPUT_CONNECTOR=port,
                         INVOCATION_ID="a"*32, NV_EGPU_GAMESCOPE_GENERIC_VK=device,
                         NV_EGPU_GAMESCOPE_HANDHELD_GPU=handheld), text=True, timeout=4)
        self.assertIn("--amd-session", run("DP-1,*,eDP-2"))
        self.assertIn("--amd-external", run("eDP-2", "1"))
        self.assertFalse(run("DP-1,eDP-2", "1"))
        self.assertFalse(run("DP-1", device="8086:e20b"))
        self.flag.unlink()
        self.assertFalse(run("DP-1"))
        self.flag.touch()
        (self.config / "gpu-vendor").write_text("nvidia")
        self.assertFalse(run("DP-1"))
