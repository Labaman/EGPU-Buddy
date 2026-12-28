"""Replay a Steam-to-KDE transition with private procfs and sysfs fixtures."""
from pathlib import Path
import subprocess
import tempfile
import unittest

SOURCE = Path(__file__).resolve().parents[1] / "system/usr/local/sbin/egpu-flight-recorder"


class Recorder(unittest.TestCase):
    def sample(self, *, game=False, gamescope=False, os_id="bazzite", vendor="amd",
               track="", nvidia=False):
        with tempfile.TemporaryDirectory() as work:
            root = Path(work)

            def write(path, data):
                dest = root / path
                dest.parent.mkdir(parents=True, exist_ok=True)
                dest.write_bytes(data if isinstance(data, bytes) else data.encode())

            write("etc/os-release", "ID=" + os_id)
            write("etc/nv-egpu-buddy/gpu-vendor", vendor)
            write("etc/nv-egpu-buddy/track", track)
            write("sys/bus/pci/devices/rx/drm/renderD137", "")
            write("sys/bus/pci/devices/rx/gpu_busy_percent", "37")
            write("sys/bus/pci/devices/rx/hwmon/hwmon4/temp1_input", "44000")
            write("proc/loadavg", "1.5")
            write("proc/31/cmdline", "reaper\0AppId=777\0")
            write("proc/32/environ", "SteamAppId=777\0")
            write("proc/32/comm", "test-game")
            write("proc/33/environ", f"GAMESCOPE_LIMITER_FILE={root}/limit\0")
            write("limit", (60).to_bytes(4, "little"))
            source = SOURCE.read_text()
            start = source.index('  game=-; rp=')
            end = source.index('    # the handheld itself', start)
            snippet = source[start:end].replace("/usr/local/sbin/egpu-game-running", "game_pid")
            for path in ("/proc/", "/sys/", "/etc/", "/run/"):
                snippet = snippet.replace(path, str(root) + path)
            # Simulate values left over from the previous Steam game.
            script = """
on=egpu; app=123; comp=test; fix=-; out=-; egpu=rx
game_pid(){ echo "$pid"; }
fuser(){ echo 32; }
sleep(){ echo sampled >> samples; }
""" + snippet + """
fi
echo "$line"
"""
            result = subprocess.run(
                ["bash", "--noprofile", "--norc", "-uc", script], cwd=root, text=True, capture_output=True, timeout=5,
                env=dict(bazzite_kde="1", PATH="/usr/bin:/bin", pid="31" if game else "",
                         mode="game" if gamescope else "desktop-wayland",
                         gs="33" if gamescope else "", gpu="nv" if nvidia else ""))
            self.assertEqual(result.returncode, 0, result.stderr)
            return result, (root / "samples").exists()

    def test_idle_desktop_after_exit(self):
        result, sampled = self.sample()
        self.assertFalse(sampled)
        self.assertEqual(result.stderr, "")
        self.assertIn("game=- gpu=rx util=37/", result.stdout)

    def test_desktop_game_still_sampled(self):
        result, sampled = self.sample(game=True)
        self.assertTrue(sampled)
        self.assertEqual(result.stderr, "")
        self.assertIn("game=777:test-game@egpu", result.stdout)
        self.assertNotIn("fpslimit=", result.stdout)

    def test_gamescope_limiter(self):
        result, sampled = self.sample(game=True, gamescope=True)
        self.assertTrue(sampled)
        self.assertIn("fpslimit=60", result.stdout)

    def test_other_paths(self):
        for case in (dict(os_id="steamos"), dict(os_id="cachyos"),
                     dict(track="nv-gpu-buddy"), dict(vendor="nvidia")):
            with self.subTest(case=case):
                # The change must not alter the previous sampling decision elsewhere.
                self.assertTrue(self.sample(**case)[1])
        result, sampled = self.sample(vendor="nvidia", nvidia=True)
        self.assertFalse(sampled)
        self.assertNotIn("gpu=rx", result.stdout)


if __name__ == "__main__":
    unittest.main()
