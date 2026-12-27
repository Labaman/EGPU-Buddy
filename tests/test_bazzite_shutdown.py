"""Run the teardown against disposable files and a closed command path."""
import os
from pathlib import Path
import re
import shutil
import subprocess
import tempfile
import time
import unittest

SCRIPT = Path(__file__).resolve().parents[1] / "system/usr/local/sbin/egpu-shutdown-teardown"


class Shutdown(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.root = Path(tmp.name)
        for directory in ("etc/nv-egpu-buddy", "run/nvegpu", "var/log", "var/lib/nvegpu",
                          "sys/module/pstore/parameters", "sys/fs/pstore", "var/lib/systemd/pstore",
                          "proc/sys/kernel", "bin"):
            (self.root / directory).mkdir(parents=True)
        self.marker = self.root / "var/lib/nvegpu/poweroff-guarded"
        self.backend = self.root / "sys/module/pstore/parameters/backend"
        self.detached = self.root / "run/nvegpu/detached-this-boot"
        self.log = self.root / "var/log/egpu-shutdown.log"
        self.vendor = self.root / "etc/nv-egpu-buddy/gpu-vendor"
        self.vendor.write_text("amd")
        self.os_id = self.root / "etc/os-release"
        self.os_id.write_text('NAME="Bazzite"\nID=bazzite\n')
        self.backend.write_text("(null)")
        self.detached.touch()
        code = SCRIPT.read_text()
        code = re.sub(r"(?<![a-zA-Z0-9_])/(?:etc|run|var|sys|usr/local|proc|dev/dri)/",
                      lambda m: str(self.root) + m[0], code)
        (self.root / "helper").write_text(code)
        for cmd in "grep cat rm find head stat timeout cut sort tr awk mkdir date".split():
            (self.root / "bin" / cmd).symlink_to(shutil.which(cmd))
        for cmd, body in {
            "systemctl": '''case "$1" in
is-system-running) echo stopping;;
list-jobs) echo "$JOB.target";;
--no-block) echo "$2" >> actions;;
esac''',
            "sysctl": 'echo "$*" >> writes; [ "$FAIL" != "$3" ]',
            "sync": ":", "lspci": ":", "ps": ":", "fuser": ":"
        }.items():
            f = self.root / "bin" / cmd
            f.write_text("#!/bin/sh\n" + body + "\n")
            f.chmod(0o755)

    def invoke(self, *args, job="poweroff", fail=0):
        subprocess.run(["/bin/bash", "helper", *args], cwd=self.root, timeout=5,
                       env=dict(PATH=str(self.root / "bin"), JOB=job, FAIL=str(fail)), check=True)

    def mark(self, age):
        self.marker.touch()
        t = time.time() - age
        os.utime(self.marker, (t, t))

    def support(self):
        self.backend.write_text("efi")
        for key in ("hung_task_timeout_secs", "hung_task_panic", "panic"):
            (self.root / "proc/sys/kernel" / key).write_text("120\n" if key.endswith("secs") else "0\n")

    def test_quick_boot_without_backend(self):
        for age in (42, 134):
            with self.subTest(age=age):
                self.mark(age)
                self.invoke("--boot")
                self.assertFalse(self.marker.exists())
                self.assertFalse((self.root / "actions").exists())

    def test_missing_detector(self):
        self.invoke()
        self.assertFalse(self.marker.exists())
        self.assertFalse((self.root / "writes").exists())
        self.assertNotIn("now panics", self.log.read_text())

    def test_failed_sysctl(self):
        self.support()
        self.invoke(fail="kernel.hung_task_panic=1")
        self.assertEqual((self.root / "writes").read_text().splitlines()[-2:],
                         ["-q -w kernel.hung_task_timeout_secs=120", "-q -w kernel.panic=0"])
        self.assertFalse(self.marker.exists())
        self.assertNotIn("now panics", self.log.read_text())

    def test_no_pstore(self):
        self.support()
        self.backend.write_text("(null)")
        self.invoke()
        self.assertTrue((self.root / "writes").exists())
        self.assertFalse(self.marker.exists())

    def test_reboot_and_ordinary_poweroff(self):
        self.support()
        self.invoke(job="reboot")
        self.assertFalse(self.marker.exists())
        self.detached.unlink()
        self.invoke()
        self.assertFalse(self.marker.exists())

    def test_confirmed_panic_once(self):
        self.support()
        self.invoke()
        self.assertTrue(self.marker.exists())
        self.mark(95)
        (self.root / "var/lib/systemd/pstore/dmesg-efi-1").write_text(
            "Kernel panic - not syncing: hung_task: blocked tasks")
        self.invoke("--boot")
        self.invoke("--boot")
        self.assertEqual((self.root / "actions").read_text(), "poweroff\n")

    def test_unrelated_or_old_record(self):
        self.support()
        f = self.root / "sys/fs/pstore/dmesg-ramoops-0"
        self.mark(45)
        f.write_text("Kernel panic - not syncing: unrelated")
        self.invoke("--boot")
        self.assertFalse((self.root / "actions").exists())
        f.write_text("Kernel panic - not syncing: hung_task: blocked tasks")
        self.mark(151)
        self.invoke("--boot")
        self.assertFalse((self.root / "actions").exists())
        os.utime(f, (1, 1))
        self.mark(45)
        self.invoke("--boot")
        self.assertFalse((self.root / "actions").exists())

    def test_other_platforms_keep_previous_policy(self):
        for vendor, distro in (("nvidia", "bazzite"), ("amd", "steamos"), ("amd", "cachyos")):
            self.vendor.write_text(vendor)
            self.os_id.write_text("ID=" + distro)
            self.mark(42)
            self.invoke("--boot")
        self.assertEqual((self.root / "actions").read_text().split(), ["poweroff"] * 3)


if __name__ == "__main__":
    unittest.main()
