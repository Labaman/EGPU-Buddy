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

    def decision(self, full=False, with_marker=False, **overrides):
        src = SOURCE.read_text()
        functions = src[src.index("session_on_card(){"):src.index("# The NVIDIA path's dock")]
        start = src.index('  [ -n "$out" ] || { log "no display on the eGPU')
        end = src.index("    # as on NVIDIA:", start)
        body = functions + "\n" + src[start:end] + '    echo switch\n  else echo desktop; fi\n'
        if full:
            end = src.index("  # boot / login screen:", start)
            body = functions + "\n" + src[start:end]
            body = body.replace("/usr/local/sbin/egpu-gamemode-switch", "switch_stub")
            body = body.replace("/usr/local/sbin/egpu-screen", "wake_stub")
        if with_marker:
            guard = src[src.index("  # An open dock fd"):src.index("  # A dock that keeps dropping")]
            body = body.replace(functions, functions + guard, 1)
        body = re.sub(r"/(?:etc|proc|sys|var)/", lambda m: str(self.root) + m[0], body)
        env = dict(ROOT=str(self.root), PATH="/usr/bin:/bin", U="1000", card="card12", vendor="amd", verb="attach",
                   manual="0", force="", PENDING=str(self.root / "pending"), out="DP-8", fake_pid="42", gm="1", MOVED=str(self.root / "moved"))
        stub = r"""
set -u
exec 8>&1
switch_stub(){
    echo restart >&8
    if [[ -n ${after:-} ]]; then
        printf 'VULKAN_ADAPTER=1002:7590\0OUTPUT_CONNECTOR=%s,eDP-1\0' "$after" > "$ROOT/proc/42/environ"
        ln -sfn /dev/dri/card12 "$ROOT/proc/42/fd/13"
    fi
    return "${switch_rc:-0}"
}
audio(){ echo "audio $1" >&8; }
wake_stub(){ echo "$*" >&8; }
log(){ :; }
pgrep(){ echo "$fake_pid"; }
game_mode(){ [[ $gm = 1 ]]; }
egpu_connected_outputs(){ echo "$out"; }
"""
        return subprocess.check_output(["bash", "--noprofile", "--norc", "-c", stub + body], env=env | overrides,
                                       text=True, timeout=5).strip()

    def test_running_on_dock_without_moved_marker(self):
        self.assertEqual(self.decision(), "")
        self.assertFalse((self.root / "moved").exists())

    def panel(self, pick="eDP-1"):
        (self.root / "moved").unlink(missing_ok=True)
        self.write("var/lib/nvegpu/game-screen", pick)
        for key, value in (("vendor", "0x1002"), ("device", "0x15bf")):
            self.write("sys/class/drm/card0/device/" + key, value)
        for key, value in (("status", "connected"), ("enabled", "enabled"), ("dpms", "On")):
            self.write("sys/class/drm/card0-eDP-1/" + key, value)
        self.write("proc/42/environ", "VULKAN_ADAPTER=1002:15bf\0OUTPUT_CONNECTOR=eDP-1\0")
        fd = self.root / "proc/42/fd/13"
        fd.unlink()
        fd.symlink_to("/dev/dri/card0")

    def test_explicit_panel_and_missing_saved_output(self):
        for pick in ["eDP-1", "DP-9"]:
            self.panel(pick)
            self.assertEqual(self.decision(), "")
            self.assertFalse((self.root / "moved").exists())
            self.assertEqual(self.decision(manual="1", full=True), "")
            for override in [dict(manual="1", force="--force"), dict(force="--force"), dict(verb="bringup")]:
                self.assertEqual(self.decision(**override), "switch")
        self.write("sys/class/drm/card12-DP-9/status", "connected")
        self.assertEqual(self.decision(), "switch")

    def test_panel_requires_active_verified_route(self):
        self.panel()
        for path, value in [
            ("etc/os-release", "ID=steamos"),
            ("etc/nv-egpu-buddy/track", "nv-gpu-buddy"),
            ("sys/class/drm/card0/device/device", "0x1234"),
            ("sys/class/drm/card0-eDP-1/dpms", "Off"),
            ("sys/class/drm/card0-eDP-1/enabled", "disabled"),
            ("sys/class/drm/card12/device/vendor", "0x8086"),
            ("proc/42/environ", "VULKAN_ADAPTER=1002:7590\0OUTPUT_CONNECTOR=eDP-1\0"),
        ]:
            with self.subTest(path=path):
                old = (self.root / path).read_text()
                self.write(path, value)
                self.assertEqual(self.decision(), "switch")
                self.write(path, old)
        (self.root / "proc/42/fd/13").unlink()
        self.assertEqual(self.decision(), "switch")

    def test_saved_second_port(self):
        self.write("sys/class/drm/card12-DP-1/status", "connected")
        self.write("var/lib/nvegpu/game-screen", "DP-8")
        self.assertEqual(self.decision(out="DP-1"), "")
        self.write("var/lib/nvegpu/game-screen", "DP-1")
        self.assertEqual(self.decision(), "switch")

    def test_no_wake_for_panel_and_correct_wake_for_second_port(self):
        self.panel()
        self.assertEqual(self.decision(full=True), "")
        self.write("sys/class/drm/card12-DP-1/status", "connected")
        self.write("var/lib/nvegpu/game-screen", "DP-8")
        self.assertEqual(self.decision(full=True, out="DP-1", after="DP-8"), "restart\naudio follow\nwake DP-8")
        self.panel("DP-8")
        self.assertEqual(self.decision(full=True, out="DP-1"), "restart")

    def test_ambiguous_routes_use_existing_switch_path(self):
        self.panel()
        self.assertEqual(self.decision(fake_pid="42\n43"), "switch")
        self.write("sys/class/drm/card3/device/removable", "removable")
        self.assertEqual(self.decision(), "switch")

    def test_saved_output_on_other_gpu(self):
        self.panel("DP-9")
        self.write("sys/class/drm/card0-DP-9/status", "connected")
        self.assertEqual(self.decision(), "switch")

    def test_matching_amd_route_without_dmi(self):
        (self.root / "sys/class/dmi/id/product_name").unlink()
        self.write("sys/class/drm/card12/device/device", "0x73bf")
        self.write("proc/42/environ", "VULKAN_ADAPTER=1002:73bf\0OUTPUT_CONNECTOR=DP-8\0")
        self.assertEqual(self.decision(), "")
        self.write("sys/class/drm/card12/device/device", "0x7590")
        self.assertEqual(self.decision(), "switch")

    def test_ambiguous_adapter_or_process(self):
        self.assertEqual(self.decision(fake_pid="42\n43"), "switch")
        self.write("sys/class/drm/card3/device/vendor", "0x1002")
        self.assertEqual(self.decision(), "switch")
        self.write("sys/class/drm/card3/device/device", "0x7590")
        self.assertEqual(self.decision(), "switch")
        self.write("sys/class/drm/card3/device/device", "0x15bf")
        self.assertEqual(self.decision(), "")

    def test_render_node_is_insufficient(self):
        fd = self.root / "proc/42/fd/13"
        fd.unlink()
        fd.symlink_to("/dev/dri/renderD128")
        self.assertEqual(self.decision(), "switch")

    def test_non_legion_saved_routes(self):
        (self.root / "sys/class/dmi/id/product_name").unlink()
        self.write("sys/class/drm/card12/device/device", "0x73bf")
        for pick in ["eDP-1", "DP-9"]:
            self.panel(pick)
            self.write("sys/class/drm/card0/device/device", "0x1681")
            self.write("proc/42/environ", "VULKAN_ADAPTER=1002:1681\0OUTPUT_CONNECTOR=eDP-1\0")
            self.assertEqual(self.decision(full=True), "")
        self.write("sys/class/drm/card12-DP-9/status", "connected")
        self.assertEqual(self.decision(), "switch")
        self.write("var/lib/nvegpu/game-screen", "eDP-1")
        self.write("sys/class/drm/card2/device/vendor", "0x1002")
        self.write("sys/class/drm/card2/device/device", "0x1681")
        self.assertEqual(self.decision(), "switch")

    def test_real_attach(self):
        (self.root / "proc/42/fd/13").unlink()
        self.assertEqual(self.decision(), "switch")

    def test_manual_and_force(self):
        self.assertEqual(self.decision(manual="1", full=True), "")
        for changes in [dict(manual="1", force="--force"), dict(force="--force"), dict(verb="bringup")]:
            self.assertEqual(self.decision(**changes), "switch")

    def test_manual_panel_force_restarts_without_external_side_effects(self):
        self.panel()
        self.assertEqual(self.decision(manual="1", force="--force", full=True), "restart")

    def test_manual_change_follows_only_verified_target(self):
        self.panel("DP-8")
        self.write("sys/class/drm/card12-DP-1/status", "connected")
        self.assertEqual(self.decision(manual="1", full=True, out="DP-1"), "restart")
        self.assertEqual(self.decision(manual="1", full=True, out="DP-1", after="DP-8"),
                         "restart\naudio follow\nwake DP-8")
        self.assertEqual(self.decision(manual="1", full=True, out="DP-1"), "")

    def test_manual_with_move_marker(self):
        self.panel()
        moved = self.root / "moved"
        moved.touch()
        self.assertEqual(self.decision(with_marker=True, full=True, manual="1"), "")
        self.assertTrue(moved.exists())
        self.assertEqual(self.decision(with_marker=True, full=True, manual="1", force="--force"), "restart")
        # Mesa can open the dock before the session actually moves to it.
        (self.root / "proc/42/fd/14").symlink_to("/dev/dri/card12")
        self.write("var/lib/nvegpu/game-screen", "DP-8")
        self.assertEqual(self.decision(with_marker=True, full=True), "")
        self.assertEqual(self.decision(with_marker=True, full=True, manual="1", after="DP-8"),
                         "restart\naudio follow\nwake DP-8")
        self.assertEqual(self.decision(with_marker=True, full=True, manual="1"), "")
        self.assertEqual(self.decision(with_marker=True, full=True, manual="1", force="--force"),
                         "restart\naudio follow\nwake DP-8")

    def test_manual_outside_scope(self):
        self.panel()
        self.assertEqual(self.decision(manual="1", gm="0"), "desktop")
        self.assertEqual(self.decision(manual="1", vendor="intel"), "switch")
        self.write("etc/os-release", "ID=steamos")
        self.assertEqual(self.decision(manual="1"), "switch")

    def test_deferred_switch_drops_marker_without_audio_or_wake(self):
        self.panel("DP-8")
        with self.assertRaises(subprocess.CalledProcessError) as error:
            self.decision(full=True, switch_rc="3")
        self.assertEqual(error.exception.returncode, 3)
        self.assertEqual(error.exception.output, "restart\n")
        self.assertFalse((self.root / "moved").exists())

    def test_unmanaged_session_keeps_stock_audio_and_wake(self):
        for env in ("", "OUTPUT_CONNECTOR=*,eDP-1\0", "VULKAN_ADAPTER=1002:7590\0",
                    "VULKAN_ADAPTER=1002:7590\0OUTPUT_CONNECTOR=*,eDP-1\0"):
            with self.subTest(env=env):
                self.write("proc/42/environ", env)
                self.assertEqual(self.decision(full=True), "restart\naudio follow\nwake DP-8")

    def test_manual_unmanaged_session_keeps_move_marker(self):
        self.write("proc/42/environ", "OUTPUT_CONNECTOR=*,eDP-1\0")
        (self.root / "moved").touch()
        self.assertEqual(self.decision(full=True, manual="1", with_marker=True), "")
        self.assertTrue((self.root / "moved").exists())

    def test_scope_and_output(self):
        for changes in [dict(vendor="intel"), dict(vendor="nvidia"), dict(fake_pid="43"), dict(out="DP-1")]:
            self.assertEqual(self.decision(**changes), "switch")
        self.assertEqual(self.decision(gm="0"), "desktop")
        self.assertEqual(self.decision(out=""), "")

    def test_wrong_route_or_unavailable_monitor(self):
        for name, value in [
            ("etc/nv-egpu-buddy/track", "nv-gpu-buddy"),
            ("etc/os-release", "ID=steamos"), ("etc/os-release", "ID=cachyos"),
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
