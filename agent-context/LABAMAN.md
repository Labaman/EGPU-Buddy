# Labaman fork — Legion Go S

Base 4ae6d0d (0.7.322). origin is Labaman/EGPU-Buddy and upstream is denver8989/EGPU-Buddy. Keep this ledger and fork policy out of PRs. Local work only.

## Hardware evidence before the fork

Legion Go S 83N6, Ryzen Z1 Extreme, AG02 + Radeon RX 9060 XT on DP, Bazzite Deck 45.20261221, kernel 7.3.9-ogc1.1. See [measurements and history](https://github.com/Labaman/legion-go-s-bazzite-notes/blob/67b76db/12-2026-12-26-ag02-hotplug.md) and [local recovery instructions](https://github.com/Labaman/legion-go-s-bazzite-notes/tree/67b76db/config-snapshots/2026-12-27-buddy-permanent). The final recovery kit is resume/ plus 05-legion-egpu-env.conf. Installed scripts are templated by install.sh. Never copy a rendered system file over the source template.

KDE after Safe Detach and reattach: KWin selected llvmpipe with an iGPU render restriction left in its generated environment. Removing the previous file before regeneration restored hardware rendering on the local setup. The earlier drop-in can mask a regression in the fork. Test a future build without that workaround, after a backup and explicit approval. Check KWin supportInformation, current DRM devices and render nodes, active outputs, CPU and Safe Detach in both directions. Use Safe to unplug before disconnecting. No fixed card or render node numbers.

Game Mode: RX selection and a real external connector were required on Bazzite. The tested panel helper released DRM master and held the fd until detach or loss of the external display. The final local patch passed two short idle sleeps; cold boot and replug were checked on an earlier revision. Long sleep and sleep in a game remain open. No fork build has been installed.

## Validation matrix

Use isolated simulated sysfs for Bazzite AMD/AMD, no eGPU, disconnected monitor, Intel host with AMD eGPU, Bazzite NVIDIA, SteamOS AMD and CachyOS NVIDIA. Vary card, output and render node numbers. Distinguish the Bazzite generator test from a real session on another OS. Record baseline and fixed results in ACTIVE_TASK.md. No GPU, driver, Decky or boot changes in LAB-001.

## LAB-001 local release note draft

Recompute KWin GPU selection after Safe Detach to avoid a stale internal render node on reconnect (Bazzite + AMD/Intel install only, NVIDIA, SteamOS and CachyOS unchanged).

Run python3 tests/test_bazzite_kwin.py. On 4ae6d0d four of ten failed. On 92bf19a all passed. Other OS checks only exercise the guard. The generator treats exact matches in the prior file as inherited, including a manual value identical to the last output. Different incoming values survive the cleanup. Verify this limitation in review.

egpu-detect --selftest passed with EGPU_SYSFS_ROOT=/dev/null. Checked Bash syntax, Python AST and two renders of installer KWin templates in a temporary home. Inspected removal paths only. No full install, uninstall, plugin build or live graphics test. LAB-007 must record actual KWin rendering after reconnect, with the old workaround absent, before claiming hardware success.

## LAB-002 and LAB-003 local release note drafts

- Recommend drm-utils for missing modetest (Bazzite only, SteamOS and CachyOS unchanged). Local rpm -qf /usr/bin/modetest returned drm-utils-2.4.134-2.fc45.x86_64. [Arch file list](https://archlinux.org/packages/extra/x86_64/libdrm/files/) includes it in libdrm. No package installation.
- Select a connected removable GPU for stock Gamescope through the session component (Bazzite AMD/Intel installs only, NVIDIA, SteamOS and CachyOS unchanged). Respect explicit session preferences except during Safe Detach. Later environment.d files can override the selection. Only a single connected eDP and one eligible dock are handled. Existing custom client files need manual integration. The live ogui-steam combines selection with the panel workaround. Avoid running two selectors.

bash tests/test_modetest_hint.sh reproduced the old incorrect hint and passed after the fix. Seven Gamescope and ten KWin fixtures passed together, as did egpu-detect selftests. Installer and uninstaller fragments only, with simulated runuser. An isolated read-only probe on the actual device selected 1002:7590 and DP-1,eDP-1. No real Gamescope start, hotplug, full install, plugin build or Intel test on hardware. Check LAB-008 separately.

## LAB-004/005 local release note drafts

- Hold the internal panel off in Game Mode after releasing DRM master. Close on session loss, touch picture, Safe Detach or loss of the active monitor (Bazzite AMD, Legion Go S 83N6 with 1002:15bf and removable 1002:7590 only, other setups unchanged).
- Scope panel-watch to the original Gamescope PID and active output. Preserve brightness for disabled eDP and restore a saved fallback level on Safe Detach (same Bazzite AMD hardware only).

Branch fix/bazzite-legion-panel starts at 2eed183. Review against fix/bazzite-amd-gamescope. Requires core and session components plus modetest. Keep only one selector and one session helper when migrating the custom ogui-steam file. Do not copy installed egpu-generic into the template.

Installed hashes matched resume/after.sha256. Current boot logs showed opening card1 and selecting DP-1 then holding card2-eDP-1 and dropping DRM master on the installed patch. This is not hardware evidence for the fork. The fork additionally verifies DMI, actual GPU vendor, both eDP states and journal ordering. Its fallback retries every three seconds up to ten times, skips a busy card and avoids blanking another enabled APU output. Safe Detach now requests panel-on if a saved brightness exists. Test these differences on hardware in LAB-009.

27 Python tests passed, including 10 panel simulations also run on install.sh Bazzite template output. Bash syntax, AST, package hint and egpu-detect selftests passed. No live DRM calls, real sleep, full installer, plugin build or publication.
