# Local PR drafts

These drafts are private to integration. Submit each from its topic branch after review. The fourth depends on the third. Recheck upstream before submission.

## Recompute KWin routing after Safe Detach on Bazzite

Branch `fix/bazzite-kwin-env` against master.

The pre-start generator can inherit its previous EnvironmentFile. On AMD reattach this pairs an external-first DRM list with an internal render pin. Clear only matching previous pins before recomputing routing on Bazzite AMD/Intel installs. A manual override identical to the last output cannot be distinguished from inherited state.

Four of ten tests failed on 0.7.322. All ten pass with the fix, including a simulated NVIDIA cycle. Run `python3 tests/test_bazzite_kwin.py`. Verified one KDE cycle on Bazzite Deck 45 with Legion Go S and RX 9060 XT. KWin reported RX on card1, Z1 Extreme after Safe Detach, then RX on card0 after physical USB4 reconnect. The internal KWIN_RENDER_NODES pin cleared and external 1080p144 returned. The previous workaround was absent.

## Report drm-utils for missing modetest on Bazzite

Branch `fix/bazzite-modetest` against master.

On Bazzite 45, rpm reports drm-utils as the owner of /usr/bin/modetest. Retain the libdrm hint elsewhere, including Arch-based systems. No dependency installation. Run `bash tests/test_modetest_hint.sh` to check both hints with the tool present and missing.

## Select a removable GPU for stock Gamescope on Bazzite

Branch `fix/bazzite-amd-gamescope` against master.

AMD/Intel installs skip the NVIDIA GBM build. Install a session hook independently of that component for steam and ogui-steam. Use a connected output on a single eligible removable GPU and respect explicit preferences outside Safe Detach. Keep user-owned client scripts intact.

Run `python3 tests/test_bazzite_gamescope.py`. On Bazzite Deck 45 the integrated build selected RX 9060 XT via RADV and DP-1. NVIDIA setup and switching back to NVIDIA used the original generated hook in isolated installer fragments. One Game Mode Safe Detach and reconnect selected Z1 Extreme at 1920x1200 120 Hz, then RX 9060 XT at 1920x1080 144 Hz. No physical NVIDIA or Intel tests.

## Keep the Legion Go S panel off while Gamescope drives the RX 9060 XT

Branch `fix/bazzite-legion-panel` against `fix/bazzite-amd-gamescope`. Submit after the session hook lands.

On Legion Go S 83N6, brightness zero can leave a faint glow. Validate the actual Gamescope route, disable the unique eDP CRTC and release DRM master while keeping the descriptor open. Close on session loss, detach, touch picture or monitor loss. Scope wake retries to the active session and restore saved brightness on detach. Only Bazzite AMD installations with 1002:15bf and removable 1002:7590 qualify.

Run `python3 tests/test_legion_panel.py`. Ten simulated checks passed. In a real Game Mode start on Bazzite 45, DP was enabled and On, eDP was disabled and Off, and the DRM master release succeeded. A physical Game Mode cycle restored the internal display on Safe Detach and disabled it again after USB4 reconnect. In a short suspend with Horizon Zero Dawn Remastered running, the helper reported eDP off 1.13 s after suspend exit. On the final cold boot with the dock connected, Gamescope selected RX and DP-1 at 1080p144 and Buddy held eDP off. An earlier boot was cut short by the shutdown guard.

## Avoid restarting a running Gamescope session on a redundant DRM attach

Branch `fix/bazzite-repeated-attach` against master.

A dock can be present at login without a previous session move. On wake an automatic DRM attach then restarts Game Mode on the very display already in use. Skip that switch only for the verified active Bazzite AMD Legion Go S 83N6 + removable RX 9060 XT route. Preserve manual requests, forced switches and NVIDIA handling.

Run `python3 tests/test_bazzite_attach.py`. Reproduced on the original code. The integrated build kept the same Gamescope process across one real suspend after removing the old empty move marker. A subsequent physical USB4 reconnect triggered the expected switch back from Z1 Extreme to RX 9060 XT in Game Mode. Gamescope and Horizon Zero Dawn Remastered retained their PIDs across a short sleep. This run did not independently verify the new attach guard, as the explicit skip log was absent.
