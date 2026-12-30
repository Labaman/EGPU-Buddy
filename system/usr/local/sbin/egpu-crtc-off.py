#!/usr/bin/env python3
# Disable a DRM CRTC with the legacy SETCRTC ioctl (fb_id=0, no connectors) as DRM master.
# Usage: egpu-crtc-off.py /dev/dri/card1 <crtc_id>|all|list   (all = every CRTC of that card; list = print them)
import ctypes, fcntl, os, sys, struct

# One connected eDP on a non-removable amdgpu card and one AMD dock.
# Share the same decision across Gamescope, resume and detach.
def amd_pair():
    import re
    from pathlib import Path
    if not amd_install():
        return
    drm = Path("/sys/class/drm")
    try:
        panels = list(drm.glob("card*-eDP-*"))
        if (len(panels) != 1 or not re.fullmatch(r"card[0-9]+-eDP-[0-9]+", panels[0].name)
                or (panels[0]/"status").read_text().strip() != "connected"):
            return
        host = drm / panels[0].name.split("-")[0]
        docks = []
        for card in drm.glob("card*"):
            if not re.fullmatch(r"card[0-9]+", card.name):
                continue
            flag = card/"device/removable"
            if flag.exists() and flag.read_text().strip() == "removable":
                docks.append(card)
        if len(docks) != 1 or docks[0] == host:
            return
        for card in (host, docks[0]):
            if ((card/"device/vendor").read_text().strip() != "0x1002" or
                    "DRIVER=amdgpu" not in (card/"device/uevent").read_text().splitlines()):
                return
        return panels[0], docks[0]
    except OSError:
        return


def amd_install():
    import re
    from pathlib import Path
    try:
        config = Path("/etc/nv-egpu-buddy")
        release = Path("/etc/os-release").read_text()
        steam_test = ((config / "amd-display-test").is_file()
                      and re.search(r'^ID="?steamos"?$', release, re.I | re.M))
        return ((config / "gpu-vendor").read_text().strip() == "amd"
                and (not (config / "track").exists()
                     or (config / "track").read_text().strip() != "nv-gpu-buddy")
                and (steam_test or re.search(r'^(ID|NAME)="?bazzite', release, re.I | re.M)))
    except OSError:
        return False

def amd_pq_properties(modes, conn, port):
    """Match the retained Gamescope HDR frame, never an unused plane or another CRTC."""
    import re
    def rows(section):
        return re.split(r"(?m)(?=^\d+[ \t]+\d+[ \t]+)", section)[1:]

    def prop(row, key):
        m = re.search(r"(?m)^\s*(\d+) "+key+r":\n(?:[ \t]+(?:flags|enums|values|blobs):.*\n)*"
                      r"\n?[ \t]+value:([^\n]*)\n((?:[ \t]+[0-9a-fA-F]+\n)*)", row)
        if not m:
            return None, None
        return int(m[1]), m[2].strip() or "".join(m[3].split())

    try:
        enc, rest = modes.split("Connectors:\n")
        outputs, rest = rest.split("CRTCs:\n")
        crtcs, planes = rest.split("Planes:\n")
        output, = [r for r in rows(outputs) if r.split(None, 4)[0] == conn
                   and r.split(None, 4)[2:4] == ["connected", port]]
        hdr = prop(output, "HDR_OUTPUT_METADATA")[1]
        if prop(output, "Colorspace")[1] != "9" or not hdr or not re.fullmatch(r"0000000002[0-9a-fA-F]{54}", hdr):
            return []
        crtc_id, = [r.split(None, 4)[1] for r in rows(enc) if r.split(None, 4)[0] == output.split(None, 4)[1]]
        crtc, = [r for r in rows(crtcs) if r.split(None, 4)[0] == crtc_id and r.split(None, 4)[1] != "0"]
        plane, = [r for r in rows(planes) if r.split(None, 4)[1] == crtc_id and r.split(None, 4)[2] != "0"]
        if prop(plane, "type")[1] != "1" or plane.split(None, 4)[2] != crtc.split(None, 4)[1]:
            return []
        changes = []
        for row, name, expected in (
                (crtc, "AMD_CRTC_REGAMMA_TF", "10"),  # PQ
                (plane, "AMD_PLANE_DEGAMMA_TF", "1"),
                (plane, "AMD_PLANE_SHAPER_TF", "8"),
                (plane, "AMD_PLANE_BLEND_TF", "3"),
                (plane, "AMD_PLANE_SHAPER_LUT", 32768),
                (plane, "AMD_PLANE_LUT3D", 39304)):
            pid, value = prop(row, name)
            if not pid or not value:
                return []
            if isinstance(expected, int):  # modetest prints two hex digits per byte
                if len(value) != 2 * expected or not re.fullmatch("[0-9a-fA-F]+", value):
                    return []
            elif value != expected:
                return []
            changes.append((int(row.split(None, 4)[0]), pid))
        return changes
    except (ValueError, IndexError):
        return []


def amd_clear_pq(lib, fd, changes):
    """Only update AMD color properties, with no modeset or connector changes."""
    ptr, u32 = ctypes.c_void_p, ctypes.c_uint32
    lib.drmModeAtomicAlloc.restype = ptr
    lib.drmModeAtomicFree.argtypes = [ptr]
    lib.drmModeAtomicFree.restype = None
    lib.drmModeAtomicAddProperty.argtypes = [ptr, u32, u32, ctypes.c_uint64]
    lib.drmModeAtomicCommit.argtypes = [ctypes.c_int, ptr, u32, ptr]
    lib.drmSetClientCap.argtypes = [ctypes.c_int, ctypes.c_uint64, ctypes.c_uint64]
    atomic, test_only = 3, 0x0100  # DRM_CLIENT_CAP_ATOMIC, DRM_MODE_ATOMIC_TEST_ONLY
    if lib.drmIsMaster(fd) != 1 or lib.drmSetClientCap(fd, atomic, 1):
        return False
    try:
        req = lib.drmModeAtomicAlloc()
        if not req:
            return False
        try:
            for obj, pid in changes:
                if lib.drmModeAtomicAddProperty(req, obj, pid, 0) < 0:
                    return False
            if lib.drmModeAtomicCommit(fd, req, test_only, None):
                return False
            return lib.drmModeAtomicCommit(fd, req, 0, None) == 0
        finally:
            lib.drmModeAtomicFree(req)
    finally:
        lib.drmSetClientCap(fd, atomic, 0)  # restore legacy DPMS on this file descriptor


def steam_dpms_property(lib, fd, conn, port):
    """Read DPMS on the exact dock fd. SteamOS modetest can select the APU instead."""
    u32, u64, integer = ctypes.c_uint32, ctypes.c_uint64, ctypes.c_int
    ptr = ctypes.POINTER

    # Public libdrm structure prefixes, through the last field used.
    class Connector(ctypes.Structure):
        _fields_ = [("id", u32), ("encoder", u32), ("kind", u32), ("number", u32),
                    ("connection", integer), ("width", u32), ("height", u32),
                    ("subpixel", integer), ("mode_count", integer), ("modes", ctypes.c_void_p),
                    ("count", integer), ("props", ptr(u32)), ("values", ptr(u64))]

    class Enum(ctypes.Structure):
        _fields_ = [("value", u64), ("name", ctypes.c_char * 32)]

    class Property(ctypes.Structure):
        _fields_ = [("id", u32), ("flags", u32), ("name", ctypes.c_char * 32),
                    ("value_count", integer), ("values", ptr(u64)),
                    ("count", integer), ("enums", ptr(Enum))]

    for get, free, kind in ((lib.drmModeGetConnectorCurrent, lib.drmModeFreeConnector, Connector),
                            (lib.drmModeGetProperty, lib.drmModeFreeProperty, Property)):
        get.argtypes, get.restype = [integer, u32], ptr(kind)
        free.argtypes, free.restype = [ptr(kind)], None

    connector = lib.drmModeGetConnectorCurrent(fd, conn)
    if not connector:
        return
    try:
        c = connector.contents
        # DRM_MODE_CONNECTOR_DisplayPort = 10, DRM_MODE_CONNECTED = 1.
        if (c.id != conn or c.kind != 10 or f"DP-{c.number}" != port or c.connection != 1
                or not c.props or not c.values):
            return
        found = None
        for i in range(c.count):
            prop = lib.drmModeGetProperty(fd, c.props[i])
            if not prop:
                return
            try:
                p = prop.contents
                if p.name != b"DPMS":
                    continue
                if (found is not None or p.id != c.props[i] or c.values[i] != 0
                        or not p.flags & 8 or p.count != 4 or not p.enums):
                    return
                if {e.value: e.name for e in p.enums[:4]} != {
                        0: b"On", 1: b"Standby", 2: b"Suspend", 3: b"Off"}:
                    return
                found = p.id
            finally:
                lib.drmModeFreeProperty(prop)
        return found
    finally:
        lib.drmModeFreeConnector(connector)


def amd_external_session(drm, panel, rx, invocation, read, cmd, active):
    """Blank one retained DP frame only while this Gamescope owns the panel."""
    import re, select, signal, subprocess, time
    from pathlib import Path
    name = panel.name.split("-", 1)[1]
    pick = Path("/var/lib/nvegpu/game-screen")
    pending = Path("/run/nvegpu/gm-detach-pending")
    if read(pick) != name or not hasattr(os, "pidfd_open") or pending.exists():
        return
    def connected():
        return [p.parent for p in drm.glob(rx.name+"-*/status") if read(p) == "connected"]
    outputs = connected()
    if len(outputs) != 1:
        return
    ext = outputs[0]
    port = ext.name.split("-", 1)[1]
    conn = read(ext/"connector_id")
    if not re.fullmatch(r"DP-[0-9]+", port) or not conn.isdigit() or not active(ext):
        return
    node = "/dev/dri/" + rx.name
    # amd_pair already requires the opt-in marker on SteamOS.
    steam = re.search(r'^ID="?steamos"?$', read(Path("/etc/os-release")), re.I | re.M)
    if not steam:
        modes = cmd("/usr/bin/modetest", "-M", "amdgpu", "-D", node, "-c")
        # Property IDs belong to this card. Never use an ID from another connector.
        block = re.search(r"(?ms)^"+conn+r"[ \t]+\d+[ \t]+connected[ \t]+"+port+
                          r"[ \t].*?(?=^\d+[ \t]+\d+[ \t]|\Z)", modes)
        if not block or "On=0 Standby=1 Suspend=2 Off=3" not in block[0]:
            return
        prop = re.search(r"(?m)^[ \t]*(\d+) DPMS:$", block[0])
        if not prop:
            return
        prop_id = int(prop[1])
    for _ in range(40):
        if not active(ext):
            return
        time.sleep(.5)
        try:
            pid = cmd("/usr/bin/pgrep", "-u", str(os.getuid()), "-x", "gamescope(-wl)?").strip()
            if not pid.isdigit() or not active(panel):
                continue
            log = cmd("/usr/bin/journalctl", "--user", "-b", "_PID="+pid,
                      "_SYSTEMD_INVOCATION_ID="+invocation, "-o", "cat", "--no-pager",
                      "-g", "selecting physical device|opening DRM node|selecting connector")
            if "selecting connector" not in log:
                continue
            gpu = panel.name.split("-")[0]
            route = log[log.rfind("selecting physical device"):]
            if (route.startswith("selecting physical device ")
                    and route.rsplit("opening DRM node ", 1)[-1].startswith("'/dev/dri/"+gpu+"'")
                    and route.rsplit("selecting connector ", 1)[-1].split()[0] == name
                    and 0 < route.rfind("opening DRM node") < route.rfind("selecting connector")):
                break
            return
        except subprocess.CalledProcessError:
            continue
    else:
        return
    lib = ctypes.CDLL("libdrm.so.2")
    setprop = lib.drmModeConnectorSetProperty
    setprop.argtypes = [ctypes.c_int, ctypes.c_uint32, ctypes.c_uint32, ctypes.c_uint64]
    handle = os.pidfd_open(int(pid))
    watch = select.poll()
    watch.register(handle, select.POLLIN)
    stopped = False
    def stop(*args):
        nonlocal stopped
        stopped = True
    signal.signal(signal.SIGTERM, stop)
    try:
        fd = os.open(node, os.O_RDWR | os.O_CLOEXEC)
        try:
            if steam:
                prop_id = steam_dpms_property(lib, fd, int(conn), port)
                if not prop_id:
                    print("Buddy DP: skipped (dock DPMS not verified)", flush=True)
                    return
            if (lib.drmIsMaster(fd) != 1 or stopped or not active(panel) or not active(ext)
                    or amd_pair() != (panel, rx) or connected() != [ext] or read(ext/"connector_id") != conn
                    or read(pick) != name or pending.exists() or watch.poll(0)):
                return
            if setprop(fd, int(conn), prop_id, 3) != 0:
                return
            try:
                print("Buddy DP: off", ext.name, flush=True)
                # Clear leftover Gamescope transforms while DP is dark and we still own RX.
                try:
                    state = cmd("/usr/bin/modetest", "-M", "amdgpu", "-D", node, "-c", "-e", "-p")
                    changes = amd_pq_properties(state, conn, port)
                    if (changes and not stopped and not watch.poll(0) and active(panel) and amd_pair() == (panel, rx)
                            and not pending.exists() and read(pick) == name and connected() == [ext]
                            and read(ext/"connector_id") == conn and read(ext/"dpms") == "Off"):
                        cleared = amd_clear_pq(lib, fd, changes)
                        print("Buddy DP: AMD PQ reset", ext.name, cleared, flush=True)
                    else:
                        print("Buddy DP: AMD PQ reset skipped (state mismatch)", flush=True)
                except (OSError, subprocess.SubprocessError, AttributeError) as error:
                    print("Buddy DP: AMD PQ reset skipped", error, flush=True)
                while not stopped and not watch.poll(400):
                    if (not active(panel) or pending.exists() or read(ext/"status") != "connected"
                            or read(ext/"dpms") != "Off" or read(pick) != name):
                        break
            finally:
                if read(ext/"status") == "connected" and read(ext/"connector_id") == conn:
                    rc = setprop(fd, int(conn), prop_id, 0)
                    print("Buddy DP: restore", ext.name, rc, flush=True)
        finally:
            os.close(fd)
    finally:
        os.close(handle)

def amd_panel_session():
    import re, subprocess, time
    from pathlib import Path
    if os.geteuid() == 0:
        raise SystemExit("Run in the unprivileged Gamescope session")
    invocation = os.environ.get("INVOCATION_ID", "")
    if sys.argv[1:] == ["--amd-external"]:
        # A transient service gets its own INVOCATION_ID. Match the compositor.
        source = os.environ.get("EGPU_GAMESCOPE_INVOCATION", "")
        if not re.fullmatch("[a-f0-9]{32}", invocation) or source == invocation:
            return
        invocation = source
    if not re.fullmatch("[a-f0-9]{32}", invocation):
        return
    if not os.environ.get("XDG_RUNTIME_DIR") or not os.access("/usr/bin/modetest", os.X_OK):
        return
    parent = os.getppid()
    marker = Path(os.environ["XDG_RUNTIME_DIR"]) / "egpu-detach-mode"
    drm = Path("/sys/class/drm")
    def read(path):
        try:
            return path.read_text().strip()
        except OSError:
            return ""
    def cmd(*args):
        return subprocess.check_output(args, text=True, timeout=3, stderr=subprocess.DEVNULL)
    def running():
        return (parent > 1 and os.getppid() == parent and not marker.exists()
                and not Path("/run/egpu-touchpad-picture").exists())
    def active(ext):
        return (running() and read(ext/"status") == "connected"
                and read(ext/"enabled") == "enabled" and read(ext/"dpms") == "On")
    pair = amd_pair()
    if not pair:
        return
    panel, dock = pair
    apu = drm / panel.name.split("-")[0]
    if sys.argv[1:] == ["--amd-external"]:
        try:
            amd_external_session(drm, panel, dock, invocation, read, cmd, active)
        except (OSError, subprocess.SubprocessError, IndexError) as error:
            print("Buddy DP: skipped", error, flush=True)
        return
    def disabled():
        return read(panel/"dpms") == "Off" and read(panel/"enabled") == "disabled"
    bdf = (apu/"device").resolve().name
    # Prefer the actual connector selected by this Gamescope invocation.
    retries = 40
    while retries > 0:
        retries -= 1
        if not running():
            return
        time.sleep(.5)
        try:
            lines = cmd("/usr/bin/journalctl","--user","-b","_SYSTEMD_INVOCATION_ID="+invocation,
                        "-o","cat","--no-pager","-g","opening DRM node|selecting connector")
            # Never combine a newly opened DRM node with a previous connector.
            lines = lines[lines.rfind("opening DRM node"):]
            gpu = re.findall(r"opening DRM node '/dev/dri/(card[0-9]+)'", lines)[-1]
            port = re.findall(r"selecting connector (\S+)", lines)[-1]
            if not re.fullmatch(r"(DP|HDMI-A)-[0-9]+", port):
                continue
            if gpu != dock.name or amd_pair() != pair:
                return
            ext = drm/(gpu+"-"+port)
            if not active(ext) or read(panel/"dpms") != "On":
                continue
            modes = cmd("/usr/bin/modetest","-D","pci:"+bdf,"-e","-c","-p")
            conn = read(panel/"connector_id")
            if not conn.isdigit():
                continue
            enc = re.search(r"(?m)^"+conn+r"\s+(\d+)\s+connected\s+"+re.escape(panel.name.split("-",1)[1])+r"\b", modes)
            if not enc:
                continue
            pairs = re.findall(r"(?m)^(\d+)\s+(\d+)\s+", modes.split("Encoders:")[1].split("Connectors:")[0])
            ids = [c for e,c in pairs if e == enc[1] and c != "0"]
            if len(ids) != 1 or sum(c == ids[0] for _,c in pairs) != 1:
                continue
            if not active(ext) or amd_pair() != pair or (apu/"device").resolve().name != bdf:
                return
            if read(panel/"connector_id") != conn or read(panel/"dpms") != "On":
                continue
            # Pipe EOF also releases the fd if the session monitor is killed.
            with subprocess.Popen(["/usr/bin/python3","-I","-u",__file__,
                                    "/dev/dri/"+apu.name,ids[0],"--hold-pipe"],
                                   stdin=subprocess.PIPE) as child:
                try:
                    for _ in range(20):
                        if child.poll() is not None or not active(ext):
                            break
                        if disabled():
                            print("Buddy panel: held",panel.name,"Off on",ext.name,flush=True)
                            held_since = time.monotonic()
                            while child.poll() is None and active(ext) and disabled():
                                time.sleep(.4)
                            if time.monotonic()-held_since >= 2:
                                retries = 40
                            break
                        time.sleep(.1)
                finally:
                    child.stdin.close()
                    print("Buddy panel: release",panel.name,flush=True)
            # A sleeping monitor can temporarily drop DPMS while Gamescope survives.
            # Release the fd immediately, then wait without touching either GPU.
            while running() and not active(ext):
                if not ext.exists() or read(ext/"status") != "connected":
                    return
                time.sleep(.5)
            if not running():
                return
        except (IndexError, subprocess.SubprocessError, OSError):
            continue
    print("Buddy panel: no further attempts",flush=True)

if sys.argv[1:2] == ["--amd-pair"]:
    pair = amd_pair()
    if not pair or len(sys.argv) != 4:
        sys.exit(1)
    panel, dock = pair
    sys.exit(0 if sys.argv[2:] in (["host", panel.name.split("-")[0]], ["dock", dock.name]) else 1)

if sys.argv[1:] in (["--amd-session"], ["--amd-external"]):
    amd_panel_session()
    sys.exit(0)

dev, crtc = sys.argv[1], sys.argv[2]
hold = sys.argv[3:] == ["--hold-pipe"]
if hold:
    import re, stat
    from pathlib import Path
    if (os.geteuid() == 0 or not crtc.isdigit() or not stat.S_ISFIFO(os.fstat(0).st_mode)
            or not re.fullmatch(r"/dev/dri/card[0-9]+", dev)):
        sys.exit(1)
    pair = amd_pair()
    if not pair or pair[0].name.split("-")[0] != Path(dev).name:
        sys.exit(1)
class drm_mode_modeinfo(ctypes.Structure):
    _fields_=[("clock",ctypes.c_uint32),("hdisplay",ctypes.c_uint16),("hsync_start",ctypes.c_uint16),("hsync_end",ctypes.c_uint16),("htotal",ctypes.c_uint16),("hskew",ctypes.c_uint16),
              ("vdisplay",ctypes.c_uint16),("vsync_start",ctypes.c_uint16),("vsync_end",ctypes.c_uint16),("vtotal",ctypes.c_uint16),("vscan",ctypes.c_uint16),
              ("vrefresh",ctypes.c_uint32),("flags",ctypes.c_uint32),("type",ctypes.c_uint32),("name",ctypes.c_char*32)]
class drm_mode_crtc(ctypes.Structure):
    _fields_=[("set_connectors_ptr",ctypes.c_uint64),("count_connectors",ctypes.c_uint32),("crtc_id",ctypes.c_uint32),("fb_id",ctypes.c_uint32),
              ("x",ctypes.c_uint32),("y",ctypes.c_uint32),("gamma_size",ctypes.c_uint32),("mode_valid",ctypes.c_uint32),("mode",drm_mode_modeinfo)]
def IOWR(t,nr,size): return (3<<30)|(size<<16)|(ord(t)<<8)|nr
DRM_IOCTL_SET_MASTER=0x641e; DRM_IOCTL_DROP_MASTER=0x641f
DRM_IOCTL_MODE_SETCRTC=IOWR('d',0xA2,ctypes.sizeof(drm_mode_crtc))
class drm_mode_card_res(ctypes.Structure):
    _fields_=[(n,ctypes.c_uint64) for n in ("fb_id_ptr","crtc_id_ptr","connector_id_ptr","encoder_id_ptr")]+[(n,ctypes.c_uint32) for n in ("count_fbs","count_crtcs","count_connectors","count_encoders","min_width","max_width","min_height","max_height")]
def crtcs(fd):
    r=drm_mode_card_res(); g=IOWR('d',0xA0,ctypes.sizeof(r)); fcntl.ioctl(fd,g,r)
    ids=(ctypes.c_uint32*r.count_crtcs)(); n=r.count_crtcs
    r=drm_mode_card_res(); r.crtc_id_ptr=ctypes.addressof(ids); r.count_crtcs=n; fcntl.ioctl(fd,g,r)
    return list(ids)
fd=os.open(dev, os.O_RDWR|os.O_CLOEXEC)
if crtc=="list": print(*crtcs(fd)); os.close(fd); sys.exit(0)
try:
    fcntl.ioctl(fd, DRM_IOCTL_SET_MASTER)
    for cid in (crtcs(fd) if crtc=="all" else [int(crtc)]):
        c=drm_mode_crtc(); c.crtc_id=cid; c.fb_id=0; c.count_connectors=0; c.mode_valid=0
        fcntl.ioctl(fd, DRM_IOCTL_MODE_SETCRTC, c)
        print("crtc", cid, "disabled")
finally:
    if hold:
        try:
            fcntl.ioctl(fd, DRM_IOCTL_DROP_MASTER)
            if sys.exc_info()[0] is None:
                print("Buddy panel: DROP_MASTER succeeded, waiting for pipe EOF", flush=True)
                os.read(0, 1)
        finally:
            os.close(fd)
    else:
        try: fcntl.ioctl(fd, DRM_IOCTL_DROP_MASTER)
        except Exception: pass
        os.close(fd)
