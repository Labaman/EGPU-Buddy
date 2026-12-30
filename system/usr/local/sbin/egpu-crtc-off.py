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
        return ((config / "gpu-vendor").read_text().strip() == "amd"
                and (not (config / "track").exists()
                     or (config / "track").read_text().strip() != "nv-gpu-buddy")
                and re.search(r'^(ID|NAME)="?bazzite', Path("/etc/os-release").read_text(), re.I | re.M))
    except OSError:
        return False

def amd_panel_session():
    import re, subprocess, time
    from pathlib import Path
    if os.geteuid() == 0:
        raise SystemExit("Run in the unprivileged Gamescope session")
    invocation = os.environ.get("INVOCATION_ID", "")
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

if sys.argv[1:] == ["--amd-session"]:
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
