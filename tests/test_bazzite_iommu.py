"""Exercise the actual helper in a temporary Bazzite/rpm-ostree fixture."""
import os
from pathlib import Path
import subprocess
import tempfile
import unittest

SOURCE = Path(__file__).resolve().parents[1] / "system/usr/local/sbin/egpu-kernel-cmdline"
PT = "iommu=pt"
DMA = "iommu.passthrough=0"


class KernelArgs(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.root = Path(tmp.name)
        source = SOURCE.read_text()
        self.args = source.split('WANT="')[1].split('"')[0].replace(PT, "")
        self.blacklist = " rd.driver.blacklist=nouveau modprobe.blacklist=nouveau"
        for path in ("/proc/cmdline", "/etc/os-release", "/etc/nv-egpu-buddy",
                     "/sys/bus/pci/devices", "/sys/class/dmi/id/product_name"):
            source = source.replace(path, str(self.root / Path(path).name))
        (self.root / "helper").write_text(source)
        (self.root / "nv-egpu-buddy").mkdir()
        for name, body in {"id": "echo 0", "rpm-ostree":
                           'if [ "$#" = 1 ]; then cat config; else echo "$@"; fi'}.items():
            f = self.root / name
            f.write_text("#!/bin/sh\n" + body + "\n")
            f.chmod(0o755)

    def invoke(self, mode, vendor="amd", os_id="bazzite", running=DMA, config=DMA, track=""):
        (self.root / "nv-egpu-buddy/gpu-vendor").write_text(vendor)
        (self.root / "nv-egpu-buddy/track").write_text(track)
        (self.root / "os-release").write_text("ID=" + os_id)
        base = self.args + (self.blacklist if os_id == "bazzite" else "")
        (self.root / "cmdline").write_text(base + " " + running)
        (self.root / "config").write_text(base + " " + config)
        return subprocess.run(["bash", "helper", mode, "--dry-run"], cwd=self.root, text=True,
                              env={"PATH": f"{self.root}:/usr/bin:/bin"}, capture_output=True)

    def legion(self):
        (self.root / "product_name").write_text("83N6\n")
        self.args = "nvidia-drm.modeset=1"
        return "pci=realloc=on,hpmemsize=512M,hpmemprefsize=16G"

    def test_legion_clean_install(self):
        pci = self.legion()
        p = self.invoke("--apply")
        self.assertEqual(p.returncode, 0, p.stderr)
        self.assertEqual(p.stdout.split(), ["would", "run:", "rpm-ostree", "kargs"] + [
            "--append-if-missing=" + t for t in
            [pci + ",noaer", "thunderbolt.host_reset=0",
             "pcie_ports=native"]])
        self.assertIn("--append-if-missing=" + PT, self.invoke("--apply", config="quiet").stdout)

    def test_legion_existing_install(self):
        pci = self.legion()
        for token in (pci, pci + ",noaer"):
            with self.subTest(token=token):
                args = f"{DMA} {token} thunderbolt.host_reset=0 pcie_ports=native"
                for mode in ("--check", "--written", "--apply"):
                    p = self.invoke(mode, running=args, config=args)
                    self.assertEqual(p.returncode, 0, p.stdout + p.stderr)
                self.assertIn("--append-if-missing=" + token, p.stdout.split())
                self.assertNotIn("--delete", p.stdout)
                self.assertNotIn(PT, p.stdout)
                self.assertEqual(self.invoke("--pending", config=args).returncode, 0)
                for required in args.split()[1:]:
                    incomplete = args.replace(required, "")
                    self.assertEqual(self.invoke("--check", running=incomplete).returncode, 1)
                    self.assertEqual(self.invoke("--written", config=incomplete).returncode, 1)

    def test_legion_running_and_next_are_independent(self):
        pci = self.legion()
        for running, saved in [(pci, pci + ",noaer"), (pci + ",noaer", pci)]:
            config = f"{DMA} {saved} thunderbolt.host_reset=0 pcie_ports=native"
            self.assertEqual(self.invoke("--pending", running=running, config=config).returncode, 0)
            p = self.invoke("--apply", running=running, config=config)
            self.assertIn("--append-if-missing=" + saved, p.stdout.split())

    def test_legion_custom_pci_preserved(self):
        pci = self.legion()
        for token in ("pci=custom", pci + ",custom", "pci=custom " + pci, pci + " " + pci + ",noaer"):
            p = self.invoke("--apply", config=f"{DMA} {token}")
            self.assertEqual(p.returncode, 1)
            self.assertNotIn("would run", p.stdout)

    def test_legion_reapply_to_staged_deployment(self):
        pci = self.legion()
        # Run the write path against a stand-in that only updates a temp file.
        (self.root / "rpm-ostree").write_text("""#!/bin/sh
set -eu
[ "$1" = kargs ]
shift
if [ "$#" = 0 ]; then cat config; exit 0; fi
for arg do
    case "$arg" in --append-if-missing=*) t=${arg#*=} ;; *) exit 2 ;; esac
    case " $(cat config) " in *" $t "*) ;; *) printf ' %s' "$t" >>config ;; esac
done
""")
        self.invoke("--check")
        for initial in ("", pci, pci + ",noaer"):
            cfg = self.root / "config"
            cfg.write_text(f"quiet {DMA} {initial}")
            expected = initial or pci + ",noaer"
            for mode in ("--apply", "--written", "--pending", "--apply", "--written"):
                p = subprocess.run(["bash", "helper", mode], cwd=self.root, timeout=5,
                                   env={"PATH": f"{self.root}:/usr/bin:/bin"}, capture_output=True)
                self.assertEqual(p.returncode, 0, (mode, p.stderr, p.stdout))
            self.assertCountEqual(cfg.read_text().split(), (
                f"quiet {DMA} {expected} thunderbolt.host_reset=0 "
                "pcie_ports=native").split())

    def test_legion_scope(self):
        self.legion()
        for case in (dict(vendor="nvidia"), dict(vendor=""), dict(track="nv-gpu-buddy"),
                     dict(os_id="steamos"), dict(os_id="cachyos")):
            with self.subTest(case=case):
                args = self.invoke("--apply", **case).stdout
                for token in ("pcie_aspm=off", "thunderbolt.clx=0", PT):
                    self.assertIn("--append-if-missing=" + token, args.split())

    def test_selfheal(self):
        for mode in ("--check", "--written", "--apply"):
            p = self.invoke(mode)
            self.assertEqual(p.returncode, 0, p.stdout + p.stderr)
            self.assertNotIn(PT, p.stdout)
        self.assertIn("--append-if-missing=pcie_aspm=off", self.invoke("--apply").stdout)

    def test_staged(self):
        self.assertEqual(self.invoke("--pending", running="").returncode, 0)
        self.assertEqual(self.invoke("--written", config="").returncode, 1)
        self.assertNotIn(PT, self.invoke("--apply", running="").stdout)

    def test_existing_arguments_are_not_removed(self):
        both = DMA + " " + PT
        p = self.invoke("--apply", config=both)
        self.assertEqual(p.returncode, 0)
        self.assertNotIn(PT, p.stdout)
        self.assertNotIn(DMA, p.stdout)
        self.assertIn("--append-if-missing=" + PT, self.invoke("--apply", config="iommu.passthrough=1").stdout)

    def test_empty_config(self):
        (self.root / "rpm-ostree").write_text("#!/bin/sh\nexit 0\n")
        p = self.invoke("--apply")
        self.assertEqual(p.returncode, 1)
        self.assertNotIn("would run", p.stdout)

    def test_unreadable_config(self):
        (self.root / "rpm-ostree").write_text("#!/bin/sh\nexit 1\n")
        self.assertEqual(self.invoke("--apply").returncode, 1)

    def test_running_and_staged_policies_do_not_leak(self):
        self.assertEqual(self.invoke("--written", running=DMA, config="").returncode, 1)
        self.assertEqual(self.invoke("--pending", running=DMA, config=PT).returncode, 1)
        self.assertEqual(self.invoke("--pending", running="", config=DMA).returncode, 0)
        self.assertEqual(self.invoke("--written", config="x" + PT).returncode, 1)
        self.assertIn("--append-if-missing=" + PT, self.invoke("--apply", config="").stdout)

    def test_partial_read_failure_must_not_write(self):
        (self.root / "rpm-ostree").write_text("#!/bin/sh\ncat config\nexit 1\n")
        for mode in ("--apply", "--written"):
            result = self.invoke(mode)
            self.assertEqual(result.returncode, 1)
            self.assertNotIn("would run", result.stdout)

    def test_other_paths(self):
        for case in (dict(vendor="nvidia"), dict(vendor=""), dict(os_id="steamos"),
                     dict(os_id="cachyos"), dict(track="nv-gpu-buddy"),
                     dict(config=""), dict(config="x" + DMA), dict(config=DMA + "1")):
            with self.subTest(case=case):
                self.assertIn("--append-if-missing=" + PT, self.invoke("--apply", **case).stdout)
        self.assertEqual(self.invoke("--check", vendor="nvidia").returncode, 1)
        self.assertEqual(self.invoke("--check", vendor="nvidia", running=PT).returncode, 0)


if __name__ == "__main__":
    unittest.main()
