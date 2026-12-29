# Local EGPU Buddy PR drafts

As of 29 December 2026, upstream master was at `fe1291d` (0.7.324). Keep these drafts on the integration branch. Recheck the base, diff and owner approval before submission. Submit each change from its topic branch. Omit the branch and revision metadata from the PR body. No releases have been built.

## Skip redundant KDE logout when a monitor reconnects on Bazzite (Legion Go S + RX 9060 XT)

`Labaman:fix/bazzite-kde-monitor-return` · `67ca8ed` → `denver8989:master` · `fe1291d` · [submitted as PR #16](https://github.com/denver8989/EGPU-Buddy/pull/16)

Reconnecting a monitor can trigger automatic attach and log out Plasma even when KWin is already rendering on the eGPU.

On Bazzite with a Legion Go S (83N6) and RX 9060 XT, skip that logout only when the output is connected and KWin reports both the eGPU first in `KWIN_DRM_DEVICES` and the RX as its renderer. Manual and forced attach keep their existing behavior, as does a failed or timed-out KWin query.

I tested monitor power cycling and DisplayPort reconnection on this hardware with the fix in my integration build. Plasma stayed up in both cases. Safe Detach and USB4 reconnection also worked. The topic branch passed all 18 Python tests. I haven't tested NVIDIA hardware.

## Fix the modetest package hint on Bazzite

`Labaman:fix/bazzite-modetest` · `55f62d8` → `denver8989:master` · `4ae6d0d` · [merged as PR #14](https://github.com/denver8989/EGPU-Buddy/pull/14) on 29 December 2026

Fixes #13

On Bazzite, the installer suggests `libdrm` when `modetest` is missing. The graphical installer can hide that warning behind its progress window.

This change points Bazzite users to `drm-utils` and shows the install command and reboot reminder after a successful graphical core install. It also updates the terminal instructions and documentation. SteamOS and CachyOS keep the existing hint.

**Testing**
- On my Legion Go S with Bazzite 45, an AG02 and an RX 9060 XT, I confirmed that `rpm -qf /usr/bin/modetest` reports `drm-utils`.
- All 42 simulated checks in `bash tests/test_modetest_hint.sh` passed. I also checked the Zenity warning on Xvfb.
- I haven't run a full installation from this branch or tested it on SteamOS or CachyOS hardware.

## Respect explicit translated DMA on Bazzite AMD and Intel installs

`fix/bazzite-amd-iommu` · `6944fb0`

Buddy can request `iommu=pt` on a deployment that explicitly requests `iommu.passthrough=0`. Check the running command line and the staged rpm-ostree configuration independently, including when Selfheal asks whether a reboot is pending. Skip adding the passthrough token for an explicitly translated deployment. Leave existing arguments in place. Fail the write if the configuration read fails or returns no data.

Run `python3 tests/test_bazzite_iommu.py`. Six fixtures passed, including a failed command with partial output, different live and staged policies and other installation types. On a Bazzite 45 Legion Go S with an RX 9060 XT, the earlier implementation was tested after separately removing the pre-existing passthrough token. The default domain was translated and the local anti-cheat readiness check returned 10/10. This does not establish compatibility with any particular game. The latest policy isolation and read-failure handling were tested in fixtures only.

**Release note** — Respect explicit translated DMA when checking or applying rpm-ostree arguments (Bazzite AMD/Intel installs only, NVIDIA unchanged).

## Require evidence of a hung-task panic before repeating poweroff

`fix/bazzite-amd-shutdown-guard` · `1439385`

A fast manual boot after shutdown can fall inside the recovery window. A recent marker alone cannot establish that the previous boot panicked. Check that the guard can be armed, restore previous settings on setup failure and require a newer matching pstore record before powering off again.

Run `python3 tests/test_bazzite_shutdown.py`. Eight cases passed, including unavailable sysctls, missing pstore, unrelated records, a matching panic and other platforms. One physical Bazzite 45 AMD shutdown after Safe Detach and reconnect was followed by a successful boot within the previous window. Panic recovery was simulated. No deliberate hardware panic was performed.

**Release note** — Avoid a spurious second poweroff after a quick boot (Bazzite AMD/Intel installs only, NVIDIA unchanged).

## Avoid stale Steam samples in the Bazzite KDE flight recorder

`fix/bazzite-amd-recorder` · `a1f5e9b`

After leaving a Steam game for KDE Wayland, a previous app ID and GPU selection can survive in the recorder loop. With no Gamescope PID, the limiter lookup reads `/proc//environ`. On the Bazzite AMD/Intel path, clear stale game state when the reaper is gone and skip the Gamescope limiter lookup in KDE. Preserve card telemetry and CPU sampling for a live desktop game.

Run `python3 tests/test_bazzite_recorder.py`. Two of four fixtures reproduced problems on 0.7.322. All four pass with the patch. They cover idle KDE, a current desktop game, a Gamescope limiter and other installations. On Bazzite 45 with an RX 9060 XT, the same recorder process followed Horizon Zero Dawn Remastered back to KDE. All 22 desktop samples retained RX telemetry and omitted game thread and limiter data. The journal showed no `/proc//environ` errors. The live desktop game case uses a fixture.

**Release note** — Stop sampling an exited game and skip the missing Gamescope limiter in KDE Wayland (Bazzite AMD/Intel only, NVIDIA unchanged).

## Recompute KWin routing after Safe Detach on Bazzite

`Labaman:fix/bazzite-kwin-env` · `ad84b77` → `denver8989:master` · `e40f89e` · merged as [PR #15](https://github.com/denver8989/EGPU-Buddy/pull/15)

After Safe Detach, KWin can inherit the internal GPU render node when the eGPU reconnects. On Bazzite AMD/Intel installs, clear only routing values matching the previous generated file before recomputing them. An identical manual override is indistinguishable from an inherited value.

On 0.7.323, four of eleven simulated cases failed before the fix. All eleven passed with it, including NVIDIA coverage. Earlier hardware testing on Bazzite Deck 45 with a Legion Go S and RX 9060 XT confirmed KWin switched from RX to the integrated GPU and back to RX after USB4 reconnect, even when the card number changed. External 1080p at 144 Hz returned.

**Release note** — Recompute KWin routing after Safe Detach (Bazzite AMD/Intel installs only, NVIDIA unchanged).

## Select a removable GPU for stock Gamescope on Bazzite

`fix/bazzite-amd-gamescope` · `02e7ed3` → `denver8989:master` · `fe1291d` · [submitted as PR #17](https://github.com/denver8989/EGPU-Buddy/pull/17)

On Bazzite, Game Mode can start on the wrong GPU or show a black handheld screen when the dock has no monitor. Install a stock Gamescope session hook for AMD/Intel installs that selects a connected removable GPU. On Legion Go S 83N6 with RX 9060 XT, select the Z1 Extreme for the panel when needed and preserve an absent monitor preference for the next launch. During Safe Detach the hook clears the session overrides.

On my Legion Go S with AG02 and RX 9060 XT, earlier integration builds passed cold boot without DP, monitor return and Safe Detach with reconnect. I tested both saved choices in the integration build. With the panel selected, Steam appeared on the handheld while DP remained connected. With DP selected but unplugged, Steam started on the Z1 at 120 Hz and switched smoothly to the RX at 144 Hz on reconnect. A connected external monitor can retain the previous desktop frame during panel use. External display blanking is a separate issue. All 28 Python tests passed on the merge with master, including 13 Gamescope tests. No physical NVIDIA or Intel tests.

**Release note** — Select a connected removable GPU for stock Gamescope (Bazzite AMD/Intel session installs only, NVIDIA unchanged).

## Blank the unused display in Game Mode on Legion Go S with RX 9060 XT

`fix/bazzite-legion-panel` · `ed7d659` · depends on `fix/bazzite-amd-gamescope`

The fix skips the NV GPU Buddy track even when an older AMD vendor file remains. Verified with a simulated installation.

On Legion Go S 83N6, brightness zero can leave a faint glow. Validate the actual Gamescope route, disable the unique eDP CRTC and release DRM master while keeping the descriptor open. Close on session loss, detach, touch picture or monitor loss. Scope wake retries to the active session and restore saved brightness on detach. Only Bazzite AMD installations with 1002:15bf and removable 1002:7590 qualify.

When the handheld panel is explicitly selected, the external monitor can keep showing the previous desktop frame. A separate transient user service checks the Gamescope route, blanks the single connected DP monitor and restores it when Gamescope exits.

I verified this on Bazzite 45 with a Legion Go S 83N6, AG02 and RX 9060 XT using the integration build. Steam ran on the Z1 at 120 Hz. The monitor stayed dark for 3 minutes 49 seconds and came back on return to KDE. The helper logged a successful restore two seconds before KWin started. KWin rendered on the RX. I did not repeat sleep or Safe Detach with this revision.

Earlier hardware checks for the internal panel follow. In a real Game Mode start with the previous implementation on Bazzite 45, DP was enabled and On, eDP was disabled and Off, and the DRM master release succeeded. A physical Game Mode cycle restored the internal display on Safe Detach and disabled it again after USB4 reconnect. In a short suspend with Horizon Zero Dawn Remastered running, the helper reported eDP off 1.13 s after suspend exit. On the final cold boot with the dock connected, Gamescope selected RX and DP-1 at 1080p144 and Buddy held eDP off. An earlier boot was cut short by the shutdown guard.

The external helper exits if the panel becomes inactive. I have not verified that DP stays dark across suspend with the handheld screen selected.

**Release note** — Blank the unused screen in Game Mode and restore it on exit or detach (Bazzite AMD on Legion Go S 83N6 with RX 9060 XT only, other setups unchanged).

## Skip redundant Gamescope switches on attach (Bazzite AMD)

Local review only. Use `local/attach70` at `b452605` on `fe1291d`. Follow up after #17. Recheck the base before submitting. Omit this paragraph from the PR.

Attach can restart Game Mode even when Steam is already on the selected screen. On my Legion Go S, pressing Attach with the handheld screen selected woke the external monitor briefly and interrupted Steam.

Check the selected AMD adapter, Gamescope's DRM device and active connector before skipping a switch. Keep forced recovery available. After a switch, follow the verified external output for audio and monitor wake. Sessions without a concrete adapter and output keep the existing behavior.

I tested automatic monitor return, saved DP, explicit handheld output and manual Attach on a Legion Go S with an AG02 and RX 9060 XT in an earlier integration build. The final fallback for missing or wildcard settings was tested with fixtures only. All 22 Attach tests passed. No NVIDIA or Intel hardware tests.

**Release note** — Avoid restarting Game Mode on an already active output (Bazzite AMD only, NVIDIA unchanged).

## Historical draft for b977a73, superseded by b452605

`fix/bazzite-repeated-attach` · `b977a73`

Local review note (omit from PR). The broader prototype 20cba77 is separate and simulated only. See LABAMAN-SCOPE.md. The draft below covers b977a73.

The fix skips the NV GPU Buddy track even when an older AMD vendor file remains. Verified with a simulated installation.

A dock can be present at login without a previous session move. On wake an automatic DRM attach then restarts Game Mode on the very display already in use. Skip that switch only for the verified active Bazzite AMD Legion Go S 83N6 + removable RX 9060 XT route. Preserve manual requests, forced switches and NVIDIA handling.

Run `python3 tests/test_bazzite_attach.py`. Reproduced on the original code. The integrated build kept the same Gamescope process across one real suspend after removing the old empty move marker. A subsequent physical USB4 reconnect triggered the expected switch back from Z1 Extreme to RX 9060 XT in Game Mode. Gamescope and Horizon Zero Dawn Remastered retained their PIDs across a short sleep. This run did not independently verify the new attach guard, as the explicit skip log was absent. Five isolated attach tests passed. The latest fixture also checks the NV GPU Buddy track.

**Release note** — Skip redundant automatic attach when Gamescope already drives the dock (Bazzite AMD on Legion Go S 83N6 with RX 9060 XT only, NVIDIA unchanged).
