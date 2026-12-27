# Local EGPU Buddy PR drafts

As of 28 December 2026, upstream master was at `4ae6d0d` (0.7.322). Keep these drafts on the integration branch. Recheck the base, diff and owner approval before submission. Submit each change from its topic branch. Omit the branch and revision metadata from the PR body. No releases have been built.

## Explain how to install missing modetest on Bazzite

`fix/bazzite-modetest` · `321a029` · first candidate

### Why

On Bazzite 45, the installer suggests libdrm when modetest is missing. The file is shipped in a separate package. On the test system, `rpm -qf /usr/bin/modetest` returned `drm-utils-2.4.134-2.fc45.x86_64`.

### Change

The graphical progress window can hide missing-tool warnings. After a successful Bazzite core installation, show a dismissible warning if modetest is unavailable. Explain how the internal backlight can stay on, show `sudo rpm-ostree install drm-utils` and remind users to reboot. The terminal preflight and installation log include the same guidance. The documentation includes a verification step. No automatic package installation, reboot or new Decky dialog.

### Verification

Run `bash -n install.sh`, `bash -n installer/steamos-egpu-buddy` and `bash tests/test_modetest_hint.sh`. The test exercises the real preflight and final dialog fragments with stub tools. Eight preflight combinations and 32 final dialog cases passed, including failure, closing the warning, skipping core and having modetest available. Package ownership was verified on Bazzite 45. The screenshot shows the real Zenity 4.2.2 warning invoked in isolation on Xvfb with the arguments from the installer. The full graphical installation was not run.

<!-- Attach the verified modetest-bazzite.png here before submission. -->

### Release note

Explain how to install drm-utils when modetest is missing and the internal display may stay lit (Bazzite only, SteamOS and CachyOS unchanged).

## Respect explicit translated DMA on Bazzite AMD and Intel installs

`fix/bazzite-amd-iommu` · `021f711`

Buddy can request `iommu=pt` on a deployment that explicitly requests `iommu.passthrough=0`. Check the running command line and the staged rpm-ostree configuration independently, including when Selfheal asks whether a reboot is pending. Skip adding the passthrough token for an explicitly translated deployment. Leave existing arguments in place. Fail the write if the configuration read fails or returns no data.

Run `python3 tests/test_bazzite_iommu.py`. Six fixtures passed, including a failed command with partial output, different live and staged policies and other installation types. On a Bazzite 45 Legion Go S with an RX 9060 XT, the earlier implementation was tested after separately removing the pre-existing passthrough token. The default domain was translated and the local anti-cheat readiness check returned 10/10. This does not establish compatibility with any particular game. The latest policy isolation and read-failure handling were tested in fixtures only.

**Release note** — Respect explicit translated DMA when checking or applying rpm-ostree arguments (Bazzite AMD/Intel installs only, NVIDIA unchanged).

## Require evidence of a hung-task panic before repeating poweroff

`fix/bazzite-amd-shutdown-guard` · `1439385`

A fast manual boot after shutdown can fall inside the recovery window. A recent marker alone cannot establish that the previous boot panicked. Check that the guard can be armed, restore previous settings on setup failure and require a newer matching pstore record before powering off again.

Run `python3 tests/test_bazzite_shutdown.py`. Eight cases passed, including unavailable sysctls, missing pstore, unrelated records, a matching panic and other platforms. One physical Bazzite 45 AMD shutdown after Safe Detach and reconnect was followed by a successful boot within the previous window. Panic recovery was simulated. No deliberate hardware panic was performed.

**Release note** — Avoid a spurious second poweroff after a quick boot (Bazzite AMD/Intel installs only, NVIDIA unchanged).

## Avoid stale Steam samples in the Bazzite KDE flight recorder

`fix/bazzite-amd-recorder` · `5bdd601`

After leaving a Steam game for KDE Wayland, a previous app ID and GPU selection can survive in the recorder loop. With no Gamescope PID, the limiter lookup reads `/proc//environ`. On the Bazzite AMD/Intel path, clear stale game state when the reaper is gone and skip the Gamescope limiter lookup in KDE. Preserve card telemetry and CPU sampling for a live desktop game.

Run `python3 tests/test_bazzite_recorder.py`. Two of four fixtures reproduced problems on 0.7.322. All four pass with the patch. They cover idle KDE, a current desktop game, a Gamescope limiter and other installations. The errors were observed on a Bazzite AMD machine. The fix has only been exercised with simulated processes.

**Release note** — Stop sampling an exited game and skip the missing Gamescope limiter in KDE Wayland (Bazzite AMD/Intel only, NVIDIA unchanged).

## Recompute KWin routing after Safe Detach on Bazzite

`fix/bazzite-kwin-env` · `92bf19a`

The pre-start generator can inherit its previous EnvironmentFile. On AMD reattach this pairs an external-first DRM list with an internal render pin. Clear only matching previous pins before recomputing routing on Bazzite AMD/Intel installs. A manual override identical to the last output cannot be distinguished from inherited state.

Four of ten tests failed on 0.7.322. All ten pass with the fix, including a simulated NVIDIA cycle. Run `python3 tests/test_bazzite_kwin.py`. Verified one KDE cycle on Bazzite Deck 45 with Legion Go S and RX 9060 XT. KWin reported RX on card1, Z1 Extreme after Safe Detach, then RX on card0 after physical USB4 reconnect. The internal KWIN_RENDER_NODES pin cleared and external 1080p144 returned. The previous workaround was absent.

**Release note** — Recompute KWin routing after Safe Detach (Bazzite AMD/Intel installs only, NVIDIA unchanged).

## Select a removable GPU for stock Gamescope on Bazzite

`fix/bazzite-amd-gamescope` · `2eed183`

AMD/Intel installs skip the NVIDIA GBM build. Install a session hook independently of that component for steam and ogui-steam. Use a connected output on a single eligible removable GPU and respect explicit preferences outside Safe Detach. Keep user-owned client scripts intact.

Run `python3 tests/test_bazzite_gamescope.py`. On Bazzite Deck 45 the integrated build selected RX 9060 XT via RADV and DP-1. NVIDIA setup and switching back to NVIDIA used the original generated hook in isolated installer fragments. One Game Mode Safe Detach and reconnect selected Z1 Extreme at 1920x1200 120 Hz, then RX 9060 XT at 1920x1080 144 Hz. No physical NVIDIA or Intel tests.

**Release note** — Select a connected removable GPU for stock Gamescope (Bazzite AMD/Intel session installs only, NVIDIA unchanged).

## Keep the Legion Go S panel off while Gamescope drives the RX 9060 XT

`fix/bazzite-legion-panel` · `f94ff1a` · depends on `fix/bazzite-amd-gamescope`

On Legion Go S 83N6, brightness zero can leave a faint glow. Validate the actual Gamescope route, disable the unique eDP CRTC and release DRM master while keeping the descriptor open. Close on session loss, detach, touch picture or monitor loss. Scope wake retries to the active session and restore saved brightness on detach. Only Bazzite AMD installations with 1002:15bf and removable 1002:7590 qualify.

Run `python3 tests/test_legion_panel.py`. Eleven simulated checks passed. The child now checks the installed vendor, platform and APU before opening the device. These latest checks were exercised in fixtures only. In a real Game Mode start with the previous implementation on Bazzite 45, DP was enabled and On, eDP was disabled and Off, and the DRM master release succeeded. A physical Game Mode cycle restored the internal display on Safe Detach and disabled it again after USB4 reconnect. In a short suspend with Horizon Zero Dawn Remastered running, the helper reported eDP off 1.13 s after suspend exit. On the final cold boot with the dock connected, Gamescope selected RX and DP-1 at 1080p144 and Buddy held eDP off. An earlier boot was cut short by the shutdown guard.

**Release note** — Keep eDP off in Game Mode and restore the panel on detach (Bazzite AMD on Legion Go S 83N6 with RX 9060 XT only, other setups unchanged).

## Avoid restarting a running Gamescope session on a redundant DRM attach

`fix/bazzite-repeated-attach` · `79fb229`

A dock can be present at login without a previous session move. On wake an automatic DRM attach then restarts Game Mode on the very display already in use. Skip that switch only for the verified active Bazzite AMD Legion Go S 83N6 + removable RX 9060 XT route. Preserve manual requests, forced switches and NVIDIA handling.

Run `python3 tests/test_bazzite_attach.py`. Reproduced on the original code. The integrated build kept the same Gamescope process across one real suspend after removing the old empty move marker. A subsequent physical USB4 reconnect triggered the expected switch back from Z1 Extreme to RX 9060 XT in Game Mode. Gamescope and Horizon Zero Dawn Remastered retained their PIDs across a short sleep. This run did not independently verify the new attach guard, as the explicit skip log was absent. Five isolated attach tests passed. The latest change only isolates the test shell from startup files.

**Release note** — Skip redundant automatic attach when Gamescope already drives the dock (Bazzite AMD on Legion Go S 83N6 with RX 9060 XT only, NVIDIA unchanged).
