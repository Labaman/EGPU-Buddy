# Hardware scope review, 2026-12-29

## Current fork decision

2026-12-29T22:02:55+03:00 LAB-065 supersedes the earlier route proposals below. Local integration 0e935d9 combines 20cba77 and 188f9c8 by behavior. Do not merge either alternative or install their standalone scripts. Dynamic PCI IDs now govern Bazzite AMD Gamescope fallback and automatic attach. The tested gates for hardware blanking, KDE and kernel policy remain independent. Existing PR branches keep their published scope.

The two execution contexts are separate. The privileged attach worker never sources a user-writable hook. Run python3 -B agent-context/replay_attach.py on integration to compare 21 cases on each of two simulated AMD pairs (15bf/7590 and 1681/73bf without DMI). Five failing checks on the narrow candidate preceded the implementation. All 90 integration tests passed. Hardware validation is pending. Fresh move marks and the upstream stale-mark check still take priority. Actual audio sink selection, physical wake and blanking on monitor return have not been retested.

## Historical review before LAB-065

Compared integration 312711f with upstream fe1291d. The hardware evidence covers one Bazzite Legion Go S 83N6, Z1 Extreme, AG02 and RX 9060 XT. Simulated tests do not extend the hardware list. Keep the project's OS, installation and track checks. The AMD installation also covers Intel, so AMD GPU operations require an independent vendor check.

| Behavior | Current decision | Evidence required to widen |
|---|---|---|
| #14 modetest hint | Already distribution scoped | Package availability and command lookup |
| #15 KWin routing | Already session scoped | Recompute after detach using current DRM devices |
| #16 KDE automatic attach | Keep 83N6 and RX in open PR | Match the current renderer to the selected card. AMD text or an open fd alone is insufficient. Await maintainer feedback. |
| #17 Gamescope external selection | Already selects removable AMD/Intel by route | Keep explicit preferences, failed-start and detach checks |
| LAB-051 internal fallback in #17 | Keep tested pair | Identify a unique connected eDP and its GPU, derive its adapter, reject duplicate IDs and multiple docks, test absent saved DP and explicit eDP |
| LAB-011 Gamescope automatic attach | Prototype 20cba77 removes the DMI and fixed device ID | Confirm automatic skip log and unchanged PID, then verify a real reconnect still switches. Seek agreement before widening upstream. |
| LAB-012 poweroff guard | Already Bazzite AMD/Intel | Require evidence of a hung-task panic |
| LAB-013 IOMMU policy | Already Bazzite AMD/Intel | Respect explicit translated DMA. No universal EAC requirement inferred. |
| LAB-016 Flight Recorder | Already Bazzite AMD/Intel desktop scoped | Test missing Gamescope and stale Steam samples |
| LAB-004/005 internal panel | Keep tested pair | Verify active external route, unique panel CRTC, DRM master release, brightness recovery, touch and detach |
| LAB-056 external DP | Keep tested pair | Verify explicit panel choice, one DP, connector identity, master, PID lifetime, restore and suspend behavior |
| LAB-015 AMD tuning | Historical profile experiment | Check driver controls, permitted ranges and restoration before changing policy |
| LAB-014 PCIe and Thunderbolt | Retain local platform policy | Compare cold start after full dock power loss, link stability and undocked power before changing defaults |

## Combined panel review

Keep ed7d659 as one candidate after #17. Relative to 02e7ed3 it touches six files (+741/-4). The local eDP and DP snapshots 940d7f1 and 67bdc6d are review aids only. Isolated merge tests passed at 28 with #17, 40 with internal handling, 46 with both and 49 including #16. Integration passed 78 before the new prototype.

In egpu-crtc-off.py the external watcher restores DP and exits if the panel stops being active or DP wakes. The simulated panel-loss case recorded off then on. If Gamescope survives suspend, this helper has no rearm path. No hardware failure established. Before promising resume support, test explicit eDP through suspend and log PID, invocation, both connector states and restore on KDE return. Do not retry blindly during detach or output changes.

## Local attach prototype

20cba77 is an alternative to b977a73 based on fe1291d. Do not stack them. Only automatic attach is eligible. Require a removable AMD card, unique PCI ID pair among DRM cards, one Gamescope PID, matching adapter and first connector, primary node fd and connected, enabled, On output. These are route checks, not independent proof of Vulkan rendering. Ambiguity leaves the original switch path intact.

Original fixtures extended with another AMD ID and duplicate PCI IDs exposed two failures before the change. The prototype passed 23 tests standalone and 81 in a temporary 312711f copy with just the attach delta, plus bash syntax and modetest checks. No install or hardware run. Do not transfer the older hardware results to this revision.

## Attach overlap and branch composition

2026-12-29T21:42:47+03:00 LAB-061. All 12 published branch tips verified against origin. Fast-forwarded only integration to 312711f and panel to ed7d659. Local review snapshots and alternative 20cba77 remain private. No system changes.

The conditional boot unit left session choice to Bazzite on this boot. The screen watcher uses KWin and the desktop failover restores the panel. The Gamescope hook chooses a route when a process starts. None suppresses a DRM change arriving after startup. Boot bringup writes generic-attached without generic-session-moved. The upstream moved marker can skip subsequent attach jobs only after a move. Without that marker an automatic attach reaches egpu-gamemode-switch, which defers for a running game or restarts an idle session. The guard skips the switch, including the later audio follow and screen wake. Earlier platform and tuning calls still run.

At 2026-12-27 09:56:20 MSK the log records a skip on DP-1 near resume. This is historical evidence for the narrow guard only. In isolated decision replay after the marker check, fe1291d chose switch while e332a60, 312711f, installed egpu-generic and 20cba77 skipped on matching DP. All chose switch for manual attach, mismatched port and explicit eDP with an external event. The latter is a potential redundant restart. Keep the saved-DP return behavior verified in LAB-055 distinct. With multiple external ports the first connected output in generic may differ from the saved one. Probe these cases before changing behavior. The udev rule also matches only single-digit card numbers, unlike fixture card12.

A clean temporary combination of master plus Gamescope, combined panel, KDE return, repeated attach, IOMMU, recorder and shutdown passed 72 tests. Compared to 312711f only egpu-kernel-cmdline and its tests differed among runtime and test files (local PCI policy). Integration passed 78 tests, panel 31, panel merged with master 46. The modetest shell check passed on integration and the merged panel tree. The standalone panel base predates that check. The deferred profiles branch conflicts with the IOMMU topic in egpu-kernel-cmdline when independently recomposed. Its older history is already in integration. Do not reapply. The alternative guard conflicts with integration in egpu-generic and test_bazzite_attach.py. Replace the narrow implementation by delta if approved, never stack both.

## Route replay

2026-12-29T21:50:38+03:00 LAB-062. Run python3 -B agent-context/replay_attach.py with no argument, 20cba77 or fe1291d. Only the generic handler varies. All three use the integration session hook, detector output enumeration and switch deferral fragment. This isolates the attach decision, not a complete upstream installation. Twenty cases per handler. Fake Gamescope, sysfs, clock-aged markers, successful restart, and stubbed hardware, audio and wake actions. The route column predicts the next launch. It does not measure a rendered image. No hardware calls or session changes.

* 312711f and 20cba77 agree across the matrix. On an already active DP without a move marker they skip both an idle restart and an in-game pending request. fe1291d requests a restart or defers. The same difference holds for a saved DP that is the only connected port. Retain the guard.
* Explicit eDP already active, no marker, DP connected: a redundant request returns to eDP, creates a move marker and requests audio follow and DP wake on success. With a game running it creates gm-attach-pending instead. A pre-existing move marker can hide this bug. The pending file signals a deferred action, not an automatic restart after game exit.
* Saved DP-8 with DP-1 connected first: the hook honors the pick but generic uses the first enumerated output. It can restart even on active DP-8, then ask DP-1 to wake. Audio follow selects an available eGPU sink independently. The simulation establishes calls only, not the resulting sink or monitor state.
* Saved DP-8 absent, only DP-1 present: hook falls back to eDP. Unneeded restart sets generic-session-moved. Adding DP-8 immediately then exits at that marker before the guard. With an old marker and only the panel GPU open a subsequent event can retry. A second open RX primary fd can prevent that retry. No 90-second automatic retry was demonstrated.
* Without a marker the desired external return correctly requests a switch for automatic and saved DP. Pending detach and no monitor produce no switch.

Proposed boundary: preserve early anti-loop protection. Avoid creating a false marker by resolving the intended output before automatic Game Mode switch on the verified pair. Distinguish explicit eDP from temporary fallback. Skip only a verified already-correct session. Keep manual, forced and real return paths intact. Wake the selected active external connector only after verification. Do not force audio follow on a redundant event. Keep the privileged handler independent of user-writable scripts. Use paired tests for route agreement. No change to open PRs.

## Saved output fix

2026-12-29T21:55:23+03:00 LAB-063. Local candidate local/legion-attach-route 188f9c8 builds on the narrow b977a73 guard. No deployment or remote change. Keep separate from 20cba77. The Game Mode hook from #17 is the expected routing counterpart. Do not ship the guard in isolation before checking that combination.

Automatic Bazzite AMD attach on 83N6 and a single removable RX 9060 XT now consults the saved choice. The tested panel fallback requires the 15bf GPU. A matching session needs a unique Gamescope PID, environment, primary node and active connector. A verified match exits before marking a move or deferring a game. On switch success the new branch calls audio follow and requests wake only for a verified external target. The audio helper still chooses its own sink. No claims about actual audio, CEC or physical display state. Manual, forced, bringup, NVIDIA and the existing move-marker logic are unchanged.

Run python3 -B agent-context/replay_attach.py local/legion-attach-route. The 21-case fixture now simulates successful DP activation and a separate successful return code with no route change. Active eDP, active saved second DP and a missing saved DP with active panel skip redundant work. A different DP arriving before the saved DP creates no marker in that case. The saved port then switches and receives the wake request. The earlier guard still honors existing fresh marks and can retain an old one if Gamescope holds the RX primary fd. A switch that returns success on an unexpected route also retains its mark. Do not remove the anti-loop guard based on this simulation.

Three new tests failed on the original code. Candidate passed 11 topic tests, 84 in a temporary 312711f merge and 26 with fe1291d. Both temporary merges passed shell syntax and modetest checks. Next test explicit eDP during monitor reconnect and automatic DP return on an integrated build with permission. The panel helper's ability to blank a newly attached external port without restarting the current session is unverified.
