# Coordination history

2026-12-29T18:18:03+03:00 LAB-054 combined LAB-003 and LAB-051 in 02e7ed3, integrated in b1aa317. Three new tests failed before the change. All 13 routing suite tests, 28 Python tests on the simulated merge with fe1291d, shell syntax and modetest checks, and 72 integration tests passed. Saved choices tested offline only. No installation or push. Ownership released.

2026-12-29T18:10:49+03:00 LAB-053 published only fix/bazzite-kde-monitor-return at 67ca8ed. Verified https://github.com/denver8989/EGPU-Buddy/pull/16 open for review against master with two files. No system changes. Ownership released.

2026-12-29T18:03:34+03:00 LAB-052 prepared the LAB-048 PR draft using LAB-047 hardware results. Both remote master refs matched fe1291d. Clean topic 67ca8ed passed diff check, bash syntax, 18 Python tests and the modetest shell suite. No code change, live action, push or PR. Ownership released.

2026-12-29T17:02:22+03:00 LAB-047 completed all nine scenarios on 83N6. T7 passed with LAB-051 (6ee4ddc). Cold boot c9f2fb19 with AG02 attached and DP unplugged showed the Bazzite logo and Steam on the panel, followed by a successful KDE transition. Gamescope selected Z1 Extreme and eDP-1 at 16:02:13. KWin rendered on Z1 with eDP enabled and on. RX 7590 remained enumerated. T4 remains a separate observation. After DP returned, the external display worked at 1080p144 while KWin continued rendering on Z1. The cause remains unconfirmed.

2026-12-29T16:00:57+03:00 LAB-047 T5 and T6 passed on 6ee4ddc. Owner confirmed Steam appeared quickly on the panel and backlight went fully off after DP returned. T7 cold start authorized after the fix. Pre-poweroff checkpoint, boot 623f77b0. Ownership released.

2026-12-29T15:59:50+03:00 LAB-051 installed 6ee4ddc. T5/T6 telemetry confirmed Z1 eDP then RX DP and eDP Off. Await visual feedback before T7. Ownership released.

2026-12-29T15:55:09+03:00 LAB-047 owner confirmed T5 failed (black backlit panel, no Steam UI) and T6 partially recovered (external image, black panel still lit). T7 pending separate poweroff consent.

2026-12-29T15:54:06+03:00 LAB-047 T3–T6 measured. KDE started on Z1 and kept it after DP return. Gamescope selected RX with a virtual screen until DP returned. See LABAMAN. Await owner observations and separate cold start approval. Ownership released. Temporary lab047-final expires at 16:46 MSK or shutdown.

2026-12-29T15:42:07+03:00 LAB-050 passed one KDE Safe Detach and USB4 reconnect on 089ddf4 with the upstream 0.7.324 KWin helper. RX card1 to Z1 to RX card0, internal pin cleared, DP 1080p144 restored. Ownership released.

2026-12-29T15:40:07+03:00 LAB-047 T8/T9 passed on 089ddf4. DP absent for about 66 seconds, RX rendering on internal panel. Monitor restored at 1080p144. Buddy skipped logout at 15:37:20 MSK. KWin PID 12052 persisted through 15:39:51. Ownership released.

2026-12-29T15:23:23+03:00 LAB-047 T1/T2 passed on the installed 089ddf4 build. At 15:20:27 MSK Buddy logged “KWin already rendering on card1, skipping logout for DP-1”. KWin PID 12052 and session 3 persisted past 150 seconds. No logout request. Ownership released.

2026-12-29T15:09:53+03:00 LAB-049 installed local integration 089ddf4 (0.7.324) with owner approval. Verified ten SHA-256 matches and the backup, running and saved kernel arguments, active recorder and RX renderer. Ownership released.

2026-12-29T15:06:07+03:00 LAB-048 integrated upstream fe1291d and separate KDE monitor return fix 67ca8ed in 8812673. Offline checks passed. The live predicate matched the active RX desktop. Hardware cycle pending under LAB-047. Ownership released.

2026-12-29T11:57:42+03:00 LAB-047 paused after a confirmed unintended Buddy logout on monitor return in KDE. Owner reported Konsole blocked logout and no manual exit. Save work before any further display test. Next reproduce the redundant KDE attach offline. No runtime edits or installation.

2026-12-29T11:22:53+03:00 LAB-045 submitted [PR #15](https://github.com/denver8989/EGPU-Buddy/pull/15) from Labaman:fix/bazzite-kwin-env at ad84b77 against master at e40f89e. Verified open for review, two files and exact draft body. No branch push or installation. Ownership released.

2026-12-29T11:21:29+03:00 LAB-042 and LAB-043 completed. Local, fork and upstream master matched e40f89e (0.7.323). PR #14 merged at 0382427. Integration c907d23 added version and documentation only. Offline tests passed. No installation, push or new PR. Ownership released.

2026-12-29T11:12:51+03:00 LAB-041 adopted local/legion-base 7a01921 in integration commit c6c2035. Keep all eight fixes including Flight Recorder. Retired the profile switches. Offline validation only. No installation or publication. Ownership released.

2026-12-29T10:41:59+03:00 LAB-040 checked mixed detector versions offline. Keep 7a01921 as the daily candidate. Leave 72028e3 isolated. No installation or publication. Ownership released.

2026-12-29T10:37:59+03:00 LAB-038 submitted [PR #14](https://github.com/denver8989/EGPU-Buddy/pull/14) from Labaman:fix/bazzite-modetest at 55f62d8 against master at 4ae6d0d. Verified open, ready for review, four files and approved text. No attachment, branch push or merge. Ownership released.

2026-12-29T10:35:35+03:00 LAB-038 prepared the first PR locally. See LABAMAN-PR-DRAFTS.md. Verified 55f62d8 against 4ae6d0d, 42 simulated checks, Zenity on Xvfb and package ownership. No installation, push or GitHub submission. Ownership released.

2026-12-29T10:32:03+03:00 LAB-039 completed the device audit. Prototype local/legion-detect 72028e3 on c632257. Detector selftests, 57 Python tests, shell syntax and installer tests passed. Real detection only. No installation, merge or publication. Ownership released.

2026-12-29T10:26:25+03:00 LAB-037 completed local/legion-minimal c632257 on 4ae6d0d. Reduced build passed 57 Python tests and the installer suite. Two separate desktop recorder cases require the optional fix retained in 7a01921. See LABAMAN.md. No deployment or publication. Ownership released.

2026-12-29T10:21:54+03:00 LAB-036 completed the local candidate at local/legion-base 7a01921 from 6170121. 61 Python tests and the modetest shell suite passed. Read-only checks on the Legion passed. No install, merge, reboot, push or PR. Ownership released.

2026-12-29T01:06:29+03:00 LAB-035 recorded the December 29 primary Legion configuration and cold start. See integration_eGPU.md and LABAMAN.md. Local documentation only. No installation, repeat hardware cycle or publication.

2026-12-28T20:30:36+03:00 LAB-034 reviewed six omissions. Retain all six for the stated scope. See integration_eGPU.md for results, local installation and upstream boundaries. Private D archive restored and verified, 56 tests passed. No hardware installation or publication. Ownership released.

2026-12-28T20:27:20+03:00 LAB-033 scoped the smallest candidate evaluated so far against 4ae6d0d. See integration_eGPU.md. Core passed 51 tests, core plus local profiles 56. Only full integration was hardware tested. No deployment, publication or further experiments authorized. Ownership released.

2026-12-28T20:15:39+03:00 LAB-032 read-only PCIe review. On this Navi 44 and kernel the SMU PCIe force callback returns success without applying the requested level. Do not treat C as a proven PCIe lock. Audio cause unresolved. No hardware writes or test authorization. Ownership released.

2026-12-28T20:09:17+03:00 LAB-032 passive review only. Owner declined playback. RX FIFO messages recurred under light desktop load without detach. Compare matched monitor playback on C and D only if separately authorized. No system changes or pending actions. Ownership released.

2026-12-28T19:52:10+03:00 LAB-032. RX HDA status 0x08 and 0x28 both include FIFO error. Await approval for two targeted silent playback trials on D. No host changes. No root cause established. Ownership released.

2026-12-28T19:49:53+03:00 LAB-015 complete for the tested 83N6 and RX 9060 XT. Owner confirmed docked cold start. D remains active, C is the rollback baseline. BDM, both idle detach cycles, Horizon resume and cold start passed. LAB-032 remains open for audio comparison. No further power actions authorized. Ownership released.

2026-12-28T19:42:01+03:00 LAB-015 D cold start checkpoint. Owner gave the go-ahead after the poweroff request. One docked poweroff follows. Treat permission as consumed. Compare private egpu-lab015-cold snapshot, shutdown journal and boot count. Verify RX, BAR, screens, auto DPM, Selfheal and EAC. Ownership released.

2026-12-28T19:30:48+03:00 LAB-015 D owner-run Horizon sleep passed. Owner confirmed button wake, normal gameplay and sound, then manual exit. LAB-032 remains open. Cold start pending explicit poweroff approval. Check previous shutdown, boot count, DPM, BAR, screens, Selfheal and EAC on return. Ownership released.

2026-12-28T19:20:35+03:00 LAB-015 D owner confirmed normal monitor sound, no flashes during switching and a fully dark internal screen after reconnect. LAB-032 remains open. Recorder shows KDE by 19:18:34 MSK. RX audio DMA messages recurred at 19:19:31 through at least 19:20:08 in KDE (0x28 and 0x08). Kernel suppressed callbacks, so message counts are not event totals. Cause unknown. Next compare audio under matched conditions. No live actions approved. Ownership released.

2026-12-28T19:19:07+03:00 LAB-015 D Game Mode graphics round trip passed. LAB-032 tracks RX audio DMA bursts. Ask owner about sound and image. No further live actions approved. Ownership released.

2026-12-28T19:15:34+03:00 LAB-015 D passed one approved KDE Safe Detach and reconnect. Waydroid stopped. KWin RX to Z1 to RX verified. Approval consumed. Game Mode cycle requires separate approval. Ownership released.

2026-12-28T19:13:17+03:00 LAB-015 D sustained BDM check passed. Same process for 2 h 51 min 32 s through 19:12:43 MSK. All 2982 RX samples auto. Game still running at inspection. Next seek approval for KDE Safe Detach after game exit. No host actions approved. Ownership released.

2026-12-28T16:44:01+03:00 LAB-015 D passed initial 22 min of BDM. Same main PID through 16:43:33 MSK. All 382 RX readings auto. If play continues, compare 76 minutes at 17:37:11 MSK. Detach and sleep still pending separate approval. Ownership released.

2026-12-28T16:24:05+03:00 LAB-015 D early BDM load. Owner launched the game, main PID 45889 observed through 16:23:47 MSK. RX stayed auto. Recheck PID, recorder and kernel after sustained play. No power actions approved. Ownership released.

2026-12-28T16:20:04+03:00 LAB-015 D boot verified on 83N6. RX auto in Gamescope and KDE, keeper inactive, EAC readiness 10/10. Reboot approval consumed. Next compare owner-run BDM load with C. Detach and sleep on D pending separate approval. Ownership released.

2026-12-28T16:17:22+03:00 LAB-014 complete for the tested 83N6. Keep C as the rollback baseline. Boot, KDE and Gamescope Safe Detach, short sleep, Horizon resume and docked cold start worked without the five Buddy PCIe and Thunderbolt arguments. LAB-017 and LAB-018 remain separate. LAB-015 D staged with owner approval. Only amd_tuning changed to automatic, root:root 0644. Saved C and boot baseline in private egpu-lab015 state. rpm-ostree kargs unchanged. One approved docked reboot follows this checkpoint. Treat permission as consumed. Compare boot ID before proceeding. Check DPM, keeper, RX BAR, nodes, screens, Selfheal and EAC on return. No further power actions. Ownership released.

2026-12-28T16:14:36+03:00 LAB-012 passed one docked cold start on profile C, Bazzite AMD 51c711b. No repeated poweroff. Early PCIe link loss recovered before Gamescope. No further power actions authorized. Long sleep and touch deferred. Ownership released.

2026-12-28T16:08:29+03:00 LAB-012 pre-poweroff checkpoint. Owner authorized one docked poweroff after saving work. Treat authorization as consumed. Await manual cold start. Compare the private egpu-lab012-cold snapshot with the new boot, inspect previous shutdown, recovery guard, Selfheal, RX and panel. Long sleep and touch deferred by owner. Bazzite Deck 45.20261228, profile C, KDE on RX, DP-7 On, eDP Off, Waydroid stopped. Shutdown service active and three teardown hashes matched. Ownership released.

2026-12-28T16:03:54+03:00 LAB-009. Two owner-operated Horizon cycles passed on 51c711b, profile C. First wake coincided with mouse movement. Second wake used the power button with keyboard and mouse untouched. Neither reported as spontaneous. Long sleep and touch remain pending. Ownership released.

2026-12-28T14:17:09+03:00 LAB-009 idle sleep passed on 51c711b with profile C. Owner confirmed a button wake, normal operation and manual return to KDE. Next seek approval for a separate Horizon sleep cycle. Ownership released.

2026-12-28T14:13:20+03:00 LAB-008. Owner confirmed normal colors on reconnect and a fully dark internal panel. LAB-018 did not recur in this cycle.

2026-12-28T14:11:51+03:00 LAB-008 passed the idle Game Mode round trip on 51c711b, profile C. RX to Z1 and back to RX. Two PCI bridge power errors at physical disconnect. Visual observations pending. Next seek approval for the LAB-009 sleep check. Ownership released.

2026-12-28T14:08:38+03:00 LAB-007 passed on 51c711b. One approved KDE cycle returned KWin from RX to Z1 and back to RX at 1080p144. Waydroid stopped. Next LAB-008 requires approval for Game Mode and detach. Ownership released.

2026-12-28T14:06:16+03:00 LAB-016 verified on the owner-run Horizon Zero Dawn Remastered to KDE Wayland transition. The recorder kept its PID and continued RX sampling. Next seek approval for a KDE Safe Detach cycle on this revision. Ownership released.

2026-12-28T13:10:21+03:00 LAB-030 complete. Owner approved 17 replacements and a recorder restart. Installed the 51c711b runtime on Bazzite Deck 45.20261228. All 25 audited hashes matched. Next obtain session approval for LAB-016, keeping the recorder running across a Steam game exit and return to KDE. Ownership released.

2026-12-28T13:06:27+03:00 LAB-031. Published integration through 3e531aa and seven updated topics to Labaman/EGPU-Buddy. Verified all nine topic tips. Ownership released.

2026-12-28T13:04:54+03:00 LAB-029 complete locally. Session hook protection, NV dialog exclusions and scoped DMA, recorder and panel checks passed on review/eight 6170121 and integration 51c711b. Next compare installed files and Selfheal with the candidate before approved device tests. Ownership released.

2026-12-28T11:13:19+03:00 LAB-028 complete. Four NV track guards and fixtures committed locally. All nine topic suites passed. See integration_eGPU.md for review/eight b95ad30 and integration ed39429. Local work awaits publication. Next LAB-016 device validation with fresh approval. Ownership released.

2026-12-28T10:51:55+03:00 LAB-028. Nine topic builds and integration passed fixtures. Resume shared script review in integration_eGPU.md. Trial initializer removal reverted due to inherited state. Local documentation edits pending. Ownership released.

## 2026-12-28T10:48:45+03:00 — Codex lab-20261228-104605-msk

LAB-027. Wrote the fork-only [integration plan](../integration_eGPU.md). Review upstream compliance before device tests. Documentation checks only. Ownership released.

## 2026-12-28T02:13:38+03:00 — Codex lab-20261228-021305-msk

LAB-026. Condensed the Bazzite modetest draft, retaining the release scope, package evidence and test limits. No push or submission. Ownership released.

## 2026-12-28T02:10:36+03:00 — Codex lab-20261228-020905-msk

LAB-025. Captured the English Zenity warning from 321a029 on Xvfb. Verified the screenshot and updated the local draft. No installer run or publication. Ownership released.

## 2026-12-28T02:07:40+03:00 — Codex lab-20261228-020704-msk

LAB-024. Published fix/bazzite-modetest at 321a029 and integration/legion-go-s at 8aeed9a to Labaman/EGPU-Buddy. Both remote tips matched. This follow-up records the push. No upstream PR or release. Ownership released.

## 2026-12-28T02:06:14+03:00 — Codex lab-20261228-020347-msk

LAB-023. Added optional Bazzite core installer guidance and updated the PR draft. Topic 321a029 integrated at e17f3ad. Tests passed. No installation or push. Ownership released.

## 2026-12-28T01:58:51+03:00 — Codex lab-20261228-015727-msk

LAB-022. Owner authorized publication to Labaman/EGPU-Buddy. Verified nine topic branches and integration/legion-go-s at b267687 against origin. Master matches upstream at 4ae6d0d. No host changes, release or upstream submission. Ownership released.

## 2026-12-28T01:56:19+03:00 — Codex lab-20261228-015449-msk

LAB-021. Restored English throughout the local documentation at the owner's request. Kept the original task states, historical evidence and upstream sections. No deployment or publication. Ownership released.

## 2026-12-28T01:51:44+03:00 — Codex lab-20261227-233823-msk

LAB-016 and LAB-020 completed locally. Reviewed nine branches and eight drafts. At a637e56, 56 Python tests and the shell test passed. Templates were checked separately. No installation or publication. Ownership released.


## 2026-12-28T01:46:45+03:00 — Codex lab-20261227-233823-msk

LAB-020. Integrated 021f711, f94ff1a and ff239b1. Resolved the egpu-kernel-cmdline conflict while preserving user pci= arguments on C/D. Passed 52 tests and the package hint check. Claimed LAB-016 for a local recorder fix without installation.


## 2026-12-27T23:39:45+03:00 — Codex lab-20261227-233823-msk

LAB-019 completed. Upstream sections preserved. Earlier free-form entries are available at 1d51760. LAB-020 in progress. No new device actions.


## 2026-12-27T23:06:21+03:00 — Codex LAB-014

LAB-014 C BDM PID 505468 still running after 76 min at 23:05 MSK. No logged PCIe loss or GPU reset. Variable load. Check end of run before D.

## 2026-12-27T21:55:41+03:00 — Codex LAB-014

LAB-014 C BDM load started. Owner switched Waydroid to RX renderD129 and manually relaunched BDM at 21:49:36 MSK. Early samples only. Long run pending.

## 2026-12-27T21:26:39+03:00 — Codex LAB-014

LAB-014 C idle power-button suspend restored RX and Gamescope. Owner confirmed manual button wake after 25.64 s of suspend. Earlier systemctl idle wake unexplained. No further live actions approved.

## 2026-12-27T21:23:41+03:00 — Codex LAB-014

LAB-014 C Horizon resumed normally after button wake and owner closed it manually. Earlier idle suspend woke spontaneously. Trigger unknown. No further live actions approved.

## 2026-12-27T21:19:08+03:00 — Codex LAB-014

LAB-014 C docked Game Mode resumed with the same Gamescope process after a 7.63 s s2idle cycle. Wake source unresolved. No further live actions approved.

## 2026-12-27T21:16:38+03:00 — Codex LAB-014

LAB-014 C dock cycles passed functionally. User saw transient distortion then a blink and normal picture on Game Mode reconnect. HDR transition observed, cause unconfirmed. No live actions pending.

## 2026-12-27T21:13:19+03:00 — Codex LAB-014

LAB-014 C passed one idle Safe Detach and reconnect in each of KDE and Game Mode on 22eb36aa. RX renderD129, Waydroid previously set to Z1 renderD128. No live actions pending.

## 2026-12-27T21:09:02+03:00 — Codex LAB-014

LAB-014 C boot verified on 22eb36aa. EAC 10/10, RX in Game Mode and KDE. Waydroid stopped and still configured for renderD128 (now Z1). No further live actions approved.

## 2026-12-27T21:04:46+03:00 — Codex LAB-014/015

LAB-014/015 profiles installed, C staged only. Still booted on A (d87a3b05). No reboot authorized or scheduled.

## 2026-12-27T20:58:16+03:00 — Codex LAB-012

LAB-012 passed one docked power cycle on Bazzite AMD after KDE Safe Detach and reconnect. No repeat poweroff. No pending commands or live approvals.

## 2026-12-27T20:53:09+03:00 — Codex LAB-012

LAB-012 installed | Bazzite AMD/Intel only, NVIDIA unchanged. 1439385 integrated at 2702b69. Hardware shutdown test pending. No power actions approved or scheduled.

## 2026-12-27T20:48:53+03:00 — Codex baseline A

LAB-014/015 baseline A | Stage 0 accepted by owner. BDM stable for approximately three hours. LAB-012 shutdown guard next. No active claims or live actions scheduled.

## 2026-12-27T16:54:26+03:00 — Codex lab-013

Recorded user confirmation of full panel darkness, boot output, Game Mode and KDE video, and monitor speaker playback on 1f931d9b.

## 2026-12-27T16:52:44+03:00 — Codex lab-013

LAB-013 | verified on Bazzite AMD 1f931d9b | EAC readiness 10/10. Translated default, RX on Gamescope and KDE. No further live actions approved.

## 2026-12-27T16:49:49+03:00 — Codex lab-013

LAB-013 | staged | Bazzite AMD/Intel only, NVIDIA unchanged. 4d5ca40 integrated at 79ab50a. Waiting for new boot. No commands scheduled.

## 2026-12-27T16:09:08+03:00 — Codex lab-20261227-cold

LAB-009 RX cold start verified on final boot. Buddy requested poweroff on an intermediate boot. Manual versus automatic first start remains unconfirmed.

## 2026-12-27T15:39:32+03:00 — Codex lab-20261227-horizon

LAB-009 Horizon and Gamescope kept their PIDs across a short sleep. User confirmed Horizon resumed without lag or freezes and was closed manually. Controls and audio were not separately confirmed. No runtime edits.

## 2026-12-27T15:18:03+03:00 — Codex lab-20261227-gm

LAB-008 verified the Game Mode round trip. Updated local PR drafts with hardware results.

## 2026-12-27T15:14:31+03:00 — Codex lab-20261227-kde

LAB-007 real KDE Safe Detach and USB4 reattach verified. Updated private KWin PR draft.

## 2026-12-27T09:59:09+03:00 — Codex lab-20261227-attach

LAB-011 installed and verified on a real wake, no automatic Gamescope restart. Local only.

## 2026-12-27T09:44:40+03:00 — Codex lab-20261227-wake

LAB-009 measured one sleep. Opened LAB-011 for redundant attach. No runtime changes.

## 2026-12-27T09:33:00+03:00 — Labaman LAB-010, Codex lab-20261227-local

Archived live overrides, installed core and session from 97aaf51 with stock installer, validated Selfheal and one Game Mode start. Added local PR drafts. No upstream changes.

## 2026-12-27T09:25:03+03:00 — Labaman LAB-004/005, Codex lab-20261227-panel

Ported the verified resume snapshot into source templates on top of LAB-003. e522de1 and bfaaff2 tested locally. Live files matched the saved hashes before work. No changes to the running installation.

## 2026-12-27T09:18:14+03:00 — Labaman LAB-002/003, Codex lab-20261227-bz23

Integrated 567304e and 2eed183 locally. Verified the package hint and stock Gamescope selector. Local device query only. No installation or release.

## 2026-12-27T09:09:38+03:00 — Labaman LAB-001, Codex lab-20261227-0904-msk

Local integration of fix/bazzite-kwin-env (92bf19a). Reproduced stale generated KWin pins with synthetic sysfs. Four failures before and none after. No deployment, push or release. LAB-007 deferred.

## 2026-11-10 — Codex

- Established a shared handoff in the actual EGPU Buddy repo. The existing global `agent-handoff` helper targets the older, separate NV-EGPU-Buddy repo and was left unchanged.
- Preserved the clean working tree's existing unpublished code commit `a3feb2d`; did not run a release or touch the live system.
- Captured the owner's existing 0.7.251 approval, recent open tasks, and incomplete historical reconciliation. Claude was observed paused at its usage limit; no keys sent or process started.
- Reviewed coordination changes for runtime impact and internal links. Publication uses only the coordination paths, based on remote master, so pending product code stays local.
- 2026-11-10 Claude: released 0.7.251 (AMD/Titan Ridge Safe Detach releases DP-CEC adapter via /sys/bus/cec). Awaiting Ming report.

- 2026-11-10 — Codex: owner-approved animated GitHub banner replaces the static README header; validated GIF dimensions, 180 frames / 18 seconds / infinite loop and label alignment. Documentation/media only, no hardware actions. EGPU-018.

- 2026-11-16 — Codex: EGPU-020, separate hosted character narration preview for EGPU Buddy and NV GPU Buddy; six selectable music beds, full breathing at longer intervals, synchronized players, skippable real intro. Main presentation URL unchanged; media-only, no hardware actions. Natural-voice reference kept local.

- 2026-11-16 — Codex: corrected EGPU-020 after owner clarification: natural narration is the default on both main and preview pages; helmet voice with fun commentary is an optional selector. Per-mode chapter timings/scripts, six music choices, and default-on-reload verified locally. Media only.

- 2026-11-17 — Codex: presentation voice labels renamed, helmet slowed 5% with synchronized scenes and pitch preservation. Owner reports corrected natural voice lacks original rhythm/emphasis; natural unchanged, short performance-context comparison prepared for review. No hardware/app changes.

- 2026-11-17 — Codex: helmet narration slowed another 5% (0.9025 playback) and shared music raised 2 dB. Author delivery confirmation pending; no audio replacement or app/hardware actions.

- 2026-11-17 — Codex: owner-approved delivery trial expanded to both full App Author narrations (53 sections). Native speech with sentence pauses and retimed slides; text/pace/integrity/browser checks passed locally. Helmet slowdown and louder music preserved. No app/hardware work.

- 2026-11-17 — Codex: optional radio-host narration with dry jokes published for both presentations (0a5b9c4), 53 sections and public three-mode playback verified. Rejected first new helmet clone; v2 local audition uses actual new 5.589 s breath and voice conversion to supplied short voice reference. Full helmet unchanged pending sample review. No app/hardware actions.

- 2026-11-17 — Codex: approved v2 helmet voice rolled out to both full tracks, new complete native-speed breathing spaced >=56.5 s. Speech slowdown baked once; per-mode runtime rate=1. All 53 sections, waveform/encoded-breath integrity, other-mode preservation and local playback/end-sync checks passed. a846b82 pushed to gh-pages; no app/hardware actions.

- Public verification of a846b82 complete: both new helmet tracks and all three voice modes/music options pass live playback checks, author remains default. No outstanding work for the approved v2 rollout.

- 2026-11-18 — Claude (remote): SilverplayerX 0.7.303 reports analysed; 0.7.304 pushed to master (XG Mobile fan mode on every attach, report: running game launch command lines), release pending on owner machine (release-local.sh). Menu-fix-off test requested from tester.
- 2026-11-18 — Claude (remote): Mod Maniac diagnostic help (Extras toggle: other Decky plugins off via Decky's disabled_plugins, recommendations for mods / Proton builds, exact restore, uninstall restore) added to unreleased 0.7.304; desktop-detach DRM logging for the Ally. Release + hardware test pending.
- 2026-11-18 — Claude (remote): owner reproduces the stuck Steam logo on the LG2 (EGPU-STUCKLOGO, handed to the on-device session); 0.7.304 built and verified remotely but not publishable from the remote session; owner approved the release.
- 2026-11-23 — Claude (remote): installers detect an existing install (.run front end + one-line script), README "pick one method"; 0.7.309 on master, not released.
- 2026-12-03 — Claude (remote): QAM tab duplicate icons fixed (Decky tabs hook re-adds without removing); Bazzite /usr/local hidden by a system extension diagnosed (1khanfusion) + named in selfheal/report; 0.7.316 on master, not released.
