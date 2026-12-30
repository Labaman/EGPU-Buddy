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

    def test_startup_wait(self):
        wrapper = (ROOT / "user/.local/bin/nv-egpu-gamescope-session").read_text()
        functions = wrapper[wrapper.index("gen_bdf=; gen_vendor="):wrapper.index("\negpu_card=\nigpu_card=")]
        decision = wrapper[wrapper.index('if [ -e "${XDG_RUNTIME_DIR', wrapper.index("# A Safe Detach restarts")):]
        decision = decision.split("\nfi\n", 1)[0] + "\nfi\n"

        def isolated(code):
            for prefix in ("/etc/", "/sys/", "/dev/dri/", "/run/", "/usr/local/sbin/"):
                code = code.replace(prefix, str(self.root) + prefix)
            return code

        sbin = self.root / "usr/local/sbin"
        sbin.mkdir(parents=True)
        helper = "egpu-crtc-off.py"
        (sbin / helper).write_text(isolated((ROOT / "system/usr/local/sbin" / helper).read_text()))
        detect = sbin / "egpu-detect"
        detect.write_text('#!/bin/bash\necho "0000:01:00.0 $VENDOR card7"\n')
        detect.chmod(0o755)
        drm = self.root / "sys/class/drm"
        status = drm / "card7-DP-8/status"
        status.parent.mkdir()
        status.write_text("connected")
        node = self.root / "dev/dri/card7"
        node.parent.mkdir(parents=True)
        node.touch()
        code = isolated(functions + """
log(){ echo "$*"; }
refresh_egpu_state(){ echo refresh; }
wait_for_egpu_native_ready(){ echo wait; return 1; }
""" + decision) + """
[[ -z $gen_card && -z $gen_vendor && -z $gen_outputs && -z $gen_bdf ]]
"""

        def run(vendor="amd", pci=""):
            return subprocess.check_output(["bash", "-euo", "pipefail", "-c", code], timeout=4,
                env=dict(PATH="/usr/bin:/bin", HOME=str(self.root), VENDOR=vendor, EGPU_PCI=pci,
                         XDG_RUNTIME_DIR=str(self.root)), text=True).splitlines()

        wait = ["wait", "refresh"]
        self.assertEqual(run(), ["SteamOS AMD trial: dock output ready, skipping NVIDIA wait", "refresh"])
        self.assertEqual(run(pci="0000:02:00.0"), wait)
        for vendor in ("intel", "nvidia"):
            self.assertEqual(run(vendor), wait)
        for file, value in [(status, "disconnected"), (self.root / "etc/os-release", "ID=bazzite"),
                            (self.config / "gpu-vendor", "nvidia"), (drm / "card2/device/vendor", "0x8086"),
                            (drm / "card7/device/removable", "fixed")]:
            with self.subTest(path=file):
                original = file.read_text()
                file.write_text(value)
                self.assertEqual(run(), wait)
                file.write_text(original)
        for marker in ("egpu-detach-mode", "run/nvegpu/gm-detach-pending"):
            path = self.root / marker
            path.parent.mkdir(parents=True, exist_ok=True)
            path.touch()
            self.assertIn("Safe Detach", run()[0])
            path.unlink()
        self.flag.unlink()
        self.assertEqual(run(), wait)
        self.flag.touch()
        node.unlink()
        self.assertEqual(run(), wait)
        node.touch()
        detect.write_text("#!/bin/bash\nexit 1\n")
        self.assertEqual(run(), wait)

    def test_kde_reconnect(self):
        generic = (ROOT / "system/usr/local/sbin/egpu-generic").read_text()
        hook = (ROOT / "user/.config/plasma-workspace/shutdown/egpu-buddy-return-to-game.sh").read_text()
        helper = self.root / "probe.py"
        def isolate(code):
            for prefix in ("/etc/", "/sys/", "/run/"):
                code = code.replace(prefix, str(self.root) + prefix)
            return code.replace("/usr/local/sbin/egpu-crtc-off.py", str(helper))

        helper.write_text(isolate((ROOT / "system/usr/local/sbin/egpu-crtc-off.py").read_text()))
        state = self.root / "run/nvegpu"
        state.mkdir(parents=True)
        pin = self.root / "etc/sddm.conf.d/zzz-egpu-buddy-session.conf"
        pin.parent.mkdir()
        pin.write_text("Session=plasma.desktop\n")
        bdf = "0000:03:00.0"
        dock = self.root / "sys/bus/pci/devices" / bdf
        (dock / "drm/card7").mkdir(parents=True)
        pci = dock / "config"
        pci.write_bytes(b"\x02\x10")
        (state / "generic-attached").write_text(bdf + "\n")
        pending = state / "gm-detach-pending"
        result = state / "gm-status.json"
        released = self.root / "released"
        stubs = """
steamos-readonly(){ :; }
loginctl(){ echo 41; }
logger(){ :; }
sudo(){ echo "$*" > "$RELEASED"; }
timeout(){ shift; "$@"; }
log(){ :; }
"""
        def run(script, session="42"):
            subprocess.run(["bash", "-uc", stubs + isolate(script)], check=True,
                           env=dict(os.environ, XDG_SESSION_ID=session, RELEASED=str(released)))

        def block(start, end):
            i = generic.index(start)
            return generic[i:generic.index(end, i)]
        attach = ('ST=/run/nvegpu; PENDING=$ST/gm-detach-pending; vendor=amd; card=card7\n'
                  + block("status(){", "as_deck(){") + block("amd_pair(){", "amd_needs_fallback(){")
                  + block('  if [ "$vendor" = amd ] && command -v steamos-readonly', "  navi48_cmdline")
                  + block("  if command -v steamos-readonly >/dev/null 2>&1 &&\n     [ -f /etc/nv-egpu-buddy/amd-display-test ]", "  touch $MOVED; set_boot_vga"))
        for old in ("FAILED", "DETACHING", "DO_NOT_UNPLUG", "ATTACHED"):
            result.write_text('{"state":"' + old + '"}')
            run(attach)
            self.assertIn(old, result.read_text())
        result.write_text('{"state":"SAFE_COMPLETE"}')
        pending.touch()
        run(attach)
        self.assertIn("SAFE_COMPLETE", result.read_text())
        pending.unlink()
        self.flag.unlink()
        run(attach)
        self.assertIn("SAFE_COMPLETE", result.read_text())
        self.flag.touch()
        run(attach)
        self.assertIn('"ATTACHED"', result.read_text())
        run(hook, "41")
        self.assertFalse(released.exists())
        for guard in (pending, self.config / "boot-desktop", self.config / "track"):
            guard.write_text("nv-gpu-buddy")
            run(hook)
            self.assertFalse(released.exists())
            guard.unlink()
        pci.write_bytes(b"\xff\xff")
        run(hook)
        self.assertFalse(released.exists())
        pci.write_bytes(b"\x02\x10")
        run(hook)
        self.assertTrue(released.read_text().endswith(" session-fallback game\n"))
