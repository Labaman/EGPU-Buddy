"""LAB-014/015. No host configuration, DPM writes or systemd jobs."""
from pathlib import Path
import subprocess
import tempfile
import unittest

SBIN = Path(__file__).resolve().parents[1] / "system/usr/local/sbin"
PCI = "pci=realloc=on,hpmemsize=512M,hpmemprefsize=16G,noaer"
OPTIONS = [PCI, "pcie_aspm=off", "thunderbolt.host_reset=0", "thunderbolt.clx=0", "pcie_ports=native"]


class Profiles(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.root = Path(tmp.name)
        self.cfg = self.root / "buddy"
        self.cfg.mkdir()
        self.profile = self.cfg / "legion-go-s.conf"
        (self.cfg / "gpu-vendor").write_text("amd")
        (self.root / "release").write_text('NAME="Bazzite"\nID=bazzite\n')
        (self.root / "model").write_text("83N6")
        self.gpu = self.root / "pci/rx"
        self.gpu.mkdir(parents=True)
        for key, value in dict(device="0x7590", vendor="0x1002", removable="removable").items():
            (self.gpu / key).write_text(value)
        for name, body in {"id": "echo 0", "rpm-ostree":
                           'if [ "$#" = 1 ]; then cat saved; else echo "$@"; fi'}.items():
            f = self.root / name
            f.write_text("#!/bin/sh\n" + body + "\n")
            f.chmod(0o755)
        self.kc = self.fixture("egpu-kernel-cmdline")
        self.generic = self.fixture("egpu-generic")
        self.base = ("nvidia-drm.modeset=1 rd.driver.blacklist=nouveau modprobe.blacklist=nouveau"
                     " iommu.passthrough=0 intel_iommu=on pci=custom")
        if "respect_dma()" not in self.kc:
            self.base += " iommu=pt"  # topic branch before integration with LAB-013
        for file in ("running", "saved"):
            (self.root / file).write_text(self.base)

    def fixture(self, name):
        s = (SBIN / name).read_text()
        for path, dest in [("/etc/os-release", "release"), ("/etc/nv-egpu-buddy", "buddy"),
                           ("/sys/class/dmi/id/product_name", "model"),
                           ("/sys/bus/pci/devices", "pci"), ("/proc/cmdline", "running")]:
            s = s.replace(path, str(self.root / dest))
        return s

    def execute(self, script, *args):
        return subprocess.run(["bash", "-uc", script, "helper", *args], cwd=self.root, timeout=4,
                              capture_output=True, text=True, env={"PATH": f"{self.root}:/usr/bin:/bin"})

    def kernel(self, mode="--apply"):
        return self.execute(self.kc, mode, "--dry-run")

    def tuning(self, verb="attach"):
        (self.root / "keeper").unlink(missing_ok=True)
        src = self.generic
        functions = src[src.index("legion_auto_dpm(){"):src.index("# RX 9070 /", src.index("start_keeper(){"))]
        stub = """
log(){ :; }
systemctl(){ :; }
systemd-run(){ echo keeper > keeper; }
egpu_find(){ echo 'rx amd card1'; }
MARK=model; PENDING=none
sleep(){ exit 7; }
"""
        if verb == "attach":
            action = "tune_on_attach rx"
        else:
            action = src.split("\n" + verb + ")\n", 1)[1].split("\n  ;;", 1)[0]
        return self.execute(functions + stub + action)

    def configure(self, distribution=True, auto=True):
        self.profile.write_text("kernel_profile=" + ("distribution" if distribution else "upstream")
                                + "\namd_tuning=" + ("automatic" if auto else "upstream") + "\n")

    def test_matrix(self):
        for distribution in (True, False):
            for auto in (True, False):
                with self.subTest(distribution=distribution, auto=auto):
                    self.configure(distribution, auto)
                    plan = self.kernel()
                    self.assertEqual(plan.returncode, 0, plan.stderr)
                    for token in OPTIONS:
                        self.assertEqual(token in plan.stdout, not distribution)
                    if distribution:
                        self.assertNotIn("--delete", plan.stdout)
                    if "respect_dma()" in self.kc:
                        self.assertNotIn("iommu=pt", plan.stdout)
                    for mode in ("--check", "--written"):
                        self.assertEqual(self.kernel(mode).returncode, int(not distribution))
                    level = self.gpu / "power_dpm_force_performance_level"
                    level.write_text("auto")
                    (self.gpu / "pp_dpm_pcie").write_text("0: low\n1: high *\n")
                    (self.gpu / "pp_power_profile_mode").write_text("0 BOOTUP_DEFAULT\n1 3D_FULL_SCREEN\n")
                    run = self.tuning()
                    self.assertEqual(run.returncode, 0, run.stderr)
                    self.assertEqual((self.root / "keeper").exists(), not auto)
                    self.assertEqual(level.read_text().strip(), "auto" if auto else "manual")
                    self.assertEqual("low" in (self.gpu / "pp_dpm_pcie").read_text(), auto)
                    self.assertEqual("BOOTUP" in (self.gpu / "pp_power_profile_mode").read_text(), auto)

    def test_presleep_and_keeper(self):
        self.configure()
        for verb in ("presleep", "keep-tuned"):
            p = self.tuning(verb)
            self.assertEqual(p.returncode, 0, p.stderr)
            self.assertFalse((self.gpu / "power_dpm_force_performance_level").exists())
            self.assertFalse((self.gpu / "pp_power_profile_mode").exists())
        self.assertEqual(self.generic.count('tune_on_attach "$bdf"'), 3)

    def test_selfheal_no_dock(self):
        self.configure()
        (self.gpu / "device").unlink()
        (self.root / "running").write_text("quiet")
        self.assertEqual(self.kernel("--pending").returncode, 0)
        self.assertIn("nvidia-drm.modeset=1", self.kernel().stdout)
        self.assertNotIn("pci=", self.kernel().stdout)

    def test_absent_invalid_duplicate_and_inert_text(self):
        self.assertIn(PCI, self.kernel().stdout)
        for text in ("kernel_profile=distributionX", "kernel_profile=distribution\nkernel_profile=upstream",
                     "kernel_profile=$(touch injected)"):
            self.profile.write_text(text)
            self.assertIn(PCI, self.kernel().stdout)
            self.assertFalse((self.root / "injected").exists())

    def test_hardware_gates(self):
        self.configure()
        for path, value in [(self.cfg / "gpu-vendor", "nvidia"), (self.cfg / "track", "nv-gpu-buddy"),
                            (self.root / "release", "ID=steamos"), (self.root / "release", "ID=cachyos"),
                            (self.root / "model", "other"), (self.gpu / "device", "0x7550"),
                            (self.gpu / "removable", "fixed")]:
            with self.subTest(path=path, value=value):
                original = path.read_text() if path.exists() else ""
                path.write_text(value)
                if path.parent != self.gpu:
                    self.assertIn(PCI, self.kernel().stdout)
                p = self.tuning()
                self.assertEqual(p.returncode, 0, p.stderr)
                self.assertTrue((self.root / "keeper").exists())
                path.write_text(original)


if __name__ == "__main__":
    unittest.main()
