"""Replay Bazzite routes and the automatic attach branch. Run with python3 -B.
Hardware, audio and service calls are stubs. A switch success is simulated.
"""
import os
from pathlib import Path
import re
import subprocess
import sys
import time

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "tests"))
from test_bazzite_gamescope import Session

BIN = ROOT / "system/usr/local/sbin"
detect = (BIN / "egpu-detect").read_text()
switch = (BIN / "egpu-gamemode-switch").read_text()


def section(text, start, end):
    return text[text.index(start):text.index(end, text.index(start))]


def replay(src, pick="", ports=("DP-1",), current="DP-1", age=None,
           game=False, manual=False, force=False, pending=False, holds_rx=False, twice=False, returning=None, stuck=False,
           pair=("15bf", "7590")):
    s = Session()
    s.setUp()
    try:
        apu, external = pair
        if pair == ("15bf", "7590"):
            s.legion()
        s.write("sys/class/drm/card12/device/vendor", "0x1002")
        s.write("sys/class/drm/card12/device/device", "0x" + apu)
        drm = s.root / "sys/class/drm"
        (drm / "card12-DP-2/status").unlink()
        (drm / "card12-eDP-2").rename(drm / "card0-eDP-1")
        (drm / "card12").rename(drm / "card0")
        (s.root / "dev/dri/card12").rename(s.root / "dev/dri/card0")
        s.write("sys/class/drm/card0-eDP-1/enabled", "enabled" if current == "eDP-1" else "disabled")
        s.write("sys/class/drm/card0-eDP-1/dpms", "On" if current == "eDP-1" else "Off")
        s.write("var/lib/nvegpu/game-screen", pick)
        s.write("etc/nv-egpu-buddy/track", "stable")
        s.dock(device="0x" + external, port="DP-1")
        s.write("sys/class/drm/card7-DP-1/status", "disconnected")
        for port in ports:
            s.dock(device="0x" + external, port=port)
            s.write(f"sys/class/drm/card7-{port}/enabled", "enabled" if port == current else "disabled")
            s.write(f"sys/class/drm/card7-{port}/dpms", "On" if port == current else "Off")
        routes = []
        internal = current == "eDP-1"
        adapter = apu if internal else external
        output = current if internal else current + ",eDP-1"
        s.write("proc/42/environ", f"VULKAN_ADAPTER=1002:{adapter}\0OUTPUT_CONNECTOR={output}\0")
        fd = s.root / "proc/42/fd"
        fd.mkdir()
        (fd / "1").symlink_to("/dev/dri/card0" if internal else "/dev/dri/card7")
        if holds_rx:
            (fd / "2").symlink_to("/dev/dri/card7")
        s.write("sys/bus/pci/devices/test/power/control", "auto")
        s.write("sys/bus/pci/devices/test/current_link_width", "4")
        state = s.root / "run/nvegpu"
        state.mkdir(parents=True)
        moved = state / "generic-session-moved"
        if age is not None:
            moved.touch()
            t = time.time() - age
            os.utime(moved, (t, t))
        if pending:
            (state / "gm-detach-pending").touch()
        script = r'''
set -u
ST=/run/nvegpu
U=1000
PANEL=eDP-1
EGPU_SYSFS_ROOT=""
log(){ case "$*" in *"skipping "*"session restart"*) echo skip >> "$TRACE";; esac; }
egpu_find(){ echo "test amd card7"; }
tb3_navi22(){ return 1; }
platform_guards(){ :; }
navi48_cmdline(){ :; }
amd_tune(){ :; }
start_keeper(){ :; }
sleep(){ :; }
pgrep(){ echo 42; }
game_mode(){ return 0; }
game_running(){ test "$GAME" = 1; }
audio(){ echo "audio-$1" >> "$TRACE"; }
screen_stub(){ echo "$1-$2" >> "$TRACE"; }
switch_stub() (
  echo request >> "$TRACE"
''' + section(switch, "force=0;", "as_deck(){") + section(
            switch, "if game_running", "# Desktop display") + '''
  echo restart >> "$TRACE"
  if [[ $NEXT == DP-* ]]; then
    printf 'VULKAN_ADAPTER=1002:%s\\0OUTPUT_CONNECTOR=%s,eDP-1\\0' "$EXTERNAL" "$NEXT" > /proc/42/environ
    ln -sfn /dev/dri/card7 /proc/42/fd/1
    echo enabled > "/sys/class/drm/card7-$NEXT/enabled"
    echo On > "/sys/class/drm/card7-$NEXT/dpms"
  fi
  exit 0
)
''' + section(src, 'verb=${1:-}', '# resume waits') + section(
            detect, "egpu_connected_outputs() {", "_egpu_selftest()") + section(
            src, "session_on_card(){", "# The NVIDIA path's dock") + section(
            src, 'case "$verb" in\nbringup|attach)', "  # boot / login screen:") + "\n;;\nesac\n"
        script = script.replace("/usr/local/sbin/egpu-gamemode-switch", "switch_stub")
        script = script.replace("/usr/local/sbin/egpu-screen", "screen_stub")
        script = re.sub(r"/(?:etc|proc|sys|var|run)/", lambda m: str(s.root) + m[0], script)
        if "/usr/local/" in script or "systemctl " in script:
            raise RuntimeError("Unexpected external call")
        trace = s.root / "trace"
        results = []
        for step in range(2 if twice or returning else 1):
            if step and returning:
                s.dock(device="0x" + external, port=returning)
                s.write(f"sys/class/drm/card7-{returning}/enabled", "disabled")
                s.write(f"sys/class/drm/card7-{returning}/dpms", "Off")
            routes.append(s.route().split("|")[1].split(",")[0])
            trace.write_text("")
            args = ["bash", "--noprofile", "--norc", "-c", script, "replay", "attach"]
            if manual:
                args.append("--manual")
            if force:
                args.append("--force")
            run = subprocess.run(args, timeout=4, cwd=s.root, capture_output=True, text=True,
                                 env=s.env | dict(TRACE=str(trace), EXTERNAL=external, GAME=str(int(game)), NEXT="" if stuck else routes[-1]))
            if run.returncode not in (0, 3) or run.stderr:
                raise RuntimeError((run.returncode, run.stderr))
            actions = trace.read_text().split()
            if (state / "gm-attach-pending").exists():
                actions.append("deferred")
            if moved.exists():
                actions.append("marker")
            results.append(" ".join(actions) or "idle")
        return "/".join(routes), results
    finally:
        s.doCleanups()


if __name__ == "__main__":
    panel = "eDP-1"
    both = ("DP-1", "DP-8")
    cases = {
        "active DP": dict(twice=True),
        "active DP in game": dict(game=True),
        "explicit panel": dict(pick=panel, current=panel, twice=True),
        "explicit panel in game": dict(pick=panel, current=panel, game=True),
        "explicit panel old mark": dict(pick=panel, current=panel, age=120),
        "automatic DP return": dict(current=panel),
        "saved DP return": dict(current=panel, pick="DP-1"),
        "switch stayed internal": dict(current=panel, pick="DP-1", stuck=True),
        "return fresh mark": dict(current=panel, age=20),
        "return stale mark": dict(current=panel, age=120),
        "return extra fd": dict(current=panel, age=120, holds_rx=True),
        "second DP active": dict(pick="DP-8", current="DP-8", ports=both),
        "second DP return": dict(pick="DP-8", current=panel, ports=both),
        "saved DP absent": dict(pick="DP-8", current=panel),
        "absent then return": dict(pick="DP-8", current=panel, returning="DP-8"),
        "manual panel": dict(pick=panel, current=panel, manual=True),
        "other DP in game": dict(pick="DP-8", current="DP-8", ports=both, game=True),
        "saved DP only": dict(pick="DP-8", current="DP-8", ports=("DP-8",)),
        "manual panel moved": dict(pick=panel, current=panel, manual=True, age=120),
        "manual panel forced": dict(pick=panel, current=panel, manual=True, force=True, age=120),
        "manual active forced": dict(manual=True, force=True, age=20),
        "manual fallback": dict(manual=True, pick="DP-8", current=panel),
        "manual DP return": dict(manual=True, pick="DP-8", current=panel, ports=both),
        "manual DP with fd": dict(manual=True, pick="DP-8", current=panel, ports=both, age=120, holds_rx=True),
        "manual pending": dict(manual=True, current=panel, pending=True),
        "manual": dict(manual=True),
        "pending detach": dict(pending=True),
        "no monitor": dict(current=panel, ports=()),
    }
    source = (BIN / "egpu-generic").read_text()
    if sys.argv[1:] not in ([], ["20cba77"], ["fe1291d"], ["local/legion-attach-route"]):
        raise SystemExit("Use the integration tree or a reviewed reference (20cba77, fe1291d or local/legion-attach-route)")
    if len(sys.argv) > 1:
        source = subprocess.check_output(["git", "show", sys.argv[1] + ":system/usr/local/sbin/egpu-generic"],
                                         cwd=ROOT, text=True)
    for name, changes in cases.items():
        route, results = replay(source, **changes)
        if not sys.argv[1:]:
            alt = replay(source, pair=("1681", "73bf"), **changes)
            if alt != (route, results):
                raise AssertionError((name, route, results, alt))
        print(f"{name:26} {route:13} {' -> '.join(results)}")
