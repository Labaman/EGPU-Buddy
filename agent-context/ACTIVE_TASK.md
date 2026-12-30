# Labaman — task ledger as of 2026-12-30T02:25:38+03:00

2026-12-30T01:52:52+03:00 LAB-069 2be3b96 matches the installed helper and Selfheal on Legion. Both direct panel exit and LAB-064 B3 restored normal SDR. 96 tests, modetest hint, attach replay and diff checks passed. Owner requested publication to integration/legion-go-s. Verify origin after push. Next LAB-064 check requires separate permission for a fresh Game Mode session. Measure Horizon GPU engine activity separately from Gamescope on eDP. No release. Ownership released.

2026-12-30T00:48:52+03:00 LAB-068 owner requested fork publication. Decky eb2171c and manual attach 51bb578 passed the recorded Legion checks. Rebuilt plugin, checked types, Python syntax, screen info and route replay. Next LAB-064 B3 requires separate approval. No release.

Each done state covers only the stated result. Owner approval covered local fixes and the listed completed tests. Earlier permissions are exhausted. See LAB-022 for the fork publication. See LAB-038 for the first upstream PR. No release. See LABAMAN.md for measurements and limitations and HISTORY.md for the timeline. Unclaimed tasks have no reserved files.

## LAB-071 — Validate the explicit route guard | done | unclaimed | Bazzite AMD

2026-12-30T02:25:38+03:00 LAB-071 passed on Bazzite 45.20261228, Legion Go S 83N6, AG02 RX 9060 XT. Owner approved installation, session change, DP test and both fork branches. Installed integration d1ef65a egpu-generic and Selfheal, verified after return. Private backup egpu-lab071.nXdHaKEO. Automatic selected Z1/eDP at 02:22:08 MSK. Reconnecting DP triggered one restart to RX/DP-1 at 02:24:06, rc=0 and wake logged. Panel disabled and Off. Owner confirmed automatic transfer, full darkness and normal KDE colors. KWin on RX at 1080p144 SDR, monitor sink selected. No audio playback test. 99 tests and replay passed. Missing or wildcard route cases remain fixture-only. Publish integration and b452605 as fix/bazzite-gamescope-attach. Verify remote tips. PR #17 still open. No upstream submission or further hardware action. Ownership released.

2026-12-30T02:19:44+03:00 Owner requested the next step after LAB-070. Own ledger, history, handoff and private staging through verification. Baseline 63331de matched installed and Selfheal files after Bazzite substitutions. Candidate d1ef65a prepared. Confirm installation, monitor test and fork publication scope before proceeding.

## LAB-070 — Review Gamescope attach after monitor return | done | unclaimed | Bazzite AMD

2026-12-30T02:18:20+03:00 LAB-070 local review complete. Upstream fe1291d, open #16 67ca8ed and #17 02e7ed3 verified. Candidate local/attach70 b452605 touches only egpu-generic and its tests. Integration d1ef65a restores stock behavior for missing or wildcard routes. 37 standalone, 53 combined and 99 integration tests passed. See integration_eGPU.md for four expected scope differences in simulated launch selection. LAB-064 hardware coverage ends at 63331de. No install or push. Next recheck #17 before submitting the local Attach draft. Ownership released.

2026-12-30T02:14:59+03:00 Owner requested fork review and local Attach PR preparation. Own local/attach70 and integration egpu-generic and test_bazzite_attach.py, integration ledger, handoff, history, plan and PR drafts. Verify independent diff and replay against both open PRs before handoff. No publication or live action.

## LAB-069 — Trace AMD color state across Game Mode exits | done | unclaimed | Bazzite AMD

2026-12-30T01:52:31+03:00 Owner authorized fork push. Own helper, panel tests, ledger, history and handoff through publication. Verify remote before hardware work.

2026-12-30T01:47:03+03:00 LAB-069 handheld exit passed once. Owner approved installation and session change on Bazzite 45.20261228, 7.3.9-ogc1.1, Legion Go S 83N6 and AG02 RX 9060 XT. Local helper and Selfheal match 5e7daeadeaa953dc11ba36d9e95a623e3cd3bea3093fe1a14c1564355f09195e. Backup egpu-lab069-install.prJVYChy. Trace egpu-lab069.VZG9ZUyp/candidate. At 01:45:22 MSK Buddy blanked DP on switching to eDP. Atomic reset succeeded at :23. Active CRTC 123 and primary plane 83 changed from 10/1/8/3 and two LUTs to defaults with empty LUTs while HDR metadata remained. DP restored at 01:46:04, KDE cleared metadata at :07. Owner confirmed normal colors. Automatic restored and verified, KWin on RX at 1080p144 SDR, eDP off, observer stopped. Existing amdgpu input parameter warnings also preceded installation. Physical DP unplug and return during handheld use remains untested with this change. Separate consent needed for B3. No publication. Ownership released.

2026-12-30T01:43:08+03:00 LAB-069 candidate on da3a250, offline only. In the existing handheld session helper, require one active primary plane matching the RX DP framebuffer, BT.2020 PQ metadata, the observed AMD transforms and both LUT lengths. Only while DP is off, test a six-property atomic reset before committing without modeset. Replay matched panel/{028,029,052,054} only across 47 local dumps. 96 unit tests passed, including simulated commit rejection and DPMS restoration. Attach replay, modetest hint and diff checks passed. Both installed copies still match HEAD. Pending owner approval for installation and the handheld exit test. Verify driver acceptance, active plane and CRTC defaults, SDR appearance and Automatic. Ownership released.

2026-12-30T01:39:12+03:00 Owner requested the next step. Own egpu-crtc-off.py, tests/test_legion_panel.py, ledger, history and handoff. Check atomic color reset against saved traces before any live action.

2026-12-30T01:37:55+03:00 LAB-069 recovery confirmed on da3a250. Direct external Game Mode to KDE control looked normal. Switching Game Mode to the panel and returning directly to KDE reproduced washed-out SDR without touching DP or USB4. The active RX primary plane retained both LUTs matching B3 and the CRTC retained PQ after HDR metadata cleared. Starting from that affected KDE session, owner kept Game Mode on RX and confirmed normal colors on returning to KDE without Safe Detach. At 01:36:20 MSK Gamescope still had HDR metadata but active CRTC 123 and primary plane 83 had reverted to defaults with empty LUTs. At 01:36:33 KDE cleared metadata. Inactive planes 100 and 109 still held transforms. Check active bindings, not all planes. Automatic verified, observer stopped. Evidence in local egpu-lab069.VZG9ZUyp/{panel,recovery}. Single recovery, no permanent fix. Next review the display handoff before any new hardware test. No further live actions approved. Ownership released.

2026-12-30T01:35:35+03:00 Direct RX HDR exit at 01:33:07 restored SDR with default AMD properties and normal colors. Via Buddy panel with cables untouched, RX loaded PQ and both LUTs by 01:34:16 before switching at 01:34:22. At 01:34:47 KWin cleared HDR metadata but retained AMD settings. Owner confirmed washed-out colors. Same LUT hashes as B3. Automatic restored, observers stopped. Captures egpu-lab069.VZG9ZUyp and panel/. Recovery pending.

2026-12-30T01:31:40+03:00 Owner requested investigation after B3. Own ledger, history, handoff and local read-only capture helper. First compare direct RX HDR to KDE SDR with no cable or screen change on da3a250. No fix assumed.

## LAB-068 — Offer AMD monitor shortcuts from the panel | done | unclaimed | Bazzite AMD

2026-12-30T00:46:54+03:00 LAB-068 passed on Legion Go S with Bazzite and RX 9060 XT. Owner confirmed the external monitor card appeared on the main Buddy page and returned Game Mode to DP without opening Setup. Both directions verified. Automatic restored. Local changes installed, uncommitted and unpublished. Next LAB-064 B3 requires separate approval.

2026-12-30T00:46:07+03:00 LAB-068 installed three local Decky files with 0.7.324 release substitutions. Backup egpu-lab068.Z6XOVeht. Plugin loaded, both switch jobs succeeded on Legion Go S Bazzite AMD. RX DP-1 00:44:26 MSK, Z1 eDP-1 00:44:50 with DP Off a second later, RX DP-1 00:45:15 with panel Off. Await owner confirmation of shortcut use and visual result. KDE RX, monitor audio selected, Automatic restored and installed files verified. No game test, commit or push. Ownership released.

2026-12-30T00:44:03+03:00 Owner approved plugin install, session transition and Automatic restore. Own ledger, history and handoff until UI check.

2026-12-30T00:42:42+03:00 LAB-068 local uncommitted Decky change on 51bb578. Main view offers connected AMD eGPU targets from eDP-1 on Bazzite with the AMD install, using Setup wake filtering. No renderer claims changed. Baseline build matched tracked output. Build, typecheck, AST, screen info, 10 simulated backend and 7 UI cases plus game lock inspection passed. No install or push. Next obtain approval to install and repeat both directions via cards on hardware. Ownership released.

2026-12-30T00:41:14+03:00 Owner requested local fix after LAB-064. Base 51bb578. Own Decky main.py, src/index.tsx, dist, regression checks, ledger, history and handoff. Next build and simulate. No install or publish.

## LAB-066 — Synchronize published fork branches | done | unclaimed | fork only

2026-12-29T22:04:53+03:00 LAB-066 pushed 0e935d9 to Labaman integration/legion-go-s. All 12 published branch tips verified against local refs. Master matches upstream fe1291d. Local notes, replay and review branches remain unpublished. No upstream or live changes. Next LAB-064 with separate approval. Ownership released.

2026-12-29T22:04:38+03:00 Owner requested sync and push. Own local ledger, handoff and history until remote tips verified. Only integration is ahead, by 0e935d9. No upstream or live changes.

## LAB-065 — Unify AMD Gamescope selection and attach | done | unclaimed | Bazzite AMD fork

2026-12-29T22:02:55+03:00 LAB-065 local integration 0e935d9 supersedes both standalone candidates. 90 tests passed and 21 replay cases agreed across two simulated AMD pairs. No install or push. Use LAB-064 for the single combined hardware run, subject to approval. Installed and published integration still 312711f. Local coordination edits remain uncommitted. Ownership released.

2026-12-29T21:59:23+03:00 Owner requested removing model restrictions for routing and reconciling LAB-059 with LAB-063 in the fork. Own local/amd-gamescope-route from 312711f, egpu-generic, session hook, attach and Gamescope tests, integration ledger, replay, scope, handoff and history. Validate before fast-forward. No deployment or remote change.

## LAB-067 — Manual attach while eDP is selected | done | unclaimed | Bazzite AMD

2026-12-30T00:27:26+03:00 LAB-067 implemented in local integration 51bb578. Four regressions reproduced before editing. Passed 19 attach tests, 94 total, syntax, modetest and 28 paired simulations. Normal manual attach skips a verified matching route even with a move marker. Forced recovery still requests restart, avoiding DP wake and audio follow on a panel target. No Decky UI changes. Confirmation text can still predict a restart. No live install or push. Installed and published 0e935d9. EBUSY holder unverified. Next LAB-064 hardware retest requires approval for egpu-generic and Selfheal, then an eDP Game Mode test. Ownership released.

2026-12-30T00:25:12+03:00 Owner authorized local manual attach fix. Own local/amd-manual-attach egpu-generic and attach tests, integration replay, ledger, history and handoff. Verify explicit force, saved target changes and idle panel behavior before local integration. No installation or hardware change.

2026-12-30T00:23:35+03:00 LAB-067 owner confirmed both manual Attach presses. External DP woke but never displayed an image on either attempt. Steam returned on eDP. Both switches reported OUTPUT_CONNECTOR=eDP-1, yet the manual path requested DP wake and audio follow. The panel helper also restores DP on session exit. On the second restart logind returned EBUSY opening card2 (Z1); the next attempt succeeded. Holder unknown. Separate from automatic B2. No live changes. Ownership released. Review intended manual semantics before changing behavior. Keep explicit force and actual route changes distinct.

2026-12-30T00:23:35+03:00 Own ledger, history and handoff through evidence recording only.

## LAB-064 — Verify combined AMD routing on Legion | done | unclaimed | Bazzite AMD

2026-12-30T02:13:47+03:00 LAB-064 closed on 63331de. The owner confirmed both Automatic and saved DP-1 runs. Steam appeared on the handheld before reconnecting DP, switched to the monitor automatically, and the panel backlight went fully dark. KDE colors were normal after both runs. Automatic restored. Next review the attach follow-up against PR #17. Local notes pending commit. Ownership released.

2026-12-30T02:13:47+03:00 Codex return64 owns ledger, history, handoff and integration_eGPU.md through visual confirmation.

2026-12-30T02:13:00+03:00 LAB-064 Both monitor return checks passed in logs on 63331de. Automatic Z1/eDP to RX/DP at 02:05:18 MSK. Saved DP-1 unavailable at 02:09:30, Gamescope PID 152809 selected Z1/eDP without losing the preference. At 02:10:56 PID 170231 selected RX/DP after reconnection with matching EDID. One restart each, both switches rc=0, eDP disabled and Off, default sink moved to RX HDMI. No audio playback test. Automatic restored, temporary selection archived under /var/lib/nvegpu/lab064-return.vcntirI2. KWin on RX at 1080p144 SDR. No further live actions approved. Local plan and notes pending commit. Next review the attach follow-up against #17. Ownership released. Await owner visual confirmation before final closure.

2026-12-30T02:08:22+03:00 LAB-064 Owner approved two Game Mode cycles with DP unplugged at startup and temporary DP-1 preference. Integration 63331de. Automatic started Z1/eDP at 02:04:49 MSK. Monitor return triggered one switch to RX/DP at 02:05:18, panel disabled and Off, default sink RX HDMI, rc=0. Desktop returned. Saved DP-1 plus matching EDID with Buddy. Wait for physical DP removal before the second launch. Restore Automatic after return. 96 tests and attach replay passed. Updated integration_eGPU.md locally. No PR changes.

2026-12-30T02:02:59+03:00 Owner requested completion of routing checks and follow-up review. Own ledger, history, handoff and integration_eGPU.md. Verify Automatic and saved DP return on 63331de subject to hardware approval. Compare topic branches with upstream before preparing PRs.

2026-12-30T01:57:24+03:00 LAB-064 Horizon Zero Dawn Remastered (2561580) on the handheld display, Legion 83N6 and AG02 RX 9060 XT, Bazzite 45.20261228. Fork integration push verified at 5dcf725 including 2be3b96. Owner approved the session change and ran the game. Gamescope selected Z1 Extreme and eDP-1, DP Off. Horizon inherited VULKAN_ADAPTER=1002:15bf and opened both GPUs. Across 67 DRM fdinfo samples from 01:54:55 to 01:56:38 MSK the game's RX client accumulated 36.49 s gfx and 23.96 s compute. No gfx or compute activity reported on its Z1 client. Separate engine counters are not additive. This confirms RX rendering for this title and configuration only. No routing changes. Automatic restored, KWin on RX at 1080p144 SDR, eDP disabled and Off. Observer stopped. Local evidence egpu-lab069.VZG9ZUyp/renderer. Owner approved publishing this summary to the fork. Raw samples remain local. No further live tests approved. Ownership released.

2026-12-30T01:54:01+03:00 Owner approved Horizon renderer check on 5dcf725. Own ledger, history and handoff through verification. Record per-process GPU counters, then restore Automatic.

2026-12-30T01:51:27+03:00 LAB-064 B3 after LAB-069 on Legion 83N6, RX 9060 XT and Bazzite 45.20261228. B3 passed for screen selection and color recovery. Owner confirmed physical DP unplug and reconnect with Steam staying on Legion. DP status polling never captured disconnected. Buddy cleared PQ and both LUTs at 01:48:54 MSK while DP was off. Both attach jobs at 01:49:19 and :39 exited successfully. Gamescope PID 4050729 stayed on iGPU eDP-1 until desktop transition. DP restored at 01:50:03, KWin SDR with default active AMD properties at :05. Owner confirmed normal colors. RX 1080p144, panel disabled and Off. Automatic restored, observer stopped. Evidence in egpu-lab069.VZG9ZUyp/b3retry. No game renderer tested. No further live actions approved. Ownership released.

2026-12-30T01:48:40+03:00 Owner approved B3 retest after LAB-069. Own ledger, history and handoff through verification. Record physical DP connection and RX color state, then restore Automatic.

2026-12-30T01:30:41+03:00 LAB-064 B3 color recovery on da3a250. Safe Detach removed RX at 01:28:27 MSK before USB4 disconnect at :32. Dock returned :43, RX :47 and Plasma restarted. Owner confirmed normal colors. KWin on RX, DP-1 1080p144 SDR, eDP Off, HDMI sink. All 12 affected-session modetest samples including the temporary HDR test showed active CRTC 123 AMD_CRTC_REGAMMA_TF=10 (PQ inv_EOTF), active primary plane 83 AMD_PLANE_DEGAMMA_TF=1, SHAPER_TF=8, BLEND_TF=3, SHAPER_LUT 32768 bytes and LUT3D 39304 bytes. Both healthy samples showed default 0 and empty tables. Before and after: HDR metadata absent, colorspace Default and RGB Automatic. Normal standard gamma alone missed this difference. KWin saved priority for disabled eDP changed from 0 to 1. Local egpu-b3-color.gFwUqMfy snapshots include preDetach.drm, postAttach.drm and confirmed.drm. Correlation only. Next compare a direct Game Mode to KDE control with B3, capturing active AMD properties at each transition. No further live actions approved. Ownership released.

2026-12-30T01:28:18+03:00 Owner approved KDE Safe Detach and reconnect to check external color recovery. Own ledger, history and handoff through verification.

2026-12-30T01:26:44+03:00 LAB-064 B3 color comparison. Owner saw normal colors on the Legion and washed-out colors on DP with the same Firefox chart in one KWin session. No desktop-wide filter found. RX DRM properties during comparison differed from the previous snapshot only in framebuffer IDs. DP remains primary 1080p144 SDR, eDP disabled and Off. Restored the saved configuration byte-for-byte after KWin changed the disabled eDP priority. Live KScreen still showed priority 1 for the disabled panel versus 0 before. Color recovery open. Next inspect monitor picture settings without resetting. No further live tests approved. Ownership released.

2026-12-30T01:25:02+03:00 Owner confirmed desktop-wide fading and approved 45 s eDP comparison with Firefox. Own ledger, history and handoff through verification.

2026-12-30T01:23:28+03:00 LAB-064 B3 color issue remains open. Gamescope reported HDR output enabled at 00:59:07 MSK on RX before switching to Z1. The monitor OSD photo confirmed HDR off at 144 Hz on return to KDE. Owner confirmed no improvement after three separately approved DP-1 tests: 144 to 120 to 144 Hz, RGB Automatic to Full to Automatic, and HDR + WCG on then off. DRM confirmed Full and BT2020_RGB with metadata in their respective tests. The owner also tried the monitor power button without improvement. Two automatic attach calls at 01:22:14 and 01:22:15 exited successfully. KWin PID unchanged, config identical to baseline, 1080p144 SDR Automatic, panel disabled. Only a framebuffer ID differed in the before-HDR vs post-button DRM dumps. No workaround or cause established. Next distinguish system-wide from app-specific fading before further live actions. Ownership released.

2026-12-30T01:18:20+03:00 Owner confirmed pale colors. Monitor OSD shows HDR off at 144 Hz. Approved 15 s 120 Hz test and 144 Hz restoration. Own ledger, handoff and history until restoration check.

2026-12-30T01:14:57+03:00 LAB-064 B3 follow-up: screen selection passed, desktop color recovery is open. Owner reported washed-out external image after KDE return. At 01:13 MSK the GM238-FFS ran at 1920x1080 144 Hz on RX DP-1. KWin HDR, WCG, Night Light off, sRGB, no ICC. DRM default colorspace, no HDR metadata, link Good, RGB Automatic, max requested 10 bpc. Active CRTC LUT linear within 1/65535 across all 4096 entries, equal channels. Effective RGB range and monitor state unverified. Snapshot egpu-b3-color.gFwUqMfy in local state. No changes to display settings. Investigate before B4. No live test approved.

2026-12-30T01:12:58+03:00 LAB-064 B3 passed for screen selection. Owner confirmed unplugging DP for about 10 seconds and reconnecting it. Steam stayed on the Legion panel. Both automatic attach jobs left Gamescope running. DRM polling did not capture a disconnected state. Brief flicker was not assessed. Automatic restored. Next proposed check: identify the game renderer separately from Gamescope on the internal display. No new hardware approval.

2026-12-30T01:01:32+03:00 LAB-064 B3 on da3a250, Bazzite 45 AMD, Decky 0.7.324 with the shortcut patch. Started Automatic RX DP-1 at 00:59:03 MSK. Explicit eDP-1 on Z1 at 00:59:21. Two automatic attach jobs at 00:59:42 and 00:59:53 exited successfully. Same Gamescope PID 3390881, panel On, DP Off until desktop transition. Flight recorder agrees on iGPU and eDP. One-second samples of DP status remained connected. Await owner confirmation of cable handling and visual behavior before grading physical reconnect. DP restored at 01:00:18, KDE RX and HDMI sink verified. Automatic restored, hook 1002:7590 DP-1,eDP-1. No further live actions approved. Ownership released.

2026-12-30T00:59:00+03:00 Owner approved B3, KDE exit and Automatic restoration. Own ledger, history and handoff through verification. Baseline Automatic. Owner operates Decky and DP.

2026-12-30T00:39:05+03:00 LAB-064 Decky Buddy 0.7.324 screen switch, 51bb578. Started Automatic RX/DP at 00:36:57 MSK. Two successful switch jobs. Z1/eDP at 00:37:17, DP Off 00:37:18. RX/DP again at 00:38:05, panel held Off. Owner confirmed returning to the external monitor required Setup. The main view gates shortcuts on on_egpu or egpu_handheld. Review the AMD panel path separately. No game render test. Back in KDE verified RX, DP On, panel disabled and HDMI sink. Saved explicit DP-1 as lab064-ui-20261230-003803.saved and restored Automatic, hook 1002:7590 DP-1,eDP-1. No push. B3 still pending.

2026-12-30T00:33:37+03:00 LAB-064 / LAB-067 manual Attach retest passed on Bazzite 45.20261228, Legion Go S + RX 9060 XT, Decky Buddy 0.7.324. Installed and verified 51bb578 egpu-generic and Selfheal, backup egpu-lab067.acH1SlD2. Explicit eDP-1 on Z1, DP connected but Off. Owner confirmed four manual presses at 00:32:23–41 MSK without flicker. All four skipped restart with move marker present. Gamescope PID 3008558 unchanged until exit. DP restored at 00:32:51, KDE and Automatic at 00:32:53. Verified RX renderer, DP On, panel disabled, HDMI sink. About 10 s after last press before exit. No game, forced recovery or physical reconnect tested. EBUSY cause unresolved. Next B3 requires separate approval. No push. Ownership released.

2026-12-30T00:31:15+03:00 Owner approved LAB-067 install. Own history, handoff and ledger. Backup egpu-lab067.acH1SlD2. No automated Attach.

2026-12-30T00:27:26+03:00 Next validate 51bb578 manual attach on explicit eDP before B3. No new hardware approvals.

2026-12-30T00:21:48+03:00 LAB-064 B1 measured Z1/eDP at 00:19:16 and DP Off at 00:19:17. B2 one automatic attach 00:19:28 returned 0. Same PID 2823756, eDP On and DP Off after 12 s, no deferred attach. Existing move marker short-circuited the handler. Separate read-only route check matched the panel. Manual attach jobs at 00:20:19 and 00:20:47 restarted Game Mode and requested DP wake. Confirm intent and visuals. DP restored at 00:21:17. KWin RX, DP On, panel Off, monitor audio selected. Automatic restored and hook checked. Test service finished. No further live actions approved. Ownership released.

2026-12-30T00:18:17+03:00 Owner approved temporary eDP-1, KDE exit and one attach. Own ledger, history and handoff through verification. Baseline both preferences absent. Check egpu-lab064-b12.service journal before retry. Restore automatic on KDE return.

2026-12-30T00:16:10+03:00 LAB-064 owner confirmed manual Safe Detach and USB4 reconnection. A1/A2 preceded the Decky update (0.7.322). PluginLoader installed 0.7.324 at 00:09:28 MSK and loaded it at 00:09:29. E1/E2 logged on 0.7.324, including Safe to unplug notice at 00:10:02 and RX/DP return. Visual confirmation of E1/E2 pending. Core and Selfheal version 0.7.324, all four 0e935d9 hashes still match. No new tests or system changes. Ownership released.

2026-12-30T00:16:10+03:00 Own ledger, history and handoff through Decky version attribution only.

2026-12-30T00:13:43+03:00 LAB-064 A1/A2 passed on 0e935d9. Owner confirmed full panel darkness and no visible artifacts. Separate later sequence: detach at 00:09:37, Gamescope Z1/eDP, USB4 disconnect and return, RX/DP at 00:10:29 on card0, panel off. Back in KDE with RX renderer and monitor sink. Confirm user actions before crediting E1/E2. A3 not established. No new live actions. Ownership released.

2026-12-30T00:13:43+03:00 Own ledger, history and handoff through recording visual results only.

2026-12-30T00:09:28+03:00 LAB-064 A1/A2 measured on 0e935d9, Bazzite 45.20261228. Waydroid stopped. At 00:08:44 Gamescope chose RX 9060 XT and DP-1. Buddy held eDP-1 off. At 00:08:59 one automatic egpu-generic attach returned 0 and explicitly skipped restart without a move marker. Same Gamescope PID 2688133 after 12 s. DP enabled On, eDP disabled Off before and after. No pending flags. Monitor audio sink still selected. No matching kernel reset or link loss. Transient test unit exited successfully. Visual confirmation pending. No new action approved. Ownership released.

2026-12-30T00:07:51+03:00 Owner approved stopping Waydroid, closing KDE and A1–A2 once only. Own ledger, history and handoff through verification. Inspect journal for egpu-lab064-a12.service before any retry. No sleep or unplug.

2026-12-29T22:22:38+03:00 LAB-064 installed 0e935d9 on Bazzite Deck 45.20261228, 7.3.9-ogc1.1. Verified 312711f baseline and all four new hashes, syntax, permissions and Selfheal files. Backup ~/.local/state/egpu-lab064.89uPkeOf. Automatic preference. Same KWin PID, Waydroid running. Installation only. A1 and A2 require new approval. Ownership released.

2026-12-29T22:22:01+03:00 Installation and file checks only. Owner explicitly excluded logout. Keep Waydroid running. Baseline 312711f and Selfheal verified, backup ~/.local/state/egpu-lab064.89uPkeOf. No attach test.

2026-12-29T22:21:04+03:00 Requested preflight. Own ledger, history, handoff and private backup staging through validation. Verify four files and preferences before installation or session approval.

2026-12-29T22:02:55+03:00 Use integration 0e935d9 for both routing and saved-output checks. Supersedes the previous candidate below. Verify installed baseline, both scripts and Selfheal, then obtain approval for live actions.

2026-12-29T21:55:23+03:00 Use a verified integration merge of 188f9c8, not the standalone script. Obtain approval before installing or changing sessions. Check Gamescope PID, deferred status, DP blanking, audio choice and real monitor return. No live action authorized.

## LAB-063 — Align automatic attach with saved Game Mode output | done | unclaimed | Bazzite AMD

2026-12-29T21:55:23+03:00 LAB-063 local implementation complete on local/legion-attach-route 188f9c8. See LABAMAN-SCOPE.md for replay and limitations. Temporary merge tests 84 integration and 26 upstream. Integration HEAD and installation unchanged. No publication or hardware action. Local notes and replay remain uncommitted. Ownership released.

2026-12-29T21:52:24+03:00 Owner approved local implementation. Own local/legion-attach-route egpu-generic and test_bazzite_attach.py, integration replay_attach.py, scope notes, ledger, history and handoff. Checkpoint after fixture replay. No live actions or publication.

2026-12-29T21:50:38+03:00 Proposed local fix before LAB-060. Pair explicit eDP, missing and returning saved DP, dual ports and pending-game tests. Preserve anti-loop, manual and forced paths. Await implementation decision.

## LAB-062 — Check explicit panel and multi-output automatic attach | done | unclaimed | Bazzite AMD

2026-12-29T21:50:38+03:00 LAB-062 replayed 20 cases per handler (312711f, 20cba77, fe1291d) with fixed integration hook. Keep LAB-011. Explicit eDP and non-first saved DP expose redundant requests and a false move marker. See LABAMAN-SCOPE.md and replay_attach.py. No runtime edits, live actions, commit or push. Prior local notes preserved. Ownership released.

2026-12-29T21:48:45+03:00 Owner requested simulation. Own agent-context/replay_attach.py, LABAMAN-SCOPE.md, ledger, HISTORY and handoff through isolated replay. No production edits or hardware actions.

2026-12-29T21:42:47+03:00 Replay full marker and route logic with explicit panel vs temporary fallback and non-first saved DP. Check audio and wake side effects before proposing changes. Simulation only.

## LAB-061 — Sync fork branches and check overlapping responsibilities | done | unclaimed | Bazzite

2026-12-29T21:42:47+03:00 LAB-061 synced 12 published tips, verified 312711f and ed7d659. No deployment or upstream changes. Kept LAB-011 after isolated replay and a historical skip. See LABAMAN-SCOPE.md. Local coordination edits remain uncommitted. Review LAB-062 before any LAB-060 live run. Ownership released.

2026-12-29T21:40:44+03:00 Owner requested fork synchronization and duplicate behavior review. Own ledger, HISTORY, handoff and LABAMAN-SCOPE.md. Check existing tracked tips only, compare installed scripts and replay automatic attach with and without the guard. No deployment, new remote branches or upstream writes.

## LAB-060 — Validate generalized automatic attach | deferred | unclaimed | Bazzite AMD

2026-12-29T22:02:55+03:00 Consolidated into LAB-064. Do not schedule a separate installation or claim a hardware result.

2026-12-29T21:35:30+03:00 Prepare an isolated comparison with 312711f. Obtain separate installation and hardware approval before testing automatic skip and real reconnect. No approval pending for a running command.

## LAB-059 — Audit hardware checks and prototype automatic attach | done | unclaimed | local Bazzite AMD

2026-12-29T21:35:30+03:00 Audit and local prototype 20cba77 complete. 23 standalone and 81 combined tests passed. No live validation or publication. See LABAMAN-SCOPE.md. Ownership released.

2026-12-29T21:34:00+03:00 Owner approved phased generalization. Own ledger, handoff, HISTORY, LABAMAN-PR-DRAFTS, LABAMAN-SCOPE.md and isolated local/amd-attach-scope egpu-generic and tests/test_bazzite_attach.py. Checkpoint after fixture replay. Keep open PRs and deployment unchanged pending upstream scope feedback. No live action or publication.

## LAB-058 — Review panel changes for upstream | done | unclaimed | Bazzite

2026-12-29T21:35:30+03:00 Combined panel review complete. Keep ed7d659 after #17. Simulated DP rearm limitation recorded. No split submission. Ownership released.

2026-12-29T20:01:45+03:00 Owner requested review and preparation only. Own ledger, HISTORY, handoff and PR drafts through isolated tests. Own local fix/bazzite-legion-edp and fix/bazzite-legion-dp snapshots through tree verification. No publication or hardware action.

## LAB-057 — Submit Gamescope routing PR | done | unclaimed | Bazzite

2026-12-29T19:12:39+03:00 Owner approved Gamescope topic push and PR. Own ledger, HISTORY, handoff and PR drafts through remote verification. No hardware changes. Codex gm57. 2026-12-29T19:13:19+03:00 LAB-057 published Gamescope routing at 02e7ed3 and verified https://github.com/denver8989/EGPU-Buddy/pull/17 open for review against master with five commits and four files. Repeated 28 Python tests, syntax checks and modetest shell tests on a simulated merge with fe1291d. No panel changes published. Ownership released.

## LAB-056 — External DP blanking | done | unclaimed | Bazzite 83N6

2026-12-29T20:00:27+03:00 Codex confirm56 owns ledger, HISTORY, handoff and PR drafts through visual sign-off. 2026-12-29T20:00:27+03:00 LAB-056 passed. Owner confirmed the external monitor stayed dark in Game Mode and returned correctly in KDE. Installed integration 312711f, panel topic ed7d659. Automatic routing restored. No additional sleep or detach test on this revision. Ownership released.

Codex life56-live. 2026-12-29T19:40:36+03:00 LAB-056 installed 312711f with Selfheal, all four hashes verified. Gamescope Z1 eDP-1 120 Hz at 19:34:20. Independent helper logged DP off 19:34:21 and restore 0 at 19:38:10, before Gamescope service stopped at 19:38:11 and KWin started at 19:38:12. KDE rendered on RX, DP On and eDP Off. Automatic preference restored and verified 1002:7590 DP-1,eDP-1. Visual confirmation pending. No new logout approved. Ownership released.

2026-12-29T19:33:51+03:00 Owner approved installation of 312711f, Selfheal, one KDE exit with eDP and return to automatic. Own four files, ledger, HISTORY and handoff through verification. 2026-12-29T19:34:19+03:00 LAB-056 installed 312711f, all four files verified. Backups ~/.local/state/egpu-lab056-life.Fqy4x9. One authorized Game Mode transition now with temporary eDP-1. Verify egpu-legion-dp-* service off and restore logs and KDE. Restore automatic mode after KDE by backing up temporary game-screen if still eDP-1. Both preference files originally absent.

2026-12-29T19:20:58+03:00 Owner approved lifetime correction. Own session hook, crtc helper and tests on panel topic and integration, ledger, handoff and history through offline checks. Codex life56 released ownership pending approval for hardware validation. 2026-12-29T19:23:02+03:00 LAB-056 ed7d659 integrated in 312711f. A transient user service follows the original Gamescope invocation and PID outside its KillMode=mixed group. Real systemd test with fake DRM and a SIGKILLed dummy session logged off then restore 0. Topic 31 and integration 78 Python tests, shell syntax and modetest checks passed. Hardware still on 658b707. No push.

Codex panel-live56. 2026-12-29T19:19:05+03:00 LAB-056 installed 658b707 on Bazzite 45.20261228. All four hashes verified after KDE return. At 19:16:33 Gamescope used Z1 eDP-1 120 Hz. Helper PID 2281010 logged DP off at 19:16:34, confirmed by owner photo. At 19:17:37 systemd killed that PID with SIGKILL during Gamescope teardown. No helper restore log. KWin started at 19:17:39. RX rendering, DP On and eDP Off confirmed. Automatic preference restored and hook returned 1002:7590 DP-1,eDP-1. Review independent cleanup before claiming guaranteed restore. No additional logout approved. Ownership released.

2026-12-29T19:15:54+03:00 Owner approved four files, temporary eDP choice, one KDE exit and restoration of automatic selection. Own ledger, HISTORY, handoff and installed copies through verification. 2026-12-29T19:16:32+03:00 LAB-056 installed four verified files from 658b707. Backup ~/.local/state/egpu-lab056-install.dGV8ao. Buddy temporarily set eDP-1. Approved one transition now. Check journal for Buddy DP: off and restore, Gamescope and KWin. After KDE return restore automatic selection by backing up the test game-screen only if still eDP-1. Both preference files originally absent.

2026-12-29T19:02:17+03:00 Owner requested permanent fork implementation. Own panel topic and integration session hook, crtc helper, tests, ledger, history and handoff through offline checks. Codex dp56-impl. 2026-12-29T19:05:24+03:00 LAB-056 implementation a2e56ae on fix/bazzite-legion-panel integrated in 658b707. Explicit eDP preference only, single connected DP on removable RX. Checks Gamescope PID and invocation, panel route and DPMS property. Holds RX DRM master while blanked. Restores on session exit or lost panel if the same connector is still connected. No permanent version installed or pushed. 30 topic and 77 integration Python tests, shell syntax and modetest suite passed. Replayed real journal and modetest with mocked writes. Only the earlier temporary prototype ran on hardware. Ownership released. Await approval for installation and a fresh session test.

2026-12-29T18:48:48+03:00 Codex dp56-visual owns ledger, HISTORY and handoff through visual confirmation. Ownership released. 2026-12-29T18:48:48+03:00 LAB-056 trial3 visually confirmed. External monitor dark with Steam visible on the handheld during the 71.45 s hold. Transition flicker unverified. Session-only experiment, no permanent fix. LAB-055 automatic selection still pending. Test eDP-1 pick remains because sudo reported no new privileges. No new session approved.

2026-12-29T18:45:19+03:00 Owner approved session length Game Mode trial. Own temporary trial3.py, ledger, HISTORY and handoff through verification. Codex dp56c. 2026-12-29T18:47:55+03:00 LAB-056 trial3 on 83N6. Gamescope selected Z1 and eDP-1 at 18:45:33. DP turned off at 18:45:39 and stayed off for 71.45 seconds until Gamescope exited. DP restored at 18:46:51 before KWin started at 18:46:52. Both outputs briefly on at 18:46:53. Later KDE DP On and eDP Off. Verify visual behavior during both transitions. No permanent fix installed. Saved eDP-1 remains pending cleanup. Ownership released.

2026-12-29T18:44:07+03:00 Codex dp56-photo owns ledger, HISTORY and handoff through visual verification. Ownership released. 2026-12-29T18:44:07+03:00 LAB-056 owner confirmed monitor went dark and returned showing prior desktop content alongside Game Mode on eDP. Trial explicitly restored DP at 18:37:37. KWin was stopped from 18:37:09 to 18:42:44. Timed DPMS test verified. Session-long blanking and handoff remain untested. Saved eDP-1 still set. No further logout approved.

2026-12-29T18:37:06+03:00 Owner approved one repeat with trial2.py. Own ledger, HISTORY and handoff through verification. Codex dp56b. 2026-12-29T18:43:31+03:00 LAB-056 trial2 verified Z1 and eDP-1 at 1920x1200 120 Hz. DPMS on RX DP-1 changed to Off at 18:37:22 and On at 18:37:37, both calls returned zero. Panel stayed On at both observations. Later KDE DP On, eDP Off. Visual result pending. No persistent DPMS change. Temporary eDP-1 preference still needs restoration after tests. Ownership released.

2026-12-29T18:33:19+03:00 Owner approved one Game Mode transition and a 15 second external DPMS test. Own ledger, HISTORY and handoff through verification. Inspect journalctl --user -u legion-dp56. No permanent display changes. Codex dp-56. 2026-12-29T18:36:17+03:00 LAB-056 first trial stopped before opening DRM. Reading Gamescope environ failed with EACCES. Owner photo confirms desktop frame still visible. User journal verified Z1/card2/eDP-1 for PID 1764784. Prepared ~/.local/state/egpu-dp56.xqdc6Z/trial2.py with journal guard, tested offline. Back in KDE with eDP-1 preference still saved. Another logout requires approval. Ownership released.

## LAB-055 — Saved screen test | done | unclaimed | 83N6

2026-12-29T19:00:38+03:00 Codex confirm55 owns ledger, HISTORY, handoff and PR drafts through visual sign-off. 2026-12-29T19:00:38+03:00 LAB-055 passed. Owner confirmed fast, smooth panel startup and DP return with the saved monitor absent at launch. Hardware evidence applies to integration b1aa317. Automatic selection restored. LAB-056 external blanking remains experimental. Ownership released.

2026-12-29T18:53:09+03:00 Owner approved saved DP test, KDE exit and restoration of automatic selection. Own ledger, HISTORY and handoff through verification. Baseline both game-screen files absent. Wait for physical DP removal before switching.

2026-12-29T18:55:09+03:00 Owner confirmed DP removal. DP-1 and EDID saved via Buddy. RX still attached, DP disconnected, panel enabled. Hook returned 1002:15bf eDP-1. Approved Game Mode transition now. Verify session before requesting DP return. Restore automatic selection after the cycle. Codex dp55. 2026-12-29T18:58:42+03:00 LAB-055 saved DP test verified in logs. With DP-1 saved and unplugged, Gamescope selected Z1 and eDP-1 at 1920x1200 120 Hz at 18:55:12. Buddy detected DP-1 at 18:56:56. A new Gamescope process selected RX 9060 XT and DP-1 at 1080p144 at 18:56:58. Repeated selections at 18:57:09 had the same PID. KDE started at 18:57:20. Both temporary preference files verified and moved to lab055-game-screen and lab055-game-screen.edid under /var/lib/nvegpu. Automatic mode restored. Visual confirmation pending. No new logout approved. Ownership released.

2026-12-29T18:51:22+03:00 Codex auto55 owns ledger, HISTORY and handoff through cleanup verification. Ownership released. 2026-12-29T18:51:22+03:00 LAB-055 restored automatic routing. Codex inherited NoNewPrivs=1 from a ChatGPT child process. The system manager authorized a one-shot move of the temporary game-screen file to /var/lib/nvegpu/lab056-saved-edp via systemd-run --system --wait --collect. No policy changes. Both preference files absent. Hook dry run selected 1002:7590 DP-1,eDP-1. No new login or installation. Missing saved DP test still pending.

2026-12-29T18:30:34+03:00 Codex screen-photo owns ledger, HISTORY and handoff through photo and journal review. Ownership released. 2026-12-29T18:30:34+03:00 LAB-055 partial. KWin and Plasma stopped at 18:24:07. Gamescope selected Z1 and eDP-1 at 1920x1200 120 Hz at 18:24:08. Owner photo confirms Steam on panel but prior desktop contents visible on external DP, both outputs enabled and On. KWin only restarted at 18:25:19. Suspect retained frame, exact mechanism unknown. KDE now DP on, eDP off. Temporary eDP-1 pick still present. Restore automatic selection after tests. No further logout approved.

2026-12-29T18:23:37+03:00 Owner requested start. Own ledger, HISTORY, handoff and two user session hook copies through installation and route check. Baseline no saved pick. Codex screen-55 released ownership. 2026-12-29T18:24:07+03:00 LAB-055 approved Game Mode transition with DP connected. Both user hooks match b1aa317, backup ~/.local/state/egpu-screen-55.dsyeX0. Buddy saved eDP-1 and preflight selected 1002:15bf eDP-1. Verify actual Gamescope route after this timestamp and ask about Steam visibility. Original game-screen and game-screen.edid absent. Restore automatic selection after tests. No approval for another logout.

## LAB-054 — Combine Gamescope routing and panel fallback | done | unclaimed | Bazzite

2026-12-29T18:16:17+03:00 Owner requested local combination of LAB-003 and LAB-051. Own session hook and Gamescope tests on topic and integration, ledger, HISTORY, PR drafts and handoff through isolated validation. Codex gm-54. 2026-12-29T18:18:03+03:00 LAB-054 combined LAB-003 and LAB-051 in 02e7ed3, integrated in b1aa317. Three new tests failed before the change. All 13 routing suite tests, 28 Python tests on the simulated merge with fe1291d, shell syntax and modetest checks, and 72 integration tests passed. Saved choices tested offline only. No installation or push. Ownership released.

## LAB-053 — Submit KDE monitor return PR | done | unclaimed | Bazzite 83N6 AMD

2026-12-29T18:09:34+03:00 Owner approved topic push and PR. Own ledger, HISTORY, PR drafts and handoff through verification of the published PR for 67ca8ed. Codex kde-submit-53. 2026-12-29T18:10:49+03:00 LAB-053 published only fix/bazzite-kde-monitor-return at 67ca8ed. Verified https://github.com/denver8989/EGPU-Buddy/pull/16 open for review against master with two files. No system changes. Ownership released.

## LAB-052 — Prepare KDE monitor return PR | done | unclaimed | Bazzite 83N6 AMD

2026-12-29T18:03:15+03:00 Owner requested local PR preparation. Own ledger, PR drafts, HISTORY and handoff through draft review. Codex kde-pr-52. 2026-12-29T18:03:34+03:00 LAB-052 prepared the LAB-048 PR draft using LAB-047 hardware results. Both remote master refs matched fe1291d. Clean topic 67ca8ed passed diff check, bash syntax, 18 Python tests and the modetest shell suite. No code change, live action, push or PR. Ownership released.

## LAB-050 — KDE Safe Detach after PR #15 | done | unclaimed | Bazzite AMD 83N6

2026-12-29T15:42:07+03:00 Owner authorized one KDE cycle. Own local ledger, handoff, HISTORY and LABAMAN. Codex kde-1541. 2026-12-29T15:42:07+03:00 LAB-050 passed one KDE Safe Detach and USB4 reconnect on 089ddf4 with the upstream 0.7.324 KWin helper. RX card1 to Z1 to RX card0, internal pin cleared, DP 1080p144 restored. Ownership released.

## LAB-051 — Game Mode without an external monitor | done | unclaimed | 83N6 RX 9060 XT

2026-12-29T15:56:09+03:00 Owner confirmed manual return to KDE. Prioritize T5/T6 correction before T7. Own packaging/bazzite/egpu-amd-session-env, tests/test_bazzite_gamescope.py, local handoff, ledger, HISTORY and LABAMAN. Codex panel-51. 2026-12-29T15:59:50+03:00 LAB-051 installed 6ee4ddc. T5/T6 telemetry confirmed Z1 eDP then RX DP and eDP Off. Await visual feedback before T7. Ownership released.

## LAB-049 — Stage and verify the integrated 0.7.324 build | done | unclaimed | local Bazzite 83N6

2026-12-29T15:08:19+03:00 Own local handoff, ledger, LABAMAN and HISTORY. Prepared four runtime scripts and version plus their Selfheal copies from 089ddf4. Codex deploy-49. 2026-12-29T15:09:53+03:00 LAB-049 installed local integration 089ddf4 (0.7.324) with owner approval. Verified ten SHA-256 matches and the backup, running and saved kernel arguments, active recorder and RX renderer. Ownership released. Require separate consent for live session tests.

## LAB-048 — Monitor return on an active RX desktop | done | unclaimed | Bazzite 83N6 AMD

2026-12-29T15:03:51+03:00 Own local upstream sync, integration handoff, ledger, HISTORY, LABAMAN, PR drafts and integration_eGPU.md. Own egpu-generic and tests/test_bazzite_kde_attach.py on fix/bazzite-kde-monitor-return from fe1291d. Codex kde-48. 2026-12-29T15:06:07+03:00 LAB-048 integrated upstream fe1291d and separate KDE monitor return fix 67ca8ed in 8812673. Offline checks passed. The live predicate matched the active RX desktop. Hardware cycle pending under LAB-047. Ownership released.

## LAB-047 — Monitor loss and unintended KDE logout | done | unclaimed | Bazzite AMD 83N6

2026-12-29T17:02:22+03:00 Codex t7-1603 owns ledger, HISTORY, LABAMAN and handoff through T7 verification. 2026-12-29T17:02:22+03:00 LAB-047 completed all nine scenarios on 83N6. T7 passed with LAB-051 (6ee4ddc). Cold boot c9f2fb19 with AG02 attached and DP unplugged showed the Bazzite logo and Steam on the panel, followed by a successful KDE transition. Gamescope selected Z1 Extreme and eDP-1 at 16:02:13. KWin rendered on Z1 with eDP enabled and on. RX 7590 remained enumerated. T4 remains a separate observation. After DP returned, the external display worked at 1080p144 while KWin continued rendering on Z1. The cause remains unconfirmed. Ownership released.


2026-12-29T16:00:57+03:00 Own ledger, HISTORY, LABAMAN and handoff through pre-poweroff checkpoint. Codex cold-47. 2026-12-29T16:00:57+03:00 LAB-047 T5 and T6 passed on 6ee4ddc. Owner confirmed Steam appeared quickly on the panel and backlight went fully off after DP returned. T7 cold start authorized after the fix. Pre-poweroff checkpoint, boot 623f77b0. Ownership released.

2026-12-29T15:55:09+03:00 Own ledger, handoff, HISTORY and LABAMAN for the T5/T6 visual report. Codex visual-47. 2026-12-29T15:55:09+03:00 LAB-047 owner confirmed T5 failed (black backlit panel, no Steam UI) and T6 partially recovered (external image, black panel still lit). T7 pending separate poweroff consent. Ownership released.

2026-12-29T15:49:01+03:00 Owner approved both session cycles. Own local ledger, handoff, HISTORY and LABAMAN. Codex dp-1546. 2026-12-29T15:54:06+03:00 LAB-047 T3–T6 measured. KDE started on Z1 and kept it after DP return. Gamescope selected RX with a virtual screen until DP returned. See LABAMAN. Await owner observations and separate cold start approval. Ownership released. Cold poweroff requires separate approval.

2026-12-29T15:37:55+03:00 Monitor the owner-operated DP cycle. Own local ledger, handoff, HISTORY and LABAMAN. Codex dp-1537. 2026-12-29T15:40:07+03:00 LAB-047 T8/T9 passed on 089ddf4. DP absent for about 66 seconds, RX rendering on internal panel. Monitor restored at 1080p144. Buddy skipped logout at 15:37:20 MSK. KWin PID 12052 persisted through 15:39:51. Ownership released.

2026-12-29T15:21:05+03:00 Monitor the owner-operated power-button cycle after LAB-049. Own local ledger, handoff, HISTORY and LABAMAN. Codex monitor-1520. 2026-12-29T15:23:23+03:00 LAB-047 T1/T2 passed on the installed 089ddf4 build. At 15:20:27 MSK Buddy logged “KWin already rendering on card1, skipping logout for DP-1”. KWin PID 12052 and session 3 persisted past 150 seconds. No logout request. Ownership released.

2026-12-29T11:57:42+03:00 Own local ACTIVE_TASK, LABAMAN, HISTORY and AGENT_HANDOFF. Codex dp-291147. 2026-12-29T11:57:42+03:00 LAB-047 paused after a confirmed unintended Buddy logout on monitor return in KDE. Owner reported Konsole blocked logout and no manual exit. Save work before any further display test. Next reproduce the redundant KDE attach offline. No runtime edits or installation. Ownership released.

## LAB-045 — Submit KWin PR | done | unclaimed | integration only

2026-12-29T11:22:53+03:00 Owner authorized the prepared KWin PR. Own ledger, HISTORY, LABAMAN, LABAMAN-PR-DRAFTS and handoff. 2026-12-29T11:22:53+03:00 LAB-045 submitted [PR #15](https://github.com/denver8989/EGPU-Buddy/pull/15) from Labaman:fix/bazzite-kwin-env at ad84b77 against master at e40f89e. Verified open for review, two files and exact draft body. No branch push or installation. Ownership released.

## LAB-042 — Sync master after PR #14 | done | unclaimed | local refs

2026-12-29T11:20:40+03:00 Owner synced the fork. Codex sync-291042 verified all three tips at e40f89e. Local master advanced by fast-forward. Ownership released.

## LAB-043 — Integrate upstream 0.7.323 | done | unclaimed | integration only

2026-12-29T11:20:40+03:00 Own integration merge of upstream credits, README, VERSION and release notes, ledger, handoff, HISTORY, LABAMAN, LABAMAN-PR-DRAFTS and integration_eGPU.md. Codex sync-291042. 2026-12-29T11:21:29+03:00 LAB-042 and LAB-043 completed. Local, fork and upstream master matched e40f89e (0.7.323). PR #14 merged at 0382427. Integration c907d23 added version and documentation only. Offline tests passed. No installation, push or new PR. Ownership released.

## LAB-041 — Adopt the eight fixes and local boot policy | done | unclaimed | Bazzite Legion integration

2026-12-29T11:11:43+03:00 Owner chose local/legion-base including the recorder. Own system/usr/local/sbin/egpu-generic and egpu-kernel-cmdline, tests/test_bazzite_iommu.py and tests/test_legion_profiles.py, integration_eGPU.md, docs/LEGION-PROFILES.md, AGENT_HANDOFF and agent-context ACTIVE_TASK, LABAMAN and HISTORY. 2026-12-29T11:12:51+03:00 LAB-041 adopted local/legion-base 7a01921 in integration commit c6c2035. Keep all eight fixes including Flight Recorder. Retired the profile switches. Offline validation only. No installation or publication. Ownership released.

## LAB-040 — Check mixed Legion detector versions | done | unclaimed | integration only

2026-12-29T10:41:03+03:00 Resume fork review. Own ACTIVE_TASK, HISTORY, LABAMAN and AGENT_HANDOFF Markdown files only. 2026-12-29T10:41:59+03:00 LAB-040 checked mixed detector versions offline. Keep 7a01921 as the daily candidate. Leave 72028e3 isolated. No installation or publication. Ownership released.

## LAB-038 — Submit the modetest PR | done | unclaimed | integration only

2026-12-29T10:37:01+03:00 Owner authorized the prepared PR only. Own ledger, history, LABAMAN, PR draft status and handoff. Codex modetest-submit-29. 2026-12-29T10:37:59+03:00 LAB-038 submitted [PR #14](https://github.com/denver8989/EGPU-Buddy/pull/14) from Labaman:fix/bazzite-modetest at 55f62d8 against master at 4ae6d0d. Verified open, ready for review, four files and approved text. No attachment, branch push or merge. Ownership released.

2026-12-29T10:34:10+03:00 Owner requested preparation only. Own the ledger, history, LABAMAN, LABAMAN-PR-DRAFTS and handoff. Codex modetest-291034. 2026-12-29T10:35:35+03:00 LAB-038 prepared the first PR locally. See LABAMAN-PR-DRAFTS.md. Verified 55f62d8 against 4ae6d0d, 42 simulated checks, Zenity on Xvfb and package ownership. No installation, push or GitHub submission. Ownership released.

## LAB-039 — Audit Legion Go S device detection | done | unclaimed | integration only

2026-12-29T10:30:13+03:00 Owner agreed to review model-specific gates. Own the ledger, history, LABAMAN and handoff here. Prototype system/usr/local/sbin/egpu-detect with selftests and two existing egpu-generic consumers, tests/test_bazzite_attach.py and tests/test_legion_panel.py in local/legion-detect from c632257. Codex legion-291030 checked consumers, DMI boundaries and dock independence. 2026-12-29T10:32:03+03:00 LAB-039 completed the device audit. Prototype local/legion-detect 72028e3 on c632257. Detector selftests, 57 Python tests, shell syntax and installer tests passed. Real detection only. No installation, merge or publication. Ownership released. Leave LAB-038 for upstream work. No deployment or publication.

## LAB-037 — Assemble the reduced Legion build | done | unclaimed | integration only

2026-12-29T10:23:30+03:00 Owner requested the next step. Own the ledger, history, LABAMAN, handoff and integration_eGPU.md here. Local build local/legion-minimal uses a separate worktree. Codex legion-291023 reviewed the shared gate and isolated the local policy. 2026-12-29T10:26:25+03:00 LAB-037 completed local/legion-minimal c632257 on 4ae6d0d. Reduced build passed 57 Python tests and the installer suite. Two separate desktop recorder cases require the optional fix retained in 7a01921. See LABAMAN.md. No deployment or publication. Ownership released.

## LAB-036 — Reduce the local Legion policy | done | unclaimed | integration only

2026-12-29T10:18:44+03:00 Owner requested the next fork step. Own the ledger, history, LABAMAN, handoff and integration_eGPU.md here. Local candidate local/legion-base from 6170121 owns system/usr/local/sbin/egpu-kernel-cmdline and tests/test_bazzite_iommu.py. Codex legion-291018. 2026-12-29T10:21:54+03:00 LAB-036 completed the local candidate at local/legion-base 7a01921 from 6170121. 61 Python tests and the modetest shell suite passed. Read-only checks on the Legion passed. No install, merge, reboot, push or PR. Ownership released. See LABAMAN.md for test limits.

## LAB-035 — Record the primary Legion configuration | done | unclaimed | integration only

2026-12-29T01:04:33+03:00 Owner requested the baseline record. Own agent-context/ACTIVE_TASK.md, agent-context/HISTORY.md, agent-context/LABAMAN.md, AGENT_HANDOFF.md, integration_eGPU.md and docs/LEGION-PROFILES.md. Codex lab035-290104 compared A, C and D with the current boot and checked the profile links and whitespace. 2026-12-29T01:06:29+03:00 LAB-035 recorded the December 29 primary Legion configuration and cold start. See integration_eGPU.md and LABAMAN.md. Local documentation only. No installation, repeat hardware cycle or publication. Hardware coverage limits are in LABAMAN.md. Ownership released.

## LAB-034 — Review individual removals | done | unclaimed | integration only

2026-12-28T20:28:27+03:00 Owner requested minimum review. Own ledger, history, LABAMAN, handoff and integration_eGPU.md. 2026-12-28T20:30:36+03:00 LAB-034 reviewed six omissions. Retain all six for the stated scope. See integration_eGPU.md for results, local installation and upstream boundaries. Private D archive restored and verified, 56 tests passed. No hardware installation or publication. Ownership released.

## LAB-033 — Minimum Legion patch set | done | unclaimed | integration only

2026-12-28T20:25:56+03:00 Owner prioritizes minimal upstream changes. Own integration_eGPU.md, ledger, history, LABAMAN and handoff. 2026-12-28T20:27:20+03:00 LAB-033 scoped the smallest candidate evaluated so far against 4ae6d0d. See integration_eGPU.md. Core passed 51 tests, core plus local profiles 56. Only full integration was hardware tested. No deployment, publication or further experiments authorized. Ownership released.

## LAB-001 — Recompute GPU routing on return to KDE | done | unclaimed | Bazzite AMD/Intel

92bf19a. Four of ten tests failed on the base, then 10/10 passed. See LAB-007 for hardware results. The draft documents the ambiguity when a manual override matches the last generated value.

## LAB-002 — Missing modetest hint | done | unclaimed | Bazzite installer

567304e. Recommend drm-utils when the tool is missing. Keep libdrm on Arch. Tested with and without a stub. First candidate in LAB-020.

## LAB-003 — Select the external Gamescope output | done | unclaimed | Bazzite AMD/Intel

2eed183. Seven tests and LAB-008. Preserve user files on installation and removal. Full hardware uninstall remains untested.

## LAB-004 — Disable the internal panel | done | unclaimed | 83N6 and RX 9060 XT

e522de1 builds on LAB-003. Hold the CRTC descriptor after DROP_MASTER. The owner confirmed no residual glow. f94ff1a isolated descriptor cleanup. The latest revision was tested with fixtures only.

## LAB-005 — Restore the panel and brightness | done | unclaimed | 83N6 and RX 9060 XT

bfaaff2 builds on LAB-004. State simulations and LAB-008/009. Verify touch input separately at the next authorized test.

## LAB-006 — Fork update source | deferred | unclaimed | Local installation only

At LAB-010 the owner retained the upstream source with automatic updates disabled. Selfheal verified. A manual update can overwrite local changes. Revisit only if the owner decides to release the fork.

## LAB-007 — KDE Safe Detach | done | unclaimed | Bazzite AMD, 83N6
2026-12-28T14:06:47+03:00. Owner requested a KDE retest after LAB-016. Own handoff, ledger, history and evidence. Owner confirmed saved work and approved Waydroid stop, Safe Detach and reconnect. RX DP-7 active. 2026-12-28T14:08:38+03:00 Codex lab-140647. LAB-007 passed on 51c711b. One approved KDE cycle returned KWin from RX to Z1 and back to RX at 1080p144. Waydroid stopped. Next LAB-008 requires approval for Game Mode and detach. Ownership released.

Owner approved the cycle. On d9f51ee KWin confirmed RX → Z1 → RX with card renumbering. Repeated on profile C. No further actions authorized.

## LAB-008 — Game Mode Safe Detach | done | unclaimed | Bazzite AMD, 83N6
2026-12-28T14:09:06+03:00. Owner requested a retest on 51c711b. Own ledger, history, evidence and handoff. Owner confirmed saved work and authorized Game Mode, Safe Detach and reconnect. 2026-12-28T14:11:51+03:00 Codex lab-140906. LAB-008 passed the idle Game Mode round trip on 51c711b, profile C. RX to Z1 and back to RX. Two PCI bridge power errors at physical disconnect. 2026-12-28T14:13:20+03:00 Codex lab-141258. Owner confirmed normal colors on reconnect and a fully dark internal panel. LAB-018 did not recur in this cycle. Next seek approval for the LAB-009 sleep check. Ownership released.

Approved idle cycle on d9f51ee, then profile C. Gamescope switched to Z1 and back to RX. Track the visual artifact separately in LAB-018.

## LAB-009 — Suspend and cold start | deferred | unclaimed | Docked 83N6
2026-12-28T14:17:33+03:00. Owner requested Horizon cycle. Own ledger, history, evidence and handoff. 2026-12-28T16:03:54+03:00 Codex lab-141733. Owner took over all device actions. LAB-009. Two owner-operated Horizon cycles passed on 51c711b, profile C. First wake coincided with mouse movement. Second wake used the power button with keyboard and mouse untouched. Neither reported as spontaneous. Long sleep and touch remain pending. Ownership released.
2026-12-28T14:13:42+03:00. Owner confirmed saved work and approved Game Mode and one short idle sleep with dock connected. Own handoff, ledger, history and evidence. 2026-12-28T14:17:09+03:00 Codex lab-141342. LAB-009 idle sleep passed on 51c711b with profile C. Owner confirmed a button wake, normal operation and manual return to KDE. Next seek approval for a separate Horizon sleep cycle. Ownership released.

Approved short sleeps with Horizon and without a game, plus startup, were verified. LAB-011 and LAB-012 addressed separate failures. Long sleep and touch checks require fresh approval.

## LAB-010 — Local installation and Selfheal | done | unclaimed | Bazzite AMD core and session

Installed 97aaf51 with owner approval. Individual files were updated later. Recheck installed copies and templates before any new installation.

## LAB-011 — Repeated attach event | done | unclaimed | 83N6 and RX 9060 XT

6302a07. Verified that d9f51ee skipped the redundant restart on wake. Five tests. A physical reconnect still triggers a switch.

## LAB-012 — Prevent repeated poweroff | done | unclaimed | Bazzite AMD/Intel
2026-12-28T16:12:22+03:00. Owner confirmed boot. Own ledger, history, evidence and handoff. 2026-12-28T16:14:36+03:00 Codex lab-161222. LAB-012 passed one docked cold start on profile C, Bazzite AMD 51c711b. No repeated poweroff. Early PCIe link loss recovered before Gamescope. No further power actions authorized. Long sleep and touch deferred. Ownership released.
2026-12-28T16:07:43+03:00. Owner confirmed saved work and one docked poweroff. 2026-12-28T16:08:29+03:00 Codex lab-160743. LAB-012 pre-poweroff checkpoint. Owner authorized one docked poweroff after saving work. Treat authorization as consumed. Await manual cold start. Compare the private egpu-lab012-cold snapshot with the new boot, inspect previous shutdown, recovery guard, Selfheal, RX and panel. Long sleep and touch deferred by owner.

1439385. Eight tests and one authorized power cycle after Safe Detach without a second poweroff. No real kernel panic was induced.

## LAB-013 — Explicit IOMMU policy | done | unclaimed | Bazzite AMD/Intel

Installed 4d5ca40 with approval. After removing iommu=pt and rebooting, EAC readiness was 10/10. This measures readiness only. Shared function isolation was tested with fixtures at 021f711.

## LAB-014 — PCIe and Thunderbolt parameters | done | unclaimed | Profile C, 83N6 AMD
2026-12-28T16:15:46+03:00 Codex lab-161546. Own ledger, history, LABAMAN and handoff. 2026-12-28T16:17:22+03:00 LAB-014 complete for the tested 83N6. Keep C as the rollback baseline. Boot, KDE and Gamescope Safe Detach, short sleep, Horizon resume and docked cold start worked without the five Buddy PCIe and Thunderbolt arguments. LAB-017 and LAB-018 remain separate. Ownership released.

1b9381f integrated in 4529734. Approval covered installation and completed cycles. The original PID was confirmed for 76 minutes. By 01:48 MSK the PID had changed. Continuity to the end of the run remains unverified. Review completed above.

## LAB-032 — RX audio DMA messages in Gamescope and KDE | deferred | unclaimed | Bazzite AMD 83N6
2026-12-28T20:14:02+03:00 Codex lab-201353. Own ledger, history, LABAMAN and handoff. LAB-032 read-only PCIe review. On this Navi 44 and kernel the SMU PCIe force callback returns success without applying the requested level. Do not treat C as a proven PCIe lock. Audio cause unresolved. No hardware writes or test authorization. Ownership released.
2026-12-28T20:08:04+03:00 Codex lab-200752. Own ledger, history, LABAMAN and handoff. LAB-032 passive review only. Owner declined playback. RX FIFO messages recurred under light desktop load without detach. Compare matched monitor playback on C and D only if separately authorized. No system changes or pending actions. Ownership released.
2026-12-28T19:50:55+03:00 Codex lab-195042. Own ledger, history, LABAMAN and handoff. LAB-032. RX HDA status 0x08 and 0x28 both include FIFO error. Await approval for two targeted silent playback trials on D. No host changes. No root cause established. Ownership released.
2026-12-28T19:20:20+03:00 Codex lab-192006. Own ledger, history, LABAMAN and handoff. LAB-015 D owner confirmed normal monitor sound, no flashes during switching and a fully dark internal screen after reconnect. LAB-032 remains open. Recorder shows KDE by 19:18:34 MSK. RX audio DMA messages recurred at 19:19:31 through at least 19:20:08 in KDE (0x28 and 0x08). Kernel suppressed callbacks, so message counts are not event totals. Cause unknown. Next compare audio under matched conditions. No live actions approved. Ownership released.

2026-12-28T19:19:07+03:00 Three bursts on D, absent in retained C comparison windows. No causal attribution.

## LAB-015 — RX power management | done | unclaimed | Profile D, 83N6 AMD
2026-12-28T19:49:32+03:00 Codex lab-194913. Own ledger, history, LABAMAN and handoff. LAB-015 complete for the tested 83N6 and RX 9060 XT. Owner confirmed docked cold start. D remains active, C is the rollback baseline. BDM, both idle detach cycles, Horizon resume and cold start passed. LAB-032 remains open for audio comparison. No further power actions authorized. Ownership released.
2026-12-28T19:42:01+03:00 Codex lab-194145. Own ledger, history, LABAMAN and handoff. 2026-12-28T19:42:01+03:00 LAB-015 D cold start checkpoint. Owner gave the go-ahead after the poweroff request. One docked poweroff follows. Treat permission as consumed. Compare private egpu-lab015-cold snapshot, shutdown journal and boot count. Verify RX, BAR, screens, auto DPM, Selfheal and EAC. Ownership released.
2026-12-28T19:30:15+03:00 Codex lab-193001. Own ledger, history, LABAMAN and handoff. 2026-12-28T19:30:48+03:00 LAB-015 D owner-run Horizon sleep passed. Owner confirmed button wake, normal gameplay and sound, then manual exit. LAB-032 remains open. Cold start pending explicit poweroff approval. Check previous shutdown, boot count, DPM, BAR, screens, Selfheal and EAC on return. Ownership released.
2026-12-28T19:16:34+03:00 Codex lab-191613. Own ledger, history, LABAMAN and handoff. Owner approved one Game Mode detach cycle. LAB-015 D Game Mode graphics round trip passed. LAB-032 tracks RX audio DMA bursts. Owner feedback recorded under LAB-032. No further live actions approved. Ownership released.
2026-12-28T19:15:34+03:00 Codex lab-191516. Own ledger, history, LABAMAN and handoff. LAB-015 D passed one approved KDE Safe Detach and reconnect. Waydroid stopped. KWin RX to Z1 to RX verified. Approval consumed. Game Mode cycle requires separate approval. Ownership released.
2026-12-28T19:12:58+03:00 Codex lab-191244. Own ledger, history, LABAMAN and handoff. LAB-015 D sustained BDM check passed. Same process for 2 h 51 min 32 s through 19:12:43 MSK. All 2982 RX samples auto. Game still running at inspection. Next seek approval for KDE Safe Detach after game exit. No host actions approved. Ownership released.
2026-12-28T16:44:01+03:00 Codex lab-164333. Own ledger, history, LABAMAN and handoff. LAB-015 D passed initial 22 min of BDM. Same main PID through 16:43:33 MSK. All 382 RX readings auto. If play continues, compare 76 minutes at 17:37:11 MSK. Detach and sleep still pending separate approval. Ownership released.
2026-12-28T16:23:19+03:00 Codex lab-162319. Own ledger, history, LABAMAN and handoff. 2026-12-28T16:24:05+03:00 LAB-015 D early BDM load. Owner launched the game, main PID 45889 observed through 16:23:47 MSK. RX stayed auto. Recheck PID, recorder and kernel after sustained play. No power actions approved. Ownership released.
2026-12-28T16:19:34+03:00 Codex lab-161934. Own ledger, history, LABAMAN and handoff. 2026-12-28T16:20:04+03:00 LAB-015 D boot verified on 83N6. RX auto in Gamescope and KDE, keeper inactive, EAC readiness 10/10. Reboot approval consumed. Next compare owner-run BDM load with C. Detach and sleep on D pending separate approval. Ownership released.
2026-12-28T16:15:46+03:00 Codex lab-161546. Own ledger, history, LABAMAN and handoff. 2026-12-28T16:17:22+03:00 LAB-015 D staged with owner approval. Only amd_tuning changed to automatic, root:root 0644. Saved C and boot baseline in private egpu-lab015 state. rpm-ostree kargs unchanged. One approved docked reboot follows this checkpoint. Treat permission as consumed. Compare boot ID before proceeding. Check DPM, keeper, RX BAR, nodes, screens, Selfheal and EAC on return. No further power actions. Ownership released.

The switch in 1b9381f passed simulation. Verify the live DPM level after the next profile change.

## LAB-016 — Missing Gamescope PID in the recorder | done | unclaimed | Bazzite KDE AMD
2026-12-28T14:05:11+03:00. Owner completed the game cycle. 2026-12-28T14:06:16+03:00 Codex lab-140511. LAB-016 verified on the owner-run Horizon Zero Dawn Remastered to KDE Wayland transition. The recorder kept its PID and continued RX sampling. Next seek approval for a KDE Safe Detach cycle on this revision. Ownership released.

2026-12-28T01:51:44+03:00. Local fix c06e5d7 and test isolation 5bdd601. Avoid reading /proc//environ or reusing an exited game's data on Bazzite KDE Wayland AMD/Intel installs. Two of four fixtures failed before the fix, then 4/4 passed. Installed during LAB-030. Desktop game coverage remains simulated.

## LAB-017 — Spontaneous wake while idle | deferred | unclaimed | Profile C, s2idle

One occurrence via systemctl, IRQ 9. Two manual button wakes, IRQ 7. Cause unknown. If it recurs, compare wake sources with approval.

## LAB-018 — Transient distortion on reconnect | deferred | unclaimed | Game Mode, DP-7

Owner report and cce78fe. Normal colors reported during the 28 December LAB-008 retest on 51c711b. HDR enabled after about six seconds, as on ordinary entry. If it recurs, compare the visual timestamp with the logs. Cause unknown.

## LAB-019 — Restore the task ledger | done | unclaimed | Local coordination

Requested by the owner after the audit. Checked identifiers, states and preservation of upstream records. Previous ledger available at 1d51760.

## LAB-020 — Review isolation and prepare PRs | done | unclaimed | Local Bazzite branches

2026-12-28T01:51:44+03:00. Owner requested local audit corrections. Base 4ae6d0d. IOMMU isolation 021f711, panel f94ff1a, profiles ff239b1. At a637e56, 56 Python tests and the shell test passed. Eight drafts in LABAMAN-PR-DRAFTS.md. Limitations in LABAMAN.md. Start with modetest after owner approval and a fresh base check. Nothing published.

## LAB-021 — Restore English repository documentation | done | unclaimed | Integration branch only

Owner requested English throughout the fork. Codex lab-20261228-015449-msk updated the six coordination files. Verified the original 20 task states, upstream sections, revision references and eight draft branches. No code or host changes.

## LAB-022 — Publish the fork branches | done | unclaimed | Labaman/EGPU-Buddy only

2026-12-28T01:58:06+03:00. Owner requested publication of all fork work. Scope covers nine fix/bazzite-* branches and integration/legion-go-s. At 2026-12-28T01:58:51+03:00, Codex lab-20261228-015727-msk verified all ten pushed tips against origin, including integration at b267687. This follow-up updates the publication record only. Master remains at 4ae6d0d. No tag, release, workflow or upstream PR.

## LAB-023 — Explain missing modetest at installation | done | unclaimed | Bazzite core installer

2026-12-28T02:04:24+03:00. Owner approved extending LAB-002 with a visible warning, package command and reboot guidance. Completed locally at 2026-12-28T02:06:14+03:00 by Codex lab-20261228-020347-msk. Topic 321a029, integration e17f3ad. Stub matrix and 56 Python tests passed. See LABAMAN.md. No live installation or publication.


## LAB-024 — Publish the modetest installer update | done | unclaimed | Labaman/EGPU-Buddy

2026-12-28T02:07:04+03:00. Owner approved pushing the modetest and integration branches. 2026-12-28T02:07:40+03:00. Verified by Codex lab-20261228-020704-msk. LAB-024. Published fix/bazzite-modetest at 321a029 and integration/legion-go-s at 8aeed9a to Labaman/EGPU-Buddy. Both remote tips matched. This follow-up records the push. No upstream PR or release.

## LAB-025 — Capture the real modetest warning | done | unclaimed | Bazzite KDE

2026-12-28T02:09:05+03:00. Owner approved an isolated dialog and window capture for the PR preview. 2026-12-28T02:10:36+03:00. Codex lab-20261228-020905-msk verified the English PNG and updated the PR draft. See LABAMAN.md for the local file. No installation or publication.

## LAB-026 — Shorten the modetest PR draft | done | unclaimed | integration only

2026-12-28T02:13:38+03:00. Owner requested a concise upstream-style draft. Codex lab-20261228-021305-msk checked scope and evidence against 321a029 and upstream 4ae6d0d. Only the first draft changed. No submission.

## LAB-027 — Plan upstream alignment before testing | done | unclaimed | integration only

2026-12-28T10:46:05+03:00. Owner requested a written plan only. 2026-12-28T10:48:45+03:00. Codex lab-20261228-104605-msk completed integration_eGPU.md. Verified nine topic tips, base, test paths and local links. Next claim the scope audit starting with modetest. No files reserved. No runtime or host changes.

## LAB-028 — Scope audit and local corrections | done | unclaimed | integration and topics
2026-12-28T11:08:28+03:00. Owner requested completion. 2026-12-28T11:13:19+03:00 Completed local scope review at ed39429 and b95ad30. Four regression fixes verified. See integration_eGPU.md for coverage. Files released.

2026-12-28T10:49:57+03:00. Owner requested plan execution. 2026-12-28T10:51:55+03:00 Isolated and combined suites passed. Resume shared file review per integration_eGPU.md. Files released.

## LAB-029 — Installer safety and scenario isolation | done | unclaimed | Bazzite topics

2026-12-28T13:01:49+03:00. Owner requested local review corrections. 2026-12-28T13:04:54+03:00 Codex lab-130149. LAB-029 complete locally. Session hook protection, NV dialog exclusions and scoped DMA, recorder and panel checks passed on review/eight 6170121 and integration 51c711b. Next compare installed files and Selfheal with the candidate before approved device tests. Ownership released.

## LAB-031 — Publish reviewed branches | done | unclaimed | Labaman fork

2026-12-28T13:05:49+03:00. Owner requested commit and push. 2026-12-28T13:06:27+03:00 Codex lab-130549. LAB-031. Published integration through 3e531aa and seven updated topics to Labaman/EGPU-Buddy. Verified all nine topic tips. Ownership released.

## LAB-030 — Installed system audit and rollback preparation | done | unclaimed | Legion Bazzite

2026-12-28T13:07:33+03:00. Owner requested LAB-030. 2026-12-28T13:10:21+03:00 Codex lab-130733. LAB-030 complete. Owner approved 17 replacements and a recorder restart. Installed the 51c711b runtime on Bazzite Deck 45.20261228. All 25 audited hashes matched. Next obtain session approval for LAB-016, keeping the recorder running across a Steam game exit and return to KDE. Ownership released.

---

## Upstream records for reference only

## 2026-12-15 — 0.7.317 RELEASED; Intel handhelds on master (63f4085), NOT released | waiting-user (outline preview OK) | unclaimed | Intel hosts only
- MSI Claw 8 EX AI+ (board_name MS-1T91) + Acer Predator Atlas 8 (board_name F900_PTG): built-in Intel GPU (xe/i915, 0x8086) handled where only amdgpu/0x1002 was looked for (9 spots in system/ + user/), board_name added to the handheld match, one-time "Intel still being tested" welcome at the first eGPU on an Intel host (main.py pop_notice, _INTEL_HOST). Stand-in tested only; no Intel unit. Risks: xe needs kernel >= 6.17; eGPU ReBAR on Panther Lake TB4 unknown; TB root-port IDs unknown.
- c6b251a (0.7.318 on master, NOT released): ClawDeck (IHulkSmashI, no licence -> never bundled) offered once on Intel Claw/Atlas from its latest GitHub release via Decky's install_plugin + GitHub sha256 digest (verified matches); CLAWDECK_XMX=0 exported in both eGPU-render branches of nv-egpu-gamescope-session (Intel host only); nv-egpu-buddy-mount skips set-cpu-performance on Intel+ClawDeck. No TDP overlap: EGPU Buddy never writes RAPL/PPT/fans on Intel. Atlas 8 antifreeze udev+template unit (0502:f901, stands down if InputPlumber active and knows Atlas). Intel session ICD line now pipefail-safe.
- Outlines handhelds/msi-claw-8-ex.svg + acer-predator-atlas-8.svg drawn by us from review photos (upstream glyph repo has neither): UNCOMMITTED, waiting for the owner's OK on the preview. Then add a CREDITS line and release.
- Disk cleanup on owner's LG2: 0.2 -> 87 GB free; orphan game prefixes + Desktop voice/motion folders moved to /mnt/7c84.../Moved-from-CachyOS-20261215.

## 2026-12-30 — 0.7.328 (owner OK'd the release; hardware tests later)
- #19: egpu-kernel-cmdline --adopt / --choices / --choose, /etc/nv-egpu-buddy/kernel-choice (AMD / Intel only); KernelModal in the plugin. NVIDIA writes what it wrote before.
- systemd-boot: any one entries folder is enough (was: all three); an entry with iommu.passthrough=0 (CachyOS EAC) gets no iommu=pt; entries without an options line are left alone.
- dp-replug waits for KWin and goes once more (NVIDIA, DisplayPort, desktop); logs as egpu-dp-replug.
- Not on hardware: the window, systemd-boot, a real monitor wake. Labaman is preparing a general AMD eGPU PR (parameters too): check it against kernel-choice.

## 2026-12-30 — 0.7.327: PR #18 (Labaman) merged: Bazzite + AMD / Intel, no iommu=pt when iommu.passthrough=0 is set. Owner OK'd the release.
- Not covered: CachyOS (its eac-setup sets iommu.passthrough=0 only in its own EAC boot entry). Issue #19 open: plugin updates write kernel parameters without asking (EGPU_AUTO_YES=1); show the changes first, preview to the owner before building.

## 2026-12-30 — 0.7.326: Bazzite + NVIDIA (report by SilverplayerX: Acer Predator Atlas 8, Bazzite 45 Testing, XG Mobile). Owner OK'd the release.
- egpu-bazzite-driver follows /etc/nv-egpu-buddy/driver-dir (absent = 615); --save / --put-back for the way back; egpu-driver-trial has a Bazzite path; new installs start on 620; Driver Lab builds betas in the container.
- egpu-session-env loads the NVIDIA settings on both eGPU routes; panel off after a start straight onto the eGPU. main.py: one broken byte no longer stops the support report (everyone).
- Checked: 620.73.04 and 620.85.02 built for 7.3.9-ogc2.1.fc45; 620.73.04 installed inside the bazzite-deck:testing image. NOT on hardware: live driver switch, 620 in Game Mode, panel off, Smooth Motion in a game.
- Open, not in this release: the owner's DP monitor stayed dark once when KWin stalled during the wake guard's replug (12-30 14:15).

## 2026-12-30 — 0.7.325 RELEASED: PRs #16 + #17 (Labaman) merged, with follow-ups.
- egpu-generic: no logout when KWin already draws on the eGPU, every AMD / Intel eGPU, all systems (was 83N6 + RX 9060 XT).
- egpu-screen watch, class OneScreen: that logout also re-applied "one screen"; now done on monitor return / swap. Several screens turned on in KDE are kept and logged. AMD / Intel only.
- Bazzite Game Mode hook: a saved screen that is not connected no longer hides a connected one; a custom hook file no longer stops the install.
- Game Mode without a monitor on the eGPU: gamescope is told to use the handheld's card, every AMD / Intel eGPU (Bazzite hook; nv-egpu-gamescope-session on SteamOS / CachyOS).
- RX 9070 / 9070 XT on Bazzite: the hook runs egpu-generic rebar before gamescope and sets the empty DXVK / VKD3D config (it only ever existed in the SteamOS / CachyOS session script; PR #17 removed nothing).
- Not on hardware yet. Open: OCuLink on Bazzite (hook needs the kernel's "removable" mark); the DXVK / VKD3D buffer settings other AMD cards get on SteamOS / CachyOS are not set on Bazzite.

## 2026-12-29 — 0.7.324 prepared (PR #15 merged + two follow-ups), publish needs the owner's OK
- egpu-kwin-env (Bazzite, NVIDIA eGPU): result names only an NVIDIA card with no connected screen -> pinned to the handheld (KWin + mesa). Monitor returning: egpu-hotplug-mount's crosstalk check re-logs onto the eGPU.
- 00-egpu-free-nvidia-modeset.sh (SteamOS / CachyOS, AMD / Intel branch): drops a leftover KWIN_RENDER_NODES equal to the handheld's node from the user session.
- tests/test_bazzite_kwin.py 15 cases. Neither follow-up tested on real hardware.

## 2026-12-26 — 0.7.322: CachyOS session switch for every eGPU (owner: "needs to be fixed for all users affected")
- egpu-buddy-return-to-game.sh: any vendor, plasmalogin or sddm, when CachyOS's steam-set-session exists; pin released only when zz-steamos-autologin.conf asks gamescope and is NEWER than our pin (CachyOS writes gamescope there at every desktop login by default, so "asks gamescope" alone would break attach relogins).
- egpu-dm-session drop_stale_main (pin/unpin/migrate): removes only Session= from a leftover /etc/plasmalogin.conf, keeps User=/Relogin=; restores the file 0.7.321 moved aside.
- Stand-in tested only; no AMD/Intel or sddm CachyOS machine has confirmed it.
- Open: leaving Game Mode with the eGPU attached starts egpu-hotplug-mount + egpu-gamemode-switch (gamescope-session.target restart while the desktop starts, waits ~2 min; seen 09:16:35, desktop came up fine).

## 2026-12-26 — 0.7.321 (owner OK: "yes we need to release an update so long as you already resolved the issues")
- CachyOS gamescope-session-cachyos 1.1.6-3 moved the session switch from /etc/plasmalogin.conf to /etc/plasmalogin.conf.d/zz-steamos-autologin.conf: our zzz- pin and the stale main file outranked it. Fixed in egpu-buddy-return-to-game.sh + egpu-dm-session unpin. Owner's live switch to Game Mode worked and the hook fired, but the pin had been removed by hand before it: the switch WITH the pin in place is stand-in tested only.
- Wake guard: DisplayPort only (its replug scrambled the LG TV on native HDMI until a reboot; cause in the driver's HDMI re-link unknown); dp-replug announces the change itself (12 s -> 2 s gap). Owner: monitor wakes worked; a long sleep (30+ min) is not confirmed.
- egpu-screen / tray find KWin's socket when started before the login environment (egpu-screen proven at the 09:02 boot; reference path only). Launcher no longer starts a second server while the unit is in its restart pause (stand-in tested).
- TV: LG on the AORUS box's native HDMI runs 4K120 HDR; the CH7218 adapter garbles above 4K60 (HDMI side), not solved.
- Open: long monitor sleep; why an HDMI re-link scrambles; handheld outline SVGs (untracked, owner OK pending).

## 2026-12-14 — 0.7.317 on master (180e591), NOT released (waiting-user OK) | unclaimed | owner's LG2 + RTX 5060 Ti, CachyOS
- RESTART LOOP with eGPU connected (regression since 2026-11-10): two causes. (1) nvidia autoloaded via the card's nvidia_drm modalias (install /bin/false lines never consulted) -> boot-enumerate unbind -> reset; fixed with blacklist lines (777e6dd), proven: boots arrive driverless, 16 GB BAR1. (2) Even with driver unloaded + GPU removed + stock BAR, restart looped before userspace (no logs, "..." screen); shutdown teardown now also de-authorizes the TB device (180e591). PROVEN 2026-12-14 16:23 + 16:27: de-authorize logged, both restarts booted, BAR1 16384 MiB. /etc/nv-egpu-buddy/skip-shutdown-teardown removed on the owner's machine.
- Also in 0.7.317: hotplug-mount skips PCIe bring-up when the eGPU already drives a display (black ultrawide from link retrain on drm change events; tested once); panel off on the already-NVIDIA-only path (touchpad); safe-detach resets BAR1 request to stock + marks deliberate removal; surprise-recover no longer skips during detach handoff (15:24 panic, untested).
- Owner rule: session must never be 256 MiB (full ReBAR always).
- Pending: release 0.7.317 (owner OK), issue #12 reply (owner OK), EGPU-DESKDETACH.

## 2026-12-13 — 0.7.316 on master, NOT released (waiting-user OK) | unclaimed
- EGPU-TOUCHPAD (60e8eba, live on owner's LG2): touchscreen-as-touchpad switched off 1 s after the panel went dark, every time. amdgpu keeps a minimum backlight (actual_brightness 996/472000 while brightness=0, bl_power=4), so screen_state saw "lit". Dark now = requested OR actual brightness 0 (bl_power still ignored, 2026-11-11 fix holds). Also guardian() children were never reaped: 288 zombies -> now reaped (Tasks 5). Verified live: touchpad on and holding, selftest OK.
- EGPU-BZEAC: Bazzite easyanticheat_eos sysext carries usr/local and hides /var/usrlocal. Fix = egpu-usrlocal-keep.service/.path + usrlocal-keep.sh (overlay lower=/usr/local upper=/var/usrlocal, fresh workdir) + selfheal + plugin _usrlocal_keep(). Stand-in tested only; 1khanfusion to confirm after release.
- EGPU-EACWARN: plugin detects EAC Linux v2 (sysext / eac kernel) -> non-removable conflict + one-time toast + report line. EAC support is NOT a target (owner): needs SB/lockdown/no iommu=pt/no MOK, conflicts with patched driver.
- EGPU-DESKDETACH (NOT built): desktop Safe Detach crashed the desktop — KWin 6.8 GpuManager opens all render nodes (KDE bug 521914) so relogin KWin held card0+renderD129; helper waited 40 s then forced logout. Proposed: hide NVIDIA nodes from new KWin during handoff, mask (not stop) portal/helpers, fallback ~8 s. Needs owner + eGPU for live test.
- After release: post issue #12 reply (owner OK).

## 2026-12-03 — EGPU-QAMTABDUP: Quick Access sidebar fills with copies of Decky's and EGPU Buddy's tab icons | on master as 0.7.316 (NOT released; waiting-user) | unclaimed | opt-in QAM tab only (every NVIDIA install with "EGPU Buddy tab in Quick Access" on)
- Czeladnik (Discord, photo, 0.7.315): sidebar shows plug + GPU-card icons repeated ~6 times. Cause (Decky frontend/src/hooks/tabs.tsx, main): TabsHook.render() appends ALL its tabs to Steam's tab array whenever the number of decky tabs there differs from its list, without removing the old ones; Steam keeps that array between renders, so every add/remove after the first render (our toggle, the eGPU-only 5 s show/hide, plugin reload: onDismount removeById + add) stacks another copy of every Decky tab (Decky's own = plug icon, ours = BsGpuCard).
- Fix (befee63): fixTabsRender wraps the TabsHook instance render once (__egpuDedup), only where our tab is used (qamTab, tabPrefs when the option is on); onDismount touches Decky's tabs only if we had a tab. Stand-in with Decky's own render logic: reproduces his column; one set with the fix; old copies cleared at the next redraw. NOT tested in Steam. Owner confirmed the user had the optional tab on.

## 2026-12-03 — EGPU-BZ45: 1khanfusion, Bazzite 45 auto-update broke the setup (report mb7b6mb) | waiting-tester; 0.7.316 diagnostics on master (not released) | unclaimed | Bazzite
- Report: plugin 0.7.315, system 0.7.243, Bazzite 45 (F45.20261112), kernel 7.3.3-ogc1.1, NVIDIA 615.78.08.
- Findings: the OS image did NOT change (still 45.20261112, same kernel). Since the 12-02 12:10 boot every /usr/local/sbin/egpu-* is missing (units fail 203/EXEC) and selfheal's reinstall fails "mkdir /usr/local/share: Read-only file system": /usr/local no longer leads to the writable /var/usrlocal (our gamescope from /var/usrlocal still in older snapshots). sysext list now has a new "easyanticheat_eos" next to egpu-nvidia. Timeline: 12:05 an Epic Games AppImage ran (2 WebKit crashes), 12:09 reboot, 12:10 broken. UNPROVEN that easyanticheat_eos carries usr/local (report cannot show it). The report's "did NOT reach the login screen" label for boot -1 is wrong (it shut down normally).
- 0.7.316 on master (NOT released): Bazzite-only selfheal log line + report section naming extensions with their own usr/local (stand-in tested: hidden / ok / not Bazzite). Next: tester runs the check commands (owner was given them), removes that extension, restarts; then the self-repair reinstalls 0.7.315.

## 2026-12-02 — 0.7.315 RELEASED (follow-up to 0.7.314) | waiting-tester | unclaimed
- The owner meant "610/615 don't need to be held" = no 615/610 return options in the app any more. The Return button now shows only for an earlier 620 build an in-place update replaced, and revert_driver_trial refuses anything else. 610/615 machines are still offered the switch to main; the trial's own automatic return on failure is unchanged.
- The beta did not show: the lab watch had run before NVIDIA tagged 620.85.02, and the timer was 12 h away. The plugin now starts the watch once per EGPU Buddy version, at load.
  - On the owner's LG2 the lab was started by hand: 620.85.02 grade A, built, recipe in place (including the 190 file); "Try beta driver 620.85.02" is offered.
- The owner's update ran install.sh with the driver component (setup unit) and rebuilt 620.73.04 in place on CachyOS: NVML "Driver/library version mismatch" until restart/replug.
  - SteamOS: install.sh now passes EGPU_DEFER_SWAP=1, so an image built while the driver is loaded is swapped in at the next boot.

## 2026-12-02 — EGPU-DRV62073 + EGPU-VRAMPATCH + EGPU-DESKRES | waiting-tester | RELEASED as 0.7.314 2026-12-02 (owner: "release it"); untested on hardware
- Main driver 620.70.06 -> 620.73.04 (Driver Lab recipe, grade A; ran on the owner's LG2 2026-11-21..22). The owner chose to move 620.70.06 machines too: install.sh marks them once (driver-update-<ver>-offered) and the plugin's switch offer runs egpu-driver-trial start.
  - The trial now handles an in-place update: OPV comes from modver / the recorded "from".
  - SteamOS keeps the old image as egpu-nvidia.raw.prev, which is the automatic way back.
  - A rebuild is refused while the installed version differs from the folder's (it would change the version under a loaded module).
- Beta 620.85.02: the Driver Lab grades it A against 620.73.04 (all 10 patches exact, audit empty; run in a scratch HOME, not built). Users' watch offers it by itself.
- Extras "Test patch for vram" (opt-in): patch 190 = NVIDIA PR #1542 @ 4e49e2a byte for byte (sha256 8867b63f...).
  - Applied by the 620 PKGBUILD only when /etc/nv-egpu-buddy/vram-test-patch exists (SteamOS: copied into the build root), with -F0 after a dry run; already in the source = skipped; mismatch = build goes on without it.
  - The path is held in $_vp so the Driver Lab does not port it as an always-on patch.
  - The package records /usr/lib/nvidia-egpu/vram-test-patch. The plugin shows pending / built / active; active = loaded build-id found in the installed module file.
  - Validated:
    - the upstream reproducer: stock 620.70.06 / 620.73.04 / 620.85.02 HANG, patched PASS (mapping_list.c is identical in all three);
    - real makepkg builds of 620.73.04 with and without the patch: intermapRegisterDmaMapping 0x208 -> 0x24f bytes, same in the final nvidia.ko; the patched build has 3 btreeInsert, 2 failure prints and 1 unlink (the unlink only on the inserted path).
  - Not loaded on hardware, no game tests.
- Desktop app (subagent): per-screen resolution dropdown (new privileged set-screen-mode) + the plugin's best-resolution toggle text. NVIDIA reference path only; offscreen-rendered with a stub backend, not clicked live.

## 2026-12-01 — EGPU-GPUKEEP update: 0.7.313 RELEASED | waiting-tester | unclaimed | opt-in toggles only
- Quick Access tab icon is now BsGpuCard (was FaPlug, the same as Decky's). New toggle qam_tab_egpu_only: the frontend polls get_keep_awake().egpu every 5 s and only shows the tab while an eGPU is on the bus.
- Taken from avishai0258/steamos-egpu-manager (MIT, AMD-only):
  - egpu-mode-keep now saves and restores Steam's whole ShaderCacheManager block per GPU, including ProcessingQueue (the owner's config had 14 games queued);
  - with shader_keep on, it deletes /dev/shm/u$UID-Shm_* while Steam is not running (74 files, 499 MB were found on the owner's machine).
- Not taken: the bigger cache-size limit (Steam already sets 5G / 10G), swapping the whole folder per GPU, and their vulkaninfo owner check (RADV only).
- Not tested on hardware. The self-test passes, and vdf_block was checked read-only against the real config.vdf (braces balanced).

## 2026-11-30 — EGPU-GPUKEEP: per-GPU shader keeping, per-GPU game settings, Quick Access tab (all opt-in, off by default) | waiting-tester: 0.7.312 RELEASED 2026-11-30 (owner: "it needs to be released", owner will not test) | unclaimed | every NVIDIA install (toggle-gated; off = old code paths)
- 2026-11-30 checkpoint: ON MASTER 78b042c, NOT released. Preview PNG sent to owner (Setup section, shader list with real LG2 sizes, QAM tab). Tested: egpu-mode-keep --selftest (swap both ways, Steam record restore, settings files, release, off = untouched); backend stand-in (list, delete per kind, refuse while a game runs, bad appid, preset paths inside/outside); npm build. NOT tested: real Game Mode switch with shader_keep on (does Steam stop pruning/requeueing with the restored record?), QAM tab in real Game Mode, Decky file picker. Next after OK: version bump + release notes + ./release-local.sh, then owner turns shader_keep on and switches eGPU<->handheld twice; check ~/.local/state/nv-egpu-buddy/mode-keep.log and Steam logs/shader_log.txt for "Pruning old".
- Owner 2026-11-30 relayed 3 user feature requests (own QAM tab; shader manager + keep shaders per GPU; eGPU/iGPU game settings presets) and said: "fix this and add features gated behind optional toggle to prevent messing with what currently works and allow more testing".
- Evidence (owner LG2 Steam logs/shader_log.txt): Steam keeps ONE current GPU record (config.vdf ShaderCacheManager CurrentBucketGPU/Driver); on a GPU change it logs "Current buckets changed! Pruning old entries", deletes the other GPU's per-game folder (Mesa SF 21x, NVIDIA 6x) and requeues every game; replay often killed (-10) so it repeats. DeckyHub proves a plugin can add its own QAM tab via window.__TABS_HOOK_INSTANCE (Decky-internal).
- Files owned: user/.local/bin/egpu-mode-keep (new), user/.local/bin/nv-egpu-gamescope-session (one toggle-gated line before exec), decky-plugin/egpu-buddy/main.py + src/index.tsx (new toggles/views), RELEASE-NOTES.md.
- NOT released; owner rule: preview before UI change. Next: build, stand-in tests, preview render, owner OK, then release.

## 2026-11-30 — EGPU-DECKYPRE: Decky pre-release repair installed stable Decky | done: 0.7.311 RELEASED (stand-in tested only) | unclaimed | every install with the Decky watchdog (Steam/SteamOS beta, Decky UI not loading)
- Cause: Decky's installer is one shared script choosing by file name; egpu-decky-prerelease saved it as install.sh -> stable 3.3.1 every time instead of 4.0.0-pre1 ("Support new Steam Betas (only)"). Fix: real file name, verify a -pre version, reload Game Mode once idle (egpu-gamemode-switch), fresh daily throttle key. Proven with Decky's own selection code; not run on a beta machine. Scope note for owner: watchdog was ungated before; the fix is too.

## 2026-11-27 — EGPU-620BASE + EGPU-BOOTUNBIND | done: 0.7.310 RELEASED; 620BASE CONFIRMED by the reporter (issue #11 closed by owner 2026-11-30); BOOTUNBIND not yet hardware-confirmed | unclaimed | SteamOS (620 base) + every boot-enumerate run (in-use guard)
- Issue #11 (MichalS97, Legion Go S, SteamOS 3.9.5): driver gone every restart = selfheal & co. hard-coded /home/.egpu-buddy, 620 lives in /home/.egpu-buddy-620. Owner LG2 boot loop with eGPU connected = boot-enumerate unbinding a GPU held by nvidia-persistenced -> platform reset; now skips the BAR block while the GPU is in use. Scope note: the in-use guard is in a shared script without a scenario gate (reference-path bug); owner to confirm keeping it everywhere. Next: owner's eGPU-connected reboot; reply on issue #11.

## 2026-11-23 — EGPU-ALREADYINSTALLED: installers detect an existing install | done: 0.7.309 RELEASED 2026-11-23 (stand-in tested only) | unclaimed | every install route (.run front end + one-line script); plugin + install.sh unchanged
- Owner 2026-11-23: a user installed through all 3 README methods (Decky zip, .run, curl one-liner); the app should detect it is already installed. No report file. Finding: the plugin already does (installed_version -> Repair/Update button); installer/steamos-egpu-buddy and get-egpu-buddy.sh do not. Plan: read /etc/nv-egpu-buddy/version (written by install.sh, removed by uninstall) in those two; same version -> "already installed, nothing to do" (default: close; reinstall still possible), older -> update, newer -> downgrade warning (default no). install.sh, the plugin, selfheal and the updater are NOT changed (non-interactive paths stay byte-for-byte). README: "pick one method". Files: installer/steamos-egpu-buddy, get-egpu-buddy.sh, README.md (Install section), RELEASE-NOTES.md, VERSION.
- Done on master (0.7.309, not released): front end block after the uninstall branch (INST from /etc/nv-egpu-buddy/version; complete = privileged helper + egpu-gamemode-detach unless track nv-gpu-buddy = the plugin's helpers_present; lists system/plugin/desktop app; 4 dialogs; EGPU_REINSTALL_OK=1 skips). get-egpu-buddy.sh: same-version+complete -> says so BEFORE any download, asks repair (default no, sets EGPU_REINSTALL_OK=1); other installed version -> one line, the front end asks. NOTE: get-egpu-buddy.sh is served from master (raw URL), so its part is LIVE with the push; it works with the released 0.7.308 .run (which ignores EGPU_REINSTALL_OK and asks its usual question).
- Stand-in tested (terminal mode): front end 9 cases (not installed, same/complete n and y, helper missing, older, newer, REINSTALL_OK, --uninstall untouched, NV GPU Buddy track); one-liner 5 cases with a fake curl in a pty (not installed, same n / y, older, same+helper missing). NOT tested: zenity dialogs on a real desktop, a real device.
- Found, NOT fixed (pre-existing, outside this task): installer/steamos-egpu-buddy sets VERSION, then sources /etc/os-release, which overwrites VERSION where the OS defines one (Bazzite / Fedora: the banner and "install: ..." log line show the OS version). The new block reads its own THISVER. Ask owner before fixing (Bazzite scenario).
- RELEASED 0.7.309 on 2026-11-23 from 0b57e5c via the GitHub Actions workflow release.yml (owner: "my legion go is offline you have to publish"; the remote session cannot create releases directly). Run took 34 s, success; v0.7.309 with .run, .tar.gz, Decky zip, SHA256SUMS, get-egpu-buddy.sh verified. Still not tested on a device or with zenity.

## 2026-11-22 18:45 — EGPU-TVDSC STOPPED by owner (not fixed). Owner rejects 0.7.308's 4K60 cap: target is 4K@120 through the adapter (owner saw it work before; other testers have it on AMD).
- Adapter = UGREEN DP1.4->HDMI2.1 8K60/4K120 = Chrontel CH7218 (SINK-OUI 0x2B02F0 "CH7218"); TV LG OLED77B3 (EDID: DSC1.2, 4 slices max, FRL 12G4L). CH7218 hides it is a PCON (DPCD 0x005 no port, 0x080 type DP; AMD RFC quirk series 2026-06 "quirk malformed CH7218 PCON topology" + Tomasz Pakula VRR series adds CH7218 ID for UGREEN 85564). NVIDIA: no PCON path (bPConConnected needs PCON source-control caps) -> plain DP sink, DSC decompression in CH7218.
- nvidia_modeset debug=1 (runtime 0644) logs DP lib. Measured: DSC SINGLE, 4 slices x960, slice h 2160, PPS bpp 12.0 (eff 193/16), 10bpc, block pred on; link trains 4x HBR2 (5.4) though planned 8.1 (NVIDIA trains lowest config; AMD max). CH7218 DSC caps (0x60..): 03 21 00 07 3b 04 01 c0 00 07 0e 71 08 01 00 00 (decomp+passthrough, max bpp 12.0, slices<=8).
- ALL garbled at real 4K119.88: driver 620.73.04/620.70.06, HDR off, cecd off, dp_cec=0, old gamescope 3.16, desktop KWin, 8bpc, block pred off, slice h 108, 10bpp; 8 slices invalid (falls to 60). Patches tried (lab): 190 slice cap, 191 no-DSC+420 (adapter lacks VSC SDP -> 4K>60 dropped), 192 PCON passthrough (never triggered: not PCON path). Untested: force max link (195 egpu_dp_max_link) - TV then stopped being detected (adapter HPD gone even after re-attach and egpu_dp_max_link=0).
- NOW on owner LG2: Driver Lab build 620.70.06-100 with patch 195 (diag prints + runtime egpu_dsc_*/egpu_dp_max_link, all 0 = stock behaviour); ask before switching back to normal (driver switch). CEC held off (/run/nvegpu/cec-hold, cecd stopped): CH7218 kept turning the TV off every few seconds (stopped when unplugged). TV currently not detected on any eGPU port. Steam logged out once from many GM restarts (owner re-signed in). Deployed shim = repo (0.7.308, TV auto 4K60). Snapshots #128-167 (auto pacman, Jul-Nov 9) deleted with owner OK.
- Next ideas: CH7218 PCON quirk for NVIDIA (classify as PCON: FRL source control + caps like AMD quirk), force max link rate test once TV detected again; find what made the adapter send CEC standby.

## 2026-11-22 — EGPU-TVDSC: LG TV behind DP-to-HDMI CEC adapter garbled in Game Mode at 4K>60 | 0.7.308 RELEASED
- Owner: TV (DP-8, LG 2023 via CEC adapter) scrambled columns in Game Mode. Tested one at a time: driver 620.70.06 vs 620.73.04 (both garbled), HDR off, cecd off, nvidia_drm dp_cec=0 (all garbled), 4K@60 clean, 4K@100 garbled -> any mode needing DSC through the adapter. Ultrawide 5120x1440@144 (1306 MHz, native DP DSC) clean.
- Fix: nv-egpu-gamescope-session dp_to_hdmi() (DP connector + EDID HDMI VSDB 03 0c 00) -> automatic pick capped at 864 MHz pixel clock; per-screen pick still wins. sysfs edid reports size 0: no -s test.
- Also today: 0.7.307 hotfix (0.7.306 RADEON_ICDS line ended the session under set -e on CachyOS). Owner on 620.70.06 again (beta reverted mid-diagnosis; owner said not to switch drivers - do not switch without asking). Desktop KWin has TV at 2560x1440@120.


## 2026-11-20 — EGPU-LABBETA: Driver Lab beta installable from Setup ("Try beta driver") | on master + deployed on owner LG2 (not released, real switch NOT run) | Claude on-device session 8fc08078 | NVIDIA installs (opt-out watch; beta switch only on user action)
- egpu-driver-lab: grade A + built -> make_recipe(): copy of the newest recipe (620) with the ported patches (one per port commit; API-drift "post" changes fail closed), pkgver, sha256 of patches, NVIDIA's published .sha256sum for the kernel-module source (checked against the lab's copy) and the .run (sha256 arrays next to Arch's sha512, SKIP for the rest), SteamOS image folder /home/.egpu-buddy-<ver>. Written to ~/.local/state/egpu-buddy/driver-recipes/nvidia-open-egpu-<ver> (+ LAB-RECIPE.json); only the newest kept.
- Watch re-checks a version when the patch set / rules changed since its grade (history "rules" id) or grade A without a recipe (620.73.04 had been graded C under the old rules and was never re-checked).
- egpu-driver-trial start-beta: copies the recipe to root-owned /var/lib/nvegpu/driver-beta/<name>, same Safe Detach / build / attach / health / automatic return; kept -> driver-dir holds that absolute folder. revert from a beta -> recorded olddir (else 620). pick() takes absolute old dirs. start-lab refused on a beta. driver-dir readers (install.sh drvdir(), prebuild, post-upgrade, plugin) accept an absolute folder; prebuild no longer skips 620-only installs (/home/.egpu-buddy-* check). Uninstall removes /home/.egpu-buddy-<ver>.
- Plugin Setup: "Try beta driver X" (confirm, destructive) when a recipe newer than main exists; on a beta: text + "Switch to driver 620" is the way back (the Return button hidden).
- 2026-11-21 real run on owner LG2 (Game Mode, ultrawide): start-beta 620.70.06 -> 620.73.04 kept in ~6 min, attach rc=0, nvidia-smi 620.73.04, no Xid, Game Mode stayed on the eGPU display. First attempt refused: /home 2.9 GB free (< 6 GB); freed by clearing non-NVIDIA pacman cache + my scratch + old driver-build cache.
- Verified: recipe makepkg -o -> every sha256 Passed, all 10 patches apply without fuzz; userspace recipes accepted by makepkg (fake .run fails only its own checksum); real watch on owner LG2 22:33: 620.73.04 class A, built, recipe written; deployed backend reports beta_ready 620.73.04. NOT run: an actual start-beta switch (needs Game Mode + Safe Detach: owner's call). Backups of replaced live files: scratchpad deploy-bak.

## 2026-11-20 — EGPU-BUILDLOCK + 620 for new installs + lab watch default (issue #10 / report P2LCBQ, Czeladnik) | on master (not released) | Claude on-device session 8fc08078 | every SteamOS NVIDIA install (builds, switch); new NVIDIA installs (620); NVIDIA installs (lab watch)
- P2LCBQ (Legion Go S, SteamOS 3.9.5, AOOSTAR AG02 + RTX 4060, 610): switch to 620 failed "Mount point /run/systemd/nspawn/buildroot/unix-export exists already" while EGPU Buddy's gamescope rebuild (after a SteamOS update) ran in /home/.egpu-buddy/buildroot; prebuild failed 3x "buildroot is currently busy" just before. Revert OK, but attach gave up 9 s before the GPU came back (dark screen).
- Fix: one build at a time (flock /run/egpu-buddy-build.lock, from step 0 in the 610/615/620 sysext scripts, whole gamescope build-steamos.sh; waits up to 2 h; stale /run/systemd/nspawn/buildroot cleared when no nspawn runs). Driver switch waits for the lock BEFORE Safe Detach. After a revert, attach retries for 60 s, else tells the user to replug. Lock pattern stand-in tested (wait / timeout).
- New NVIDIA installs (no driver-dir, no 610 sysext/dkms) write driver-dir = nvidia-open-egpu-620 (owner: "make 620 main"). Existing 610/615 machines keep the switch offer.
- Driver Lab release watch on by default for NVIDIA installs (plugin start; respects an explicit off), first check started at once. Owner asked for it (overrides the opt-in default).
- Driver Lab: NVIDIA 620.73.04 is out. Installed rules: class C (180 DP-CEC blocked on nvidia-drm-connector.h: 620.73.04 moved hdcp_topology_blob next to our fields). New intent rule r180_connector_fields -> class A: 9 exact + 180 by rule, lifecycle audit clean, all 5 modules built against 7.3.3-1-cachyos (owner LG2). Still NOT installable from the plugin (needs a generated recipe).
- Dock not recognised sometimes (P2LCBQ): USB4 link flapped ~80 s for 6 min, attach's DPC clear + reauth brought it up; not an EGPU Buddy bug.

## 2026-11-19 — EGPU-DETACHICD: no game starts after Safe Detach in Game Mode (report 67QADW, ming) | fixed on master (not released) | Claude on-device session 8fc08078 | every SteamOS / Bazzite install (Safe Detach Game Mode session, ROG Ally wedged-NVIDIA path, handheld passthrough); Arch/CachyOS unchanged
- Legion Go S, SteamOS 3.11, AMD RX 9070 XT eGPU, 0.7.305. Detach-mode session exported VK_DRIVER_FILES=/usr/share/vulkan/icd.d/radeon_icd.json; SteamOS ships only radeon_icd.x86_64.json + .i686.json -> pressure-vessel "Failed to load Vulkan ICD #0", D3D11/D3D12CreateDevice failed for every launch.
- Same bug was fixed for cable yanks in egpu-surprise-recover (a09c5e1, Sep 20) but not in nv-egpu-gamescope-session. Fix: RADEON_ICDS = the radeon_icd files on disk (x86_64, plain, i686), used by all three pins. Stand-in tested (SteamOS / CachyOS / none layouts). Workaround until released: restart Game Mode after Safe Detach.

## 2026-11-19 — EGPU-CECSLEEP: TV/monitor puts the device to sleep over CEC despite KDE "block sleep" | done on master (not released) | Claude on-device session 8fc08078 | every install running cecd (new toggle, off by default)
- Owner LG2 08:47: logind "suspend requested from client cecd"; cecd config 99-steamos-manager.toml (Steam Game Mode CEC settings) has allow_standby = true; KDE/EGPU Buddy keep-awake inhibitors are idle-only or PowerDevil-level, cecd calls logind Suspend directly.
- Fix: CEC advanced toggle "Don't let the TV put the device to sleep" (no_tv_sleep) adds allow_standby = false to zz-egpu-buddy.toml (sorts after steamos-manager's file). Owner approved ("ok fix that").
- Verified on owner LG2: tvset no_tv_sleep on/off/on rewrote zz-egpu-buddy.toml correctly, cecd reloaded, D-Bus Config1.AllowStandby = false. Left ON for the owner. Not yet checked: that Steam does not set AllowStandby back over D-Bus at the next Game Mode start. Uninstall now removes zz-egpu-buddy.toml (it never did).

## 2026-11-18 — EGPU-STUCKLOGO: games never leave Steam's logo in Game Mode on the eGPU | done (0.7.305) | Claude on-device session 8fc08078 | every NVIDIA install with the Steam menu fix on
- ROOT CAUSE (proven on owner LG2): Steam passes its LD_PRELOAD (libegpu-steam-ui.so first) to game launches and appends gameoverlayrenderer.so. ANY dlsym interposer placed ahead of the overlay (even a 4-line pass-through) breaks the overlay's close()/read() hooks: the first $(...) in SLR4 _v2-entry-point waits forever on a pipe whose write end the shell itself still holds (gdb: command_substitute -> read in gameoverlayrenderer.so). Proton never starts. Repro: LD_PRELOAD="libegpu-steam-ui.so:gameoverlayrenderer.so" sh -c 'x=$(echo hi)' hangs; either alone or overlay first = ok. NOT the STEAM_RUNTIME_STEAMRT override, NOT the settings loader, NOT the driver.
- FIX 0.7.305: egpu-steam-ui.c constructor drops its own entry from LD_PRELOAD when SteamAppId/SteamGameId is set (Steam client + webhelper have neither: menu fix keeps working). Verified live: menu fix active, game chain LD_PRELOAD without our lib, Proton + Cyberpunk2077.exe ran; another game ran fine. Also: egpu-steam-ui-fix off writes ~/.config/egpu-buddy/steam-ui-fix.off and the plugin stops offering "Turn on and restart" (it re-enabled the fix twice during the A/B); on removes it; uninstall removes it.
- Separate, open: Cyberpunk (patch 2.5, DLSS Transformer + DLSS MFG x3 + Reflex) on owner LG2 driver 620: Xid 109 CTX SWITCH TIMEOUT (GameThread) 30 s into the intro, Xid 31 MMU fault at exit, then Steam webhelper GPU process spun at 93% and froze the UI (recovered with egpu-gamemode-switch). Other games fine on 620 (owner). DLSSFrameGen set false in UserSettings.json (backup .bak-before-fg-off-20261118); result of that test pending.
- Owner 2026-11-18: launching a game in Game Mode on his own Legion Go 2 gives the same never-ending Steam logo SilverplayerX reports. So it is not his mods and not Ally-specific. Live diagnosis belongs to the on-device session (remote session cannot see the machine).
- Evidence so far (SilverplayerX report 7UJ5MF, 0.7.303): launch stalls inside Steam's runtime container start-up, Proton never starts; stuck process "steam-runtime-launch-client --alongside-steam --forward-fd=155 -- /home/<user>/.local/lib/nv-egpu-budd..." (cut at 100 chars) = a program under OUR folder. Steam runs with STEAM_RUNTIME_STEAMRT=~/.local/lib/nv-egpu-buddy/steam-ui-fix/rt (Steam menu fix, egpu-steam-ui-fix prepare(): symlink farm of steamrt64/pv-runtime/steam-runtime-steamrt + our _v2-entry-point wrapper), EGPU_TFP=1, LD_PRELOAD=libegpu-steam-ui.so:libegpu-nvt.so. Menu fix went to every NVIDIA install in 0.7.288 (2026-11-16); games worked on the eGPU on 11-05. Handheld route (no menu fix env) works for him. UNPROVEN that the menu fix is the cause.
- Do on the device, in this order (read-only first): (1) while a launch is stuck: full process tree + full cmdlines + environ of every process with SteamAppId (ps -ef --forest; /proc/PID/cmdline), which file under ~/.local/lib/nv-egpu-buddy the launch runs, and what it waits on (cat /proc/PID/stack / wchan, strace -f -p on the launch-client only if needed); ~/.local/share/Steam/logs/console_log.txt, compat_log.txt, gameprocess_log.txt; ~/.local/state/nv-egpu-buddy/steam-ui-fix.log. (2) A/B: egpu-steam-ui-fix off -> restart Game Mode -> same game. If it starts, the STEAM_RUNTIME_STEAMRT override breaks game launches (Steam's SteamRT3 client launches games "alongside steam" through that runtime path); candidate fix: keep the LD_PRELOAD route (EGPU_TFP=1 + pl/$LIB lib, which is what SteamRT3 needs anyway) and stop exporting STEAM_RUNTIME_STEAMRT when the client is SteamRT3, or make our rt/_v2-entry-point transparent for non-webhelper commands. (3) If it still sticks with the menu fix off: A/B the NVIDIA settings loader (egpu-nvidia-tweaks off), then driver 620 vs 615.
- Owner approval on record: "ok release that" (0.7.304). A fix for this is a new change: owner decides scope (it would touch every NVIDIA install, since the menu fix does).

## 2026-11-18 — Mod Maniac diagnostic help (Extras toggle) | done: released 0.7.305, HARDWARE-TESTED on owner LG2 (Decky 3.3.1) | unclaimed | every install (opt-in, off by default)
- 2026-11-18 18:08 on-device (Claude 8fc08078): toggle ON in real Game Mode -> loader.json disabled_plugins = the 8 others, record written, Decky came back with only EGPU Buddy ("8 plugins are disabled"); OFF -> disabled_plugins [] , record removed, loader.json content identical to before, all 9 plugins loaded again. Screenshots sent to owner. Note: the stale Driver Lab message from 11-13 ("Return to the previous driver requested. The previous driver 620.70.06 is back.") still shows in Setup above the driver buttons (state=reverted in /var/lib/nvegpu/driver-trial); cosmetic, not fixed.
- Owner request 2026-11-18: toggle in the plugin's Extras panel "Mod Maniac diagnostic help": disables all other Decky plugins for testing, recommendations for detected mods and compatibility layers. Design: Decky's own loader.json "disabled_plugins" (decky-loader utilities.disable_plugin); helper egpu-mod-maniac on|off stops Decky, edits the list, starts Decky; records only what IT disabled (/var/lib/nvegpu/mod-maniac.json) and restores exactly those; uninstall restores. Files: system/usr/local/sbin/egpu-mod-maniac (new), main.py (_mod_maniac, get/set_mod_maniac, report section), index.tsx (Extras toggle + advice), uninstall.sh (restore, not on --verify), RELEASE-NOTES.md (in 0.7.304).
- Built + pushed to master in 0.7.304 (NOT released). Stand-in tested: helper on/off/again/status, pre-disabled plugin kept off, plugin added meanwhile untouched, owner+mode of loader.json kept, Decky started again when the write fails; advice from a fake home (plugins by kind, non-Steam Proton builds + default tool, mod launch options, steam-launcher LD_PRELOAD drop-in, replaced gamescope-session). Plugin builds (rollup).
- NOT tested: real Decky (does 3.3.1 honour disabled_plugins at start exactly as decky-loader main does: utilities.disable_plugin / loader.import_plugin), the toggle click in Game Mode, Bazzite job runner path. Refused while a game/install/detach/driver change runs. NV GPU Buddy sees the toggle too (same app); no "NV GPU Buddy:" release-note line added.
- Follow-up (owner: mods already loaded via launch command are trickier; playful toggle; preview): advice now names games with mod launch commands (localconfig.vdf by app name, shortcuts.vdf non-Steam games) and "Still loaded right now" (other LD_PRELOAD libs in the running Steam, running games started with mod markers) -> close game + restart Game Mode. Launch options are NOT edited (Steam rewrites those files; advice only). "Silver Player rank" Extras toggle (addon "silver"): count + rank (Stock/Tinkerer/Mod Maniac/Silver Player >=16), cosmetic. Stand-in tested; owner was shown a mock-up preview (not a device screenshot).
- Next: owner releases 0.7.304 (./release-local.sh), tries the toggle once on the LG2, then SilverplayerX uses it.

## 2026-11-18 — SilverplayerX 0.7.303 reports R3ZRC5 + 7UJ5MF | waiting-user (release) + waiting-tester | unclaimed | ROG Ally / XG Mobile
- Owner relayed: eGPU Game Mode game (Proton 11) stuck on logo; desktop showed both screens ~2 min then TV only; desktop Safe Detach ok, reattach "not working"; XG Mobile fans loud at attach (not while gaming).
- Findings: (a) stuck launches never get past Steam's runtime container; launch process 30521 steam-runtime-launch-client --alongside-steam runs a program under ~/.local/lib/nv-egpu-buddy (cut at 100 chars). Steam menu fix is ON and active (STEAM_RUNTIME_STEAMRT=steam-ui-fix/rt). Games broke on eGPU only after the menu fix shipped (0.7.287/288, 11-16); handheld route (no menu fix) works. UNPROVEN: ask tester to turn the menu fix off and relaunch. (b) reattach: desktop Safe Detach could not unload nvidia_drm (=2, fbdev nvidia-drmdrmfb + 2 dma-bufs, no process) -> forced removal -> 0.7.303 stale-driver guard kept desktop on handheld (working as designed; reboot needed). (c) two screens: NVIDIA-only relogin logout took 90 s (08:44:42 -> 08:46:13). (d) fans: /var/lib/nvegpu/xgm.json empty since reinstall -> restore sends nothing, dock never gets handshake/host-active E4 02.
- 0.7.304 COMMITTED + PUSHED to master (dec828d), NOT RELEASED: remote session has no gh login and Actions minutes are being saved. Next: owner runs ./release-local.sh on the LG2 (master == origin/master, clean tree).
  egpu-xgm restore always sends the fan mode (auto = D1 02 when none saved; stand-in tested: empty/quiet/lights-only). Report: "Game launch running now" = every process with SteamAppId/SteamGameId, full cmdline (700) + STEAM_RUNTIME_STEAMRT/PRESSURE_VESSEL_RUNTIME/LD_PRELOAD (stand-in tested). Not hardware-tested.
- Waiting tester: (1) Steam menu fix OFF -> restart Game Mode -> launch the same game on the eGPU (decides whether STEAM_RUNTIME_STEAMRT override breaks game launches on his older Steam client); report while stuck if it still sticks. (2) after desktop Safe Detach: reboot before reattach (stale-driver guard), or detach from Game Mode. (3) fans after 0.7.304.
- 2026-11-18 owner: tester asked GitHub Copilot, which blamed gamescope crashes. Reports 7UJ5MF/R3ZRC5: only crash = Valve /usr/bin/gamescope SIGABRT at 08:41:33 = our handheld->eGPU session restart (recovered); our GBM gamescope (follow-built 2026-11-16 21:18) runs, every verify "picture fix is running". Gamescope is NOT shown to be the cause; menu fix remains the lead. Report redaction masked gamescope versions as x.x.x.x: fixed in 0.7.304 (report only, every machine).
- 2026-11-18 owner: "he never needed a reboot to unplug/reconnect before" -> the stuck driver after desktop detach is a REGRESSION, the 0.7.303 guard only hides it. R3ZRC5 kernel log: removal with "non-zero usage count (1)"; 2 dma-bufs alive with no process and no attachment (70.8 MB = 4096x2160 16-bit scanout + 256x256 cursor = KWin's scanout buffers); reattach: driver auto-binds at 2.5GT/s x1 before our pin (Xid 56, KAPI device alloc fails), then our unbind+FLR+bind SUCCEEDS (8GT/s x4, nvidia-drm minor 2, fb1, NVML fine) and only the guard keeps the desktop off it. Cause of the leak UNKNOWN (suspects: change to 4096x2160/HDR desktop mode, driver 620 port, session processes surviving logout: logout took 90 s). 0.7.304 logs DRM debugfs clients/framebuffers + session scope processes into gm-dmabuf.log (Ally desktop detach only, read-only). Next: his report after one desktop Safe Detach on 0.7.304; then fix the leak, and consider letting the attach through when the re-init is verified healthy.
- Open, not started: desktop Safe Detach cannot unload nvidia_drm on his Ally (fbdev nvidia-drmdrmfb + 2 orphan dma-bufs, no process); NVIDIA-only relogin logout took 90 s.

## 2026-11-17 15:00 — 0.7.303 RELEASED. SilverplayerX (6X52AT, JDJSSS): removing Jedi-ReFrameShade4All fixed handheld Game Mode games. eGPU Game Mode games still stuck: launch reaches SLR4 _v2-entry-point (VK pinned to nvidia, nvt loader loaded) but Proton never starts; no game output captured (session log was 80 lines of GBM cursor spam) -> 0.7.303 report adds filtered Steam/game output + previous boot desktop log (Ally only). Desktop black screens: desktop Safe Detach forced removal left nvidia loaded -> replug attached on stale driver (card2, 2.5GT/s) -> NVIDIA-only relogin -> both black. 0.7.303 guard: marker /run/nvegpu/stale-nvidia-driver -> no relogin + restart notice (Ally only; stand-in tested). Compat tool for his shortcut: "Proton-CachyOS Latest" (Jedi fsr4lite tool still registered).
## 2026-11-17 14:05 — 0.7.300 RELEASED: driver 620 = main, 615 = fallback (switch offered once on 615/610 via /var/lib/nvegpu/driver-switch-620; failure -> driver before; revert from 620 -> recorded olddir else 615); start-beta removed. Driver Lab watch daily (still opt-in); newest checked release > 620 shown as "Beta" text in Setup, NOT installable yet (needs generated recipe: ported patch + PKGBUILD/userspace pkgver+sha + own sysext BASE; nothing newer than 620.70.06 exists today). Trial picks stand-in tested; no real switch run. Bazzite (no driver-dir) still sees the switch button as before; trial there fails harmlessly.
## 2026-11-17 — SilverplayerX: 0.7.299 fixed kernel params (active, report JWHU7N). New issue: Game Mode on eGPU, every game (all non-Steam shortcuts) exits after 30-70 s and never opens /dev/nvidia0; desktop games ran on the AMD iGPU (eGPU detached). Suspects unproven: OptiScaler plugins (Decky OptiScaler, Jedi-ReFrameShade4All). Asked for a report taken WHILE a game runs in Game Mode on the eGPU + one real Steam game with OptiScaler off.
## 2026-11-16 — SilverplayerX UNBOOTABLE after plugin "uninstall + reinstall system integration" (after channel switch 3.10 preview -> 3.9.6 beta); on SteamOS recovery media. Cause UNPROVEN (no log): suspects = GRUB rebuild (both uninstall+install ran grub-mkconfig in place) or freshly rebuilt driver hanging with eGPU attached at boot. Advised: boot with XG Mobile unplugged, keyboard+Enter, then recovery "Reinstall SteamOS" (not Re-image). 0.7.294 RELEASED: SteamOS GRUB rebuilt aside, swapped in only with an entry whose kernel exists, backup .bak-egpu-buddy (install + uninstall); stand-in tested. Valve update-grub = grub-mkconfig to tmp + mv /efi/EFI/steamos/grub.cfg (same tool).

## 2026-11-16 03:45 — 0.7.293 RELEASED: menu fix checks Steam "enable_gpu_accelerated_webviews" (config.vdf + userdata localconfig.vdf); status gpu_webviews; env (Game Mode start, Steam not running, fix on) sets it to 1; plugin shows it at the toggle. Stand-in tested. Not proven that this is SilverplayerX's cause.

## 2026-11-16 03:40 — 0.7.292 RELEASED (menu fix diagnostics). SilverplayerX report 2ZN63K: now SteamOS 3.9.6 BETA, 0.7.290, report taken on handheld GPU (no eGPU). Menu fix log: only "active pid" lines, never DRI3/GPU path/imported (owner LG2 shows full chain) -> Steam never uses GLX TFP for him: suspect Steam UI on software rendering (after webhelper crashes) or never asks. 0.7.292 logs "Steam asked"/"first window pixmap" + report shows webhelper_gpu featureStatus + flags. Need his report WITH eGPU attached while black bar shows.

## 2026-11-16 03:16 — 0.7.291 RELEASED: plugin "Send full report to phone" (share_report: ThreadingHTTPServer on LAN IP, random token, 1 file, 10 min, replaced on re-share) + report "Switch to Desktop trail" (journal, this + previous boot). Backend tested on this machine (download ok, wrong token 404, old link refused; trail shows the 02:58 switch chain). Button not clicked in real Game Mode yet.

## 2026-11-16 03:00 — 0.7.290 RELEASED. VERIFIED on owner LG2 (CachyOS, SteamRT3 client) in real Game Mode driven via xdotool+gamescopectl: menu fix active, main menu over blurred home (no black bar); Power > Switch to Desktop > Confirm -> Plasma on eGPU in 6 s; no menu-fix env leak into desktop. SilverplayerX (report MRTU3A, 0.7.288) runs the OLDER Steam client (webhelper via our _v2-entry-point) -> his black bar is NOT the SteamRT3 cause; 0.7.288 gave him 2 copies (fixed 0.7.290). His desktop switch: after 12:16 no zzt-holo-temp-login written = Steam never reached the switch; undiagnosed. Need his 0.7.289+ report (menu fix log section).

## 2026-11-16 02:50 — 0.7.289 RELEASED (report: Steam menu fix section). SilverplayerX on 0.7.287/288: black bar still there + cannot Switch to Desktop even without eGPU (moved to SteamOS beta). Undiagnosed: asked him to turn menu fix off (tells if 287/288 caused the desktop issue) and send a report right after a failed switch. 0.7.289 published new names only (no SteamOS-EGPU-Buddy-*).

## 2026-11-16 02:20 — 0.7.287 (Ally) + 0.7.288 (all NVIDIA) RELEASED: Big Art menu fix via LD_PRELOAD (egpu-steam-ui-fix env prints EGPU_TFP=1 + LD_PRELOAD=pl/$LIB lib:caller, 32-bit stub). Owner LG2 updated; NOT yet proven in a real Game Mode start: next Game Mode start, check ~/.local/state/nv-egpu-buddy/steam-ui-fix.log for "active pid". Waiting on SilverplayerX.

## 2026-11-16 — 0.7.286 RELEASED (gamescope follow: worked on SilverplayerX Ally, 3.17.0-17 built 11-15 10:24). Black bars remained: Steam SteamRT3 client (~Nov 10) launches webhelper directly in its container, no steamwebhelper_sniper_wrap.sh, so the STEAM_RUNTIME_STEAMRT hook is dead EVERYWHERE (owner LG2 log last active Nov 11). 0.7.287 committed (b581bfe, NOT released, awaits owner OK): Ally/XG gate puts libegpu-steam-ui.so + EGPU_TFP=1 into zzzz steam-launcher drop-in. dlsym passthrough is a tail jmp (RTLD_NEXT safe, tested). Ask owner: widen to all SteamOS/CachyOS NVIDIA (needs non-drop-in route), add steam-ui-fix.log tail to report.
# Shared task ledger

Checkpoint: 2026-11-10, Asia/Tokyo. Source: checked-out code, Claude transcript, read-only tmux capture, and durable local Claude memory. Owner `unclaimed` means no agent is currently editing that task. Waiting tasks are retained, not silently abandoned. Product changes require their own claim and scope review.

## 2026-11-15 — UNRELEASED on master: SteamOS NVIDIA follows SteamOS's gamescope (egpu-gamescope-repair SO=1 reuses CachyOS logic; build-steamos.sh <user> <ver> <prefix> runs build-system.sh in the build root) + plugin banner while carrying over + update note. Report Q9TFFH (SilverplayerX, SteamOS 3.10 preview, gamescope 3.17.0 vs our pinned 3.16.25). VERIFIED end to end on a real SteamOS 3.10 build root from Valve's repos (/mnt/7c84.../egpu-steamos-test, stub steamos-readonly/pacman -Q): detect -> build 3.17.0+our 17 commits -> link swap -> 0 missing libs in SteamOS root -> --needed clean; banner file appears/clears. Next: release 0.7.286 on owner OK; follow-up idea: build gamescope ahead of a staged SteamOS update (like the driver prebuild); report gaps: session trail of last 3 boots, menu-fix active status.

## 2026-11-14 08:40 — 0.7.285 RELEASED (local, no Actions): Perf Lab real-game fix + CPU-limit cause (TDP vs full clock, FPS cost). Measured: Legion Go 2 Z2E hits 35/35 W (its max SPL) at all-core load, cores ~75% of top clock = Cyberpunk CPU limit cause. cecd left running after a Game Mode switch suspended the desktop (allow_standby + DP-8 standby); strata stopped (owner: only when a harness starts it). GitHub Actions storage 100% = 17 old ios-ipa artifacts (1.27 GB) in Bali-Villa-Checker-Flutter repo, not EGPU Buddy; delete awaits owner OK.

## EGPU-001 — Release AMD/Titan Ridge CEC fix | done | Claude session 43bbea5e

- Owner approved ("yes" / "release it", 2026-11-10). Released 0.7.251: commit 6912dbb on origin/master (verified), release workflow run 42738108610 succeeded, tag v0.7.251 with 5 assets.
- Validation: bash -n + stand-in sysfs test (cec bus layout). Not hardware-tested; see EGPU-002.

## EGPU-002 — Ming Safe Detach hardware confirmation | done (tester confirmed fixed, report 2PWZYH on 0.7.252) | unclaimed

- Legion Go S, RX 9070 XT, Trebleet Titan Ridge. Latest report BS5BEC on 0.7.250 still crashed. Trace from 22HUT6 reaches DP-CEC teardown and AUX NULL dereference; prior fixes never discovered the adapter. The causal fix remains a hardware-unconfirmed hypothesis, not a proven resolution.
- 0.7.251 released; owner given the Discord message for Ming.
- Tester evidence (2026-11-10, via owner): with cec-mote UNINSTALLED the crash still happened; detach worked once the CEC-capable DP->HDMI adapter was unplugged. Confirms DP-CEC adapter as the trigger, independent of cec-mote (SteamOS's own CEC service / cec-wake may configure it). Open risk: if a CEC service reconfigures the adapter between our clear and the unbind, the crash could remain; the 'released (rc N)' line will show.
- Next: on Ming's report, check egpu-generic.log for "CEC cecN on ..." / "CEC cecN released (rc N)" / "no CEC adapter registered" lines, then the kmsg trace.
- (old) Next after release: provide a short message asking Ming to update, try Safe Detach once, and send a report either way. Do not send messages externally without an explicit instruction. Inspect all report sections, especially CEC discovery/release lines, `egpu-generic.log`, and detach kernel trace.
- Success requires actual report evidence; publication alone does not close this task.
- Files owned: none.

## EGPU-011 — AMD: "Show Game Mode on handheld" ignored; Desktop eGPU drop | waiting-tester (handheld fix released 0.7.252) | unclaimed | AMD / Intel install

- Report YPJKMT (Ming, 0.7.250, card's own HDMI, no DP-HDMI adapter): Safe Detach WORKED twice (no CEC adapter = no crash; supports EGPU-002 cause). Dock re-links ~20 s after detach and Game Mode auto-returns to the TV (not yet addressed).
- Handheld button: AMD session branch ignored game-screen=eDP-1 (OUTPUT_CONNECTOR=HDMI-A-1 first). Fixed (unreleased, commit after a3feb2d series): handheld route for AMD (gamescope on iGPU via shim NV_EGPU_GAMESCOPE_HANDHELD_GPU, shim unsets MESA_VK_DEVICE_SELECT/DRI_PRIME on AMD install, games pinned to eGPU), egpu-generic stale-move check skips when pick = panel. Shim stand-in tested; session not run on hardware.
- Desktop attach: eGPU fell off the bus (pciehp Link Down, amdgpu device lost) ~17 s after Game Mode->Desktop at 20:07:50, BEFORE Attach was pressed; cause not in the report. Next: targeted logging if owner wants.

## EGPU-012 — Issue #8 Steam menu fix glXDestroyGLXPixmap | done (released) | Claude 43bbea5e | Steam menu fix on (NVIDIA)

- bbauti's patch applied as-is; rebuilt libegpu-steam-ui.so (same toolchain, GLIBC_2.34 like before). Stand-in: preloaded fake steamwebhelper resolves glXDestroyGLXPixmap to our lib (old build: libGLX). Released 0.7.252 (81dd666, run 42742103047), together with EGPU-011 handheld fix (owner OK). Not tested on real hardware; issue not replied to (owner's call).

## EGPU-013 — Desktop app TV->monitor switch left monitor black | waiting-owner-test (released 0.7.253) | unclaimed | NVIDIA reference path

- 2026-11-10 11:48 JST owner machine: desktop app set-screen DP-7 -> egpu-screen only DP-7 = one kscreen-doctor change (DP-7 on 5120x1440@144 HDR + HDMI-A-1 off) -> nvidia-drm "Flip event timeout on head 0" -> monitor black (KWin alive, DDC in-use). Cable replug recovered.
- Fix committed (unreleased): reference path only, enable picked screen first, sleep 4, then disable others. Stand-in tested (fake kscreen-doctor). Not hardware-tested; hypothesis that two commits avoid the timeout.

## EGPU-014 — AMD boot with eGPU: Game Mode restart loop | waiting-tester (released 0.7.253) | unclaimed | AMD / Intel install

- Report 2PWZYH (Ming, 0.7.252): Safe Detach now FIXED (tester confirmed; EGPU-002 effectively resolved). Boot with eGPU: TV on Legion logo, handheld black flashing; gamescope-session restarted every ~9 s, script died right after the rebar log line.
- Cause: AMD branch `gen_outputs="$gen_pref $(... | grep -vx "$gen_pref")"` at top level; picked screen (DP-3) = only eGPU output -> grep exit 1 -> set -e/pipefail ends script. Latent since 9984318 (2026-10-09); exposed once Ming picked the TV. NVIDIA twin lines run inside $(connector_order) (no errexit) - not affected.
- Fix 1214719 (unreleased): `|| true`; also handheld-route card-id read. Stand-in: one/two outputs, eDP pick, no pick all reach OUTPUT_CONNECTOR. Workaround for Ming until released: delete /var/lib/nvegpu/game-screen (or boot without eGPU and pick another screen).

## EGPU-015 — TV extras: TV controls + TV off at Safe Detach | waiting-tester (released 0.7.254) | unclaimed | opt-in, all setups

- Owner approved preview (Desktop "EGPU Buddy preview - TV remote (CEC).png") + LG volume suggestion, 2026-11-10. Cable pull excluded by owner.
- egpu-screen: tvset/tvkey/tvoff/tvremote; CEC via cecd D-Bus (busctl --user as uid 1000) on CecN where /sys/bus/cec/devices/cecN is under the eGPU bdf, SteamOS only; LG via webOS (volume needs CONTROL_AUDIO, requested on pairing; owner's existing pairing already allowed it). Safe Detach hooks (egpu-safe-detach NVIDIA, egpu-generic AMD) guarded by grep '"off_at_detach": true'. Plugin: TV controls tab + 2 Extras toggles. Credits: CREDITS.md.
- Tests: stand-in CEC match/cecd args, toggles off = no routes; LG mute live on owner's TV (toggled and restored during test). CEC not hardware-tested; TV off at detach not run live. Desktop app has no TV controls (not requested).

## EGPU-016 — AMD desktop Safe Detach broken | waiting-tester (released 0.7.254) | unclaimed | AMD / Intel install

- Report KXD7CD (Ming, 0.7.253): app Safe Detach -> sudo -n egpu-generic detach "a password is required" (sudoers had only rebar); Safely Eject shortcut ran NVIDIA egpu-safe-detach-ui -> "NVIDIA eGPU display card is unavailable". Same report: Game Mode detach with CEC released rc 0 + removed = CEC fix confirmed.
- Fix 201710c (unreleased): sudoers + launcher --detach AMD branch (systemd-run --user, notify-send). visudo OK. egpu-generic's desktop (KWin logout) branch not hardware-verified.

## EGPU-015b — desktop app TV parity + TV on/off | done (released 0.7.254) | unclaimed

- Uncommitted working tree: desktop-app server/QML TV card + Overview TV controls; TV on/off (egpu-screen tvkey on|off, plugin row, app buttons). Previews on Desktop updated.

## EGPU-017 — NVIDIA DP-CEC driver patch | released 0.7.255 (opt-in, rebuild on request); waiting for owner's UGREEN adapter test | unclaimed | NVIDIA, all distros

- 7fcc5e6: 180-nvidia-open-dp-cec-over-aux.patch (610 + 615 same file; 620 own copy). Compiles on all three against 7.1.8-cachyos. Off unless nvidia_drm.dp_cec=1. NOT in PKGBUILDs (would rebuild every NVIDIA driver). Untested on hardware.
- 2026-11-10: wired into all PKGBUILDs (pkgrel 610->4, 615/620->2 => every NVIDIA install rebuilds on release), Bazzite stamp includes pkgrel; option nvidia_dp_cec writes /etc/modprobe.d/egpu-buddy-dp-cec.conf (uninstall removes); CEC upgrade (power read via SendReceiveRawMessage, wake-if-off + SetActiveSource on move to TV matched by EDID PA, Switch TV button). Not released, not hardware-tested.
- (old) Next when adapter arrives: add to PKGBUILD source/sha256/prepare of the active driver dir (CachyOS, SteamOS installer and Bazzite build-modules.sh all read that list), a modprobe option toggle, then test /dev/cecN + cecd + Safe Detach/yank.

## EGPU-018 — XR glasses on the desktop like Game Mode | waiting-owner-test (released 0.7.256, untested on hardware) | unclaimed | NVIDIA reference path

- Owner: desktop app glasses pick must work as Game Mode (eGPU renders, glasses only). 0.7.256: env script handheld branch: USB-C pick -> KWIN_DRM_DEVICES=egpu:igpu (NVIDIA EGL), autostart -> egpu-screen only <glasses> (+best mode); app desktop_on egpu/both/handheld, screens carry "desk". Also glasses detection + XR_FRONT picture in app, best mode (highest res then refresh) for handheld USB-C screens.
- Risk: multi-GPU KWin (disabled by default since 2026-07 for desktop sluggishness + eDP console lifeboat) only while glasses picked. First real run must be watched by the owner; recovery = pick monitor (restart eGPU-only) or set-game-screen DP-7 + logout.

## EGPU-003 — egpu-screen CEC discovery path | waiting-user | unclaimed

- `_cec_for` reportedly has the same `/sys/class/cec` bug across all scenarios. Claude told owner but did not change it. No approval to widen the AMD-specific fix was observed.
- Next: when owner chooses this work, verify code and agree applicable scope under `CLAUDE.md`; then stand-in discovery tests. Do not silently bundle into EGPU-001.

## EGPU-004 — LD_PRELOAD in user manager environment | deferred | unclaimed

- Local memory: shim loader environment leaks to user services. Earlier update overwrote a mapped `.so` and caused repeated failover/scale-monitor crashes; those units were restarted and install copy changed to atomic replacement on the reference path.
- Next: read-only investigation if requested/prioritized; establish current state before any environment/service mutation. No live environment changes authorized by this coordination task.

## EGPU-005 — Banner A/B/C choice | waiting-user | unclaimed

- Local memory says previews on Desktop await owner's choice. Next: locate and show existing previews when this work resumes; do not choose or wire a UI change silently. These local previews are not available in a remote checkout.

## EGPU-006 — TV 4K120 mode | deferred | unclaimed

- Last memory says owner's TV runs 2560x1440@120; desired 4K120 not applied. This is stale context, not a current measurement.
- Next: establish current state and user's availability. Do not live-change an active eGPU display or use this coordination work as permission for a mode change.

## EGPU-007 — Outstanding tester checks | waiting-tester | unclaimed

- Bazzite / 1khanfusion: report after Steam sign-out recovery changes through 0.7.243; verify newer evidence before asking for an older release retest. Secure Boot was reported enabled; do not assume driver load failure is fixed.
- longface87: AR-glasses retest noted outstanding after 0.7.240.
- SilverplayerX / XG Mobile: real running-game NVIDIA-settings verification after UI/state fixes; do not interpret off-hardware UI checks as hardware confirmation.
- Next: reconcile new reports against these entries when owner supplies them. No automatic outreach.

## EGPU-008 — NV GPU Buddy real-machine verification | waiting-tester | unclaimed

- Mode released in 0.7.230; live NVIDIA status in 0.7.231. Older memory saying installer/UI are unreleased is superseded.
- Open: Decky rename on an actual desktop/laptop install, and status against a real running game. Handheld reference machine is not a substitute for that mode's tester. No desktop/laptop tester recorded.

## EGPU-009 — Shared agent coordination | done | unclaimed

- Owner request: protect working behavior and prevent either agent from losing unfinished work.
- Implemented shared root instructions, handoff, stable task ledger, history, and Claude startup reference. Runtime files and working services untouched. Remote publication is recorded in git/history; verify it before relying on a fresh remote checkout.
- Limitation: instruction-based coordination requires agents to follow the protocol. No watchdog, auto-resume, agent process control, or hardware automation added.

## EGPU-010 — Reconcile older history without dropping work | ready | unclaimed

- Local source: `/home/deck/.claude/projects/-home-deck/memory/ACTIVE_TASK.md` (about 3,500 lines) plus `MEMORY.md` and referenced memories. Recent open items and the final NV GPU Buddy section were reconciled for this initial ledger; the entire historical backlog has NOT been audited.
- Next: compare older open requests with later commits/releases/reports, promoting only still-open project work into stable entries. Record evidence for superseded/completed items rather than reviving old fixes. Never upload raw home-directory history or private reports into the public repo.
- Remote agents cannot read local-only source files; leave this task open until reconciliation or a reviewed, sanitized project-only archive is available.

## EGPU-018 — Animated repository banner | done | unclaimed | documentation only

- Owner requested replacing the old GitHub banner with the approved 18-second animation.
- Files owned: README.md, docs/assets/gear-playground.gif, AGENT_HANDOFF.md, agent-context/ACTIVE_TASK.md, agent-context/HISTORY.md.
- Validated locally: 960×400, 180 frames, 18 seconds, infinite loop; device labels centered. README uses the new GIF. Publication verification follows the commit; no app or hardware changes.
- Files currently owned: none.

## EGPU-019 touchpad (Claude) — BLOCKED for release (2026-11-10)
Commits fda8530..68b7c4e (local, not pushed). Live test left KWin with a stuck pressed button after the test process was killed
mid three-finger drag; machine restarted. Owner: must never happen again before release. Next: watchdog auto-release of held
drags, release on every exit path, test kills mid-drag in a nested KWin only. Do not push/release until done and owner OKs.
Update: prevention built + proven in isolation (fc69fd3, tests/egpu-touchpad-killtest.py ALL PASS). Next: one short live test with owner, then release on OK.
2nd live test (21:1x): stuck again on a three-finger drag on Firefox's tab bar; KDE kept the press after the touchpad released everything -> KWin/libinput side. Reboot. Drag reverted to first version (fce6b72). Next: reproduce on a separate udev seat with a nested KWin, or press the drag button on a separate virtual mouse. NO live test until proven.

EGPU-019 update: 0c58916 fixed libinput 'double tracking ID' at drag start; owner live test: three-finger drag on Firefox tab bar works, no stuck press. Not pushed/released.

EGPU-019: owner live tests pass: three-finger drag (Firefox tab bar, no stuck), 4-finger up/down + left/right, 5-finger spread/pinch (1798969). KDE window previews show icons only (KWin thumbnails on eGPU setup, not touchpad). Not pushed/released.

EGPU-019 RELEASED 0.7.258 (7c9b22f, run 42818354635, owner OK). Settings UI not previewed before release (owner said release); take real screenshots after update. Game Mode touchpad not live-tested yet. Next: KWin window previews show icons only (EGPU-020).

EGPU-020: KDE previews icons-only = kdeglobals SceneGraphBackend=software, removed (backup kept), applies next login. EGPU-021: desktop app layout (screen-sized window, masonry Extras, 2-col NVIDIA) committed locally, preview sent, awaiting OK.
EGPU-021 RELEASED 0.7.259 (68a5bf8, run 42823604923, owner OK).

- 2026-11-11 0.7.260 RELEASED (19729df, run 42876727688): AMD Titan Ridge Safe Detach recorder held attach lock 120 s -> replug ignored (ming MYFGH4). Open: ming Fire TV goes home on CEC standby (told: turn option off); touchpad dead on Legion Go S (suspect Novatek TDDI touch sleeps with panel off; ming test cmd sent).
- 2026-11-11 touchpad compat check (owner OK): daemon keeps one yes/no 'a touch reached the touchscreen while on' (/run/egpu-touchpad-reached, mtime = on time; also in the 'touchpad off' log line); report section 'Handheld screen as touchpad'. Owner OK'd for touchscreens that sleep with the panel off (pending ming/SilverplayerX data): panel on at zero brightness instead of off, ONLY on that hardware; LCD devices need a disclaimer (backlight glows), OLED fine.

- 2026-11-11: RELEASED 0.7.261 (touch-reached + touchscreen/panel state in report), 0.7.262 (Keep awake pauses without eGPU instead of switching off), 0.7.263 (2f19e4d, run 42925346645): Game Mode screen touchpad via in-process libinput -> virtual mouse (own udev seat), tap fix, slow-motion floor; "Keep the screen on for touch" (Game Mode only, fbdev picture ~3% backlight, art in /usr/local/share/egpu-buddy/touchpad-*.gray.gz); Legion Go 2 controller touchpad in Game Mode (egpu-legion-pad.service, reads hidraw 1.2 bytes 26/28; Steam gets the pad via IP deck-uhid 28de:12fb but emits no mouse in Game Mode). Untested on Legion Go S / Ally X: picture size/orientation, touch-with-panel-off. gamescope ignores MOUSE_DPI (raw counts = px).
- 2026-11-11: RELEASED 0.7.264 (79191e6, run 42933110549): keep-screen picture on the desktop too (with eGPU KWIN_DRM_DEVICES=card0 leaves the iGPU free; fbdev + debugfs trigger_hotplug if unblank alone does not light it), desktop-gesture picture variant, backlight restore floored at 10%, desktop-app toggles. NOT built: no-eGPU XR desktop (KWin owns the iGPU) = needs DisplayID primary-use VR flag (byte 259 + section checksum; amdgpu reads override only on status=on; reset via printf reset) + wp_drm_lease client; Game Mode no-eGPU impossible (gamescope has no leasing).
- 2026-11-11: RELEASED 0.7.265 (d54f596, run 42941431919): ROG Ally/XG desktop glasses passthrough (env script handheld branch + egpu-screen watcher pick/best now also for Ally when the pick is on the Ally USB-C; Wayland + NVIDIA on bus only; report 4D5H3B had "leaving KWin default"); touchpad picture via KWin DRM lease without eGPU (tested with private KWin: LIBSEAT_BACKEND=noop KWIN_DRM_DEVICES=card1 + DBUS addr, started as deck not runuser). Untested on real Ally+glasses. Ask SilverplayerX: log out/in with glasses picked + report.
- 2026-11-11: RELEASED 0.7.266: AMD Game Mode->Desktop routes desktop to eGPU screen (env AMD branch + egpu-screen _amd_pick), tvoff uses CEC without cec_remote, install try-restarts egpu-touchpad/legion-pad. Ming (LUJVV7) asked: cec-mote sleep standby turns Fire TV off or home? + keep-screen touch test.
- 2026-11-11 14:10: REBOOT for update test: CEC driver rebuilt (dp_cec param present), pacman -Syu done (disk was full: freed 4G), gamescope guard built 3.17.0 into ~/.local/gamescope-gbm (usr -> gamescope-egpu-3.17.0, usr.previous = old). After reboot check: nvidia_drm dp_cec loaded + /dev/cec*, TV on card0-DP-8 via DP-HDMI adapter, Game Mode on panel (picked DP-2, glasses unplugged), touchpad off while panel lit, new gamescope used on eGPU screen. Unreleased commits since 0.7.266 -> release 0.7.267 after checks.
- 2026-11-11 14:15: POST-REBOOT CHECKS PASSED: nvidia_drm dp_cec=Y, /dev/cec0 on the eGPU (03:00.0), TV on card0-DP-8 seen, Game Mode on ultrawide DP-7 5120x1440@144 (glasses unplugged -> pick fell through to DP-7, correct), panel off + touchpad on, gamescope = ~/.local/gamescope-egpu-3.17.0. Notes: (1) first boot 14:07:04 reset 1 s after nvidia probe, no pstore/oops, journal mid-flush -> cause unknown, 2nd boot clean; (2) new on NVIDIA scanout: "CreateScanoutBuffer: GBM allocation failed for 24x24/32x32 ARGB" = cursor images, harmless (falls back to Vulkan allocation), log noise only. NEXT: owner OK -> release 0.7.267.
- 2026-11-11 14:30: Keep-screen bug after reboot: picture flashed 0.5 s then dark (touchpad still worked). Race: session panel-off (14:08:13) checked /run/egpu-touchpad-picture before it existed, touchpad lit picture, panel-off wrote brightness 0 at 14:08:15.5. Fixed (commit above): egpu-panel re-checks before backlight + in crtc_off; touchpad re-lights after 2 s if 0. Installed live, panel set to 3% by hand. Verify on next Game Mode start. Then release 0.7.267.
- 2026-11-11 14:18: RELEASED 0.7.267 (d5ffc19, run 42964671370) on owner's request; installed here via egpu-buddy-update 0.7.267 (rc 0), touchpad restarted, picture on. Owner now testing keep-screen at the next Game Mode start.
- 2026-11-11 14:20: after 0.7.267 the picture was still invisible: bl_power left at 4 by panel-off + 3% = actual 996/472000 (raw, non-linear). Fixed (commit above): _bl_lit = bl_power 0 + 10% (actual 6537). Installed live. Waiting owner: is the picture visible now? then 0.7.268.
- 2026-11-11 14:35: XR glasses + keep-screen in Game Mode: both screens kept the touchpad picture, gamescope (our 3.17.0, picked DP-2) got EINVAL on every commit: drm.debug 'CRTC:438 Can't enable a CRTC without enabling the primary plane' = libliftoff disabled the kept eDP CRTC's planes. Fix gamescope commit f1b8ef3 in egpu.bundle (register planes except those on keep CRTC; ponytail: decided at start). Guard now keys BUILT-FROM = ver+bundle sha12 (rebuild on change). Rebuilding here via egpu-gamescope-repair (unit egpu-gs-rebuild-*, log /tmp/egpu-buddy-gamescope-repair.log); it reloads Game Mode when done. Pending: verify glasses show Game Mode + panel picture; then 0.7.268 (also has 9741a00 picture backlight 10%).
- 2026-11-11 14:31: rebuilt (BUILT-FROM 3.17.0+5f5e410799bf), Game Mode restarted via egpu-gamemode-switch: 0 flip failures, CRTC 438 (panel, fbdev picture fb 467) + CRTC 444 (glasses, gamescope 1920x1080) both active, KEEP_CONNECTOR=eDP-1. Panel backlight came back at 191691 (~40%, not our 10%): something (Steam/gamescope brightness?) restores it - open. Awaiting owner eyes-on, then 0.7.268.
- 2026-11-11 14:40: owner test: glasses unplug in keep-screen Game Mode -> panel stayed on touchpad, gamescope fell back to kept eDP-1 with no liftoff planes (EINVAL loop). Fixed: gamescope 8cd6ac6 releases keep when kept screen is the only one (registers saved planes); touchpad b68d2d4 gm_took_panel (picture gm + glasses gone + gamescope holds handheld card -> panel counts lit). Rebuilt 3.17.0+bac6600ad2cd, Game Mode restarted -> DP-7 ultrawide (glasses unplugged), picture on panel 10%, 0 flip failures. Owner to redo: glasses pick -> unplug -> replug -> monitor. Expected replug w/o re-pick: gamescope takes glasses, panel dark, touchpad works w/o picture (Game Mode holds chip).
- 2026-11-11 14:51: owner chose 'give panel back, no restart' for glasses replug. Built gamescope 3.17.0+f379a664c82a (keep_again: primary plane back to start fb, others off, planes out of liftoff, marker $XDG_RUNTIME_DIR/egpu-keep-connector) + touchpad gm_keeps (350545e). Game Mode restarted on glasses, picture on panel, 0 flip failures. Owner retesting unplug/replug/monitor. Open: panel bl comes back ~40% (191691) at Game Mode start.
- 2026-11-11 14:52: owner test plan (in order): glasses replug check -> back to monitor with glasses on -> touchpad mode on iGPU with XR glasses and NO eGPU -> switch to desktop with glasses + touchpad mode -> then CEC. Owner rule: all of this lives under the optional touchpad mode; unselected must change nothing.
- 2026-11-11 15:02: owner: replug give-back WORKED. Switch to monitor (picked LG TV DP-8) with glasses on 'failed' (owner detail pending): found keep picture stayed lit on panel+glasses under the TV Game Mode (picture_mode trusted any gamescope) -> fixed: keep valid only with marker; old glasses gamescope hung 10 s on stop (SIGKILL) + 2 SIGABRT at exit today in libseat close (wlsession_close_kms in finish_drm, race with libinput thread) on 3.17 build, also on a non-keep run -> separate, not fixed. Audio stayed HDMI across glasses unplug/replug: session ran egpu-audio local once -> now a 3 s watcher in the HANDHELD_GPU block re-runs local on the USB-C connector status change. sudo: 3 failures at 14:57 locked faillock; reset own tally (file is deck-owned) + one sudo -v OK.
- 2026-11-11 15:01: owner away; switched Game Mode to ultrawide DP-7 like the app (game-screen=DP-7, egpu-gamemode-switch + egpu-screen wake --input DP-7): 5120x1440@144, sound on X49 HDMI1, panel+glasses off. Owner wants monitor switch to work with glasses on or off.
- 2026-11-11 15:05: glasses showed stale touchpad picture under DP-7 Game Mode (fbdev buffer kept it; card1 masterless), unplug flashed panel. Fix: picture_off zeroes /dev/fbN before blank. Installed; panel picture back (10%, no glasses).
- 2026-11-11 15:08: installer 'patched driver not installed' was FALSE (grep -q + pipefail SIGPIPE); fixed d7f3565. Driver has both markers. Owner next: cable-yank eGPU, then XR glasses + touchpad on iGPU in Game Mode and Desktop.
- 2026-11-11 15:12: owner cable-yanked eGPU (Game Mode on DP-7): NOT recovering. pciehp irq thread D in snd_card_free: wireplumber+pipewire held deleted /dev/snd/controlC0 (wireplumber logged 'card removed?' but kept fd) -> PCI remove event never fired -> egpu-surprise-recover never ran. I restarted wireplumber/pipewire at 15:07:30 -> removal done, recover ran, Game Mode on iGPU panel 15:07:42. Fix: udev sound remove (ID_VENDOR_ID 0x10de) -> egpu-audio-release (3 s, restarts user sound services if PCI dev still there). Installed; helper tested both branches. Needs a real yank to prove.
- 2026-11-11 15:15: owner: Steam showed sign-in after the yank. connection_log: 15:08:14 session started logged off, 15:08:59 LogOn with saved JWT OK (no password) -> cause = Steam crash-looped 4x while stuck on dead eGPU (webhelper cores), fixed by the audio release. egpu-audio-release now skips during Safe Detach (detach stops wireplumber itself; markers as surprise-recover). Safe Detach not affected by the yank hang: it stops wireplumber (pipewire drops wireplumber's devices).
- 2026-11-11 15:16: iGPU-only (eGPU yanked) glasses + keep FAILED: stale egpu-keep-connector from killed gamescope + stock gamescope (no-eGPU branch used /usr/bin/gamescope, no shim on PATH). Fix: marker 'conn pid' (gamescope a5247a5 build 3.17.0+ee250c89ed4e), touchpad gm_keeps checks /proc/pid/comm; session else-branch: keep route with our gamescope + shim PATH when keep_screen+enabled, picture-gamemode when another screen on panel card at start. Verified: Game Mode on DP-1 glasses, picture on panel, 0 refused.
- 2026-11-11 15:23: iGPU desktop w/ glasses: lease picture 'on' 15:17:45 (bl 10%) but owner saw nothing (unverified: no debugfs snapshot then). 15:19:11 glasses DP-1 lost EDID (0 bytes, 640x480 only; XREAL asleep/taken off?) -> KWin disabled DP-1 -> touchpad picture_off -> kde_screen_off kept eDP off -> NO screen. eDP stays non-desktop=1 after real EDID restored: amdgpu cannot read eDP EDID while dark ('EDID err 2'), override not applied -> KDE hides eDP. Fixed kde_screen_off enable-if-no-other (committed). OPEN: verify lease picture actually scans out (debugfs state while on); non-desktop restore when panel dark.
- 2026-11-11 15:30: iGPU DESKTOP lease route UNRELIABLE, not solved: picture fb on eDP CRTC (debugfs: python3 fb 1920x1200 on crtc-1, bl 40%) yet owner saw NOTHING; eDP re-detect events ('No EDID found on eDP-1', 15:19:11 + 15:26:00) make KWin drop eDP and leave DP-1 'enabled' in KDE but CRTC off (640x480 ghost) -> no screen; KWin wedged (re-probe no help). Recovered by switching to Game Mode (steam-set-session + KDE logout): Game Mode on glasses DP-1, picture on panel OK. Added DIRTYFB+re-SETCRTC (untested effect). Note: keep route on iGPU passes --disable-layers --force-composition (NVIDIA env leaking into shim) - check. NEXT: decide iGPU desktop approach (lease vs alternative).
- 2026-11-11 15:40: owner: no defeatism, solve iGPU desktop. NEW ROUTE: picture_kde_on = kscreen-doctor enable eDP at gap (right+400,0) + other priority 1 + qml6 /usr/local/lib/egpu-buddy/touchpad-picture.qml (org.kde.layershell overlay, screen by name arg) showing /run/egpu-touchpad-picture.pgm; off = terminate overlay + kde_screen_off (disable if other lit else enable). Lease route code left unused (delete after verify). Installed; Game Mode route still OK. Owner to test desktop w/ glasses.
- 2026-11-11 15:43: owner rule: iGPU and eGPU routes kept apart, never fix one by changing the other. picture_kde_on gated to egpu-detect rc!=0; eGPU desktop keeps lease route (untested).
- 2026-11-11 15:46: iGPU Game Mode glasses: sound stayed on speakers (audio follow only in eGPU branch). Added follow loop inside iGPU keep route only (29b3a41; plain iGPU stock untouched). Moved sound to XREAL now by hand (egpu-audio.sh local DP-1). Takes effect from next Game Mode start.
- 2026-11-11 15:42: iGPU desktop overlay: was on glasses (LayerShell ScreenFromCompositor default) -> screenConfiguration ScreenFromQWindow; KDE DPMS-slept both screens ~15:38 (on battery after yank?) -> touchpad took picture down, never re-entered (needs panel dark). Fix: kde_route() = keep_screen && KDE && no eGPU && glasses connected -> active. Woke screens with kscreen-doctor --dpms on. Overlay running on eDP-1 now; owner to look.
- 2026-11-11 15:45: panel picture went black again = KDE battery TurnOffDisplayIdleTimeoutSec=60 (on battery since dock yank; AC has TurnOffDisplayWhenIdle=false). Not our bug. Overlay re-homing works (stayed on panel).
- 2026-11-11 15:58: owner: overlay flickered (place() screen===t never true -> hide/show 1/s) + pointer trapped on eDP (gap layout) = 'frozen desktop'. Fix: kscreen-doctor output.eDP-1.mirror.DP-1 (replica: no own area), QML compares by name, kde_screen_off uses kde_outputs + mirror.none. Installed+restarted, replica active. Owner to check picture renders on replica + pointer free.
- 2026-11-11 16:02: mirror = KDE shows mirrored desktop, overlay not drawn -> reverted to gap layout (glasses 0,0; eDP at ow+400) + pointer_to() via short-lived uinput absolute pointer (vid 1209 pid 7447) -> cursor plane on DP-1 at 956,538 verified. Owner to check picture visible + pointer free.
- 2026-11-11 16:05: owner: keeping panel out of desktop is an eGPU-route need, not iGPU. Simplified: eDP adjacent at (glasses width,0), glasses priority 1, overlay; removed pointer_to. Owner said 'both screens show as XREAL DP-1' before this (unclear; KDE showed correct separate outputs) - ask.
- 2026-11-11 16:07: OWNER CONFIRMED iGPU desktop + glasses + touchpad picture WORKS (adjacent screen + layer-shell overlay). Remaining: eGPU desktop w/ glasses test (lease route there, untested), CEC, then release 0.7.268. Open: gamescope 3.17 exit SIGABRT/hang (libseat close race), panel bl ~40% at GM start, NVIDIA flags (--disable-layers --force-composition) on iGPU keep route.
- 2026-11-11 16:10: owner: 'plugged eGPU in Game Mode, crashed and restarted'. Timeline: 16:03:36 owner Steam Switch to Desktop -> our gamescope exit SIGABRT (double free in libseat logind close, the known 3.17 exit crash) ; 16:04:10 back to GM; 16:04:36 eGPU plugged; 16:04:59 attach restart -> GM on DP-8 5120x1440 clean. Also egpu-screen-watch ran kscreen-doctor -j in Game Mode -> SIGABRT core dump every ~5 s (11/h): fixed (_kscreen_j only with kwin). OPEN: gamescope 3.17 exit crash.
- 2026-11-11 16:23: gamescope exit crash FIXED in bundle (build 3.17.0-17-g1b614f1): (1) finish_drm no longer wlsession_close_kms (compositor thread vs main thread libseat sd_bus -> double free); (2) main thread closes KMS before session teardown (else wlr_session_close_file assert: listener still attached); (3) main ends with fflush+_exit(0) (static ~CVulkanDevice after NVIDIA ICD shutdown -> SIGSEGV). Verified 2 clean exits in a row on eGPU Game Mode. Not yet re-verified on iGPU keep route exit.
- 2026-11-11 16:30: eGPU Game Mode fbdev picture BLACK (white fill too) = leftover eDP edid_override (real EDID put back by lease route). printf reset > edid_override + trigger_hotplug while fbdev lit -> panel read OK -> white visible (owner confirmed). Fix override_clear() in fbdev picture_on. Owner: VR-flag trick was only ever meant for eGPU desktop touchpad (matches gating).
- 2026-11-11 16:38: eGPU desktop + glasses (DP-2 on handheld chip): lease route picture fb on eDP but BLACK (override active) = same as iGPU lease. Switched this case to KDE overlay route (route selected by KWin holding handheld card); layout: eDP right of enabled outputs, others untouched; kde_route() keyed on kwin holding the chip (was no-eGPU). Verified: eDP at 8320 beside DP-2 6400, overlay on. Owner to look.
- 2026-11-11 16:42: OWNER CONFIRMED eGPU desktop + glasses picture visible after clearing leftover override (lease route's restore). Rule: no EDID override on this panel ever (black for fbdev, lease AND KWin). KDE route now clears leftover override first. Lease route now unused (dead code: delete before release).
- 2026-11-11 16:47: owner: glasses unplug on desktop must give panel back to desktop + hide touchpad (like Game Mode). Done: KDE pic off when kde_route false (no kde_screen_off), picture_kde_on guarded by kde_route. Verified no flash on restart.
- 2026-11-11 16:50: owner OK with panel listed in KDE display config while glasses on, as long as no AMD crosstalk. Verified KWin order NVIDIA first (KWIN_DRM_DEVICES=card0(nvidia):card1, KWIN_RENDER_NODES=renderD129(nvidia) first) -> renders on NVIDIA, AMD outputs (glasses, panel overlay) get copies; static overlay = no repaint traffic.
- 2026-11-11 16:52: owner: panel is the FALLBACK for picked glasses. egpu-screen watch: hh_pick (pick on handheld chip) -> on pick gone only(eDP), on back only(pick). Verified gone -> eDP only priority 1, monitors off. Replug test pending.
- 2026-11-11 16:52: glasses replug: watcher only(DP-2) disabled eDP -> picture off; fixed only() keeps handheld eDP beside handheld-chip pick when touchpad keep on. Restarted watcher: only DP-2 keeps eDP, picture stays. Owner saw 'eGPU automounting messages' on glasses replug: source not found in logs (egpu-generic attach runs on iGPU drm hotplug but exits for NVIDIA w/o status). ASK owner exact wording.
- 2026-11-11 16:55: owner: EGPU Buddy app opens 'on another screen'. KWin: app window on DP-2; one untitled window moved off eDP by test script. Added kde_windows_off() KWin one-shot script before overlay. Asked owner to retry opening app.
- 2026-11-11 16:58: windows-off-panel now persistent KWin script while KDE picture up (kde_windows load/unload), loaded live with no script errors. Owner moved app window manually; now switching to ultrawide (desktop).
- 2026-11-11 17:05: desktop on ultrawide (KWIN card0 only) with glasses on handheld chip -> picture refused (chip_shared). Added picture_master_on: SET_MASTER, disable other CRTCs, drm_show eDP, bl, DROP_MASTER (compositors can take chip), fd kept; off when glasses leave / compositor holds card; PIC_REQ drops it first. NOT yet verified live (glasses were unplugged by then). fbdev route: hotplug wait 1s->4s poll (panel took 2 s); picture now on panel (glasses unplugged).
- 2026-11-11 17:01: owner: cursor 'always clicked'. Kernel evdev '  Legion Controller  Touchpad' (event5, hid-lenovo-go 0003:17EF:61EB.0001) had BTN 0x100 stuck down (KWin reads it). Physical press/mouse did not clear. Fixed by unbind/bind hid-lenovo-go for that interface -> no keys held. Root cause unknown; suspect press lost across GM<->desktop switch while egpu-legion-pad (ours, opt-in) grabs/ungrabs it. Watch for recurrence.
- 2026-11-11 17:08: stuck click persisted after HID rebind: screenshot (spectacle -b -n -f) showed desktop rubber-band selection rect. Not kernel (no held keys), not touchpad virtual devs, KDE BTN releases no help. plasmashell restart (systemctl --user restart plasma-plasmashell) cleared the rect. Waiting owner confirm. Source likely Legion touchpad BTN_0 stuck -> plasmashell drag.
- 2026-11-11 17:12: desktop clicks dead after plasmashell restart (keyboard OK: Meta opened launcher; right-click via uinput -> no menu; no X11 grab (XGrabPointer test OK on :0/:1); button releases 0x110-0x117/0x100 no help) -> KWin implicit pointer grab stuck (likely to old plasmashell surface). Owner chose Return to Game Mode (steam-set-session + KDE logout): GM on DP-8 OK. Lesson: don't restart plasmashell to clear a drag; root trigger = Legion touchpad BTN_0 stuck (hid-lenovo-go).
- 2026-11-11 17:16: REAL YANK (desktop on ultrawide, KWIN card0 only): audio release FIRED (17:13:42, removal completed). But kwin_wayland_wrapper auto-restarted kwin with old env (card0 only, gone) -> black, recover waited 90s for relaunch that never came. I logged out via qdbus -> autologin kwin on card1, recover DONE 17:15:14, nvidia unloaded. Fix in egpu-surprise-recover: desktop branch, kwin whose KWIN_DRM_DEVICES all vanished -> logout. Needs another yank to prove.
- 2026-11-11 17:22: eGPU replug on desktop: NVIDIA renamed connectors (ultrawide DP-8->DP-9, TV DP-9->DP-10); pick 'DP-8' dangling -> TV primary + overlapping layout (TV 0..2048, UW at 1707). Fixed live: egpu-screen only DP-9 + set-game-screen DP-9. New egpu-pick-fix (save fingerprint sha256(edid[:128])[:16] in /var/lib/nvegpu/game-screen.edid; repair at attach in hotplug-mount both branches); writers: privileged set-game-screen + plugin set_game_screen call save. Tested rename repair DP-8->DP-9 OK.
- 2026-11-11 17:30: CEC: /dev/cec0 on eGPU DP-10 (LG OLED77B3PJ, PA 3.0.0.0), TV answers power/name. Standby via cec-ctl -t 0 --standby: TV still reported 'on' (owner asked what he saw; LG Quick Start?). App CEC options hidden: egpu-screen tvremote crashed as user (dp_cec param root-only) + routes required SteamOS cecd. Added _cec_direct (cec-ctl translation of cecd calls) + _cec_any; fixed. tvremote as user: cec_here true.
- 2026-11-11 17:36: owner: TV ignored CEC mute (ACKed). LG OLED77B3: CEC queries answered, control ignored (SIMPLINK control off?). tvkey/tvoff now LG network first, CEC fallback. Verified LG mute True->False round trip (volume 9).
- 2026-11-11 17:44: SIMPLINK on: CEC mute still ignored (TVs ignore volume from sources), CEC input switch WORKS (YouTube -> hdmi3 in 4 s, verified via LG foreground app). Researched brand CEC names; CEC_HINT by EDID PNP in egpu-screen tvremote (committed). App/plugin hint label written, UNCOMMITTED pending owner OK of preview /tmp/.../scratchpad/cec_preview.png.
- 2026-11-11 18:05: cecd build workflow OK (run 42990986098, artifact cecd, GLIBC<=2.34, 4.5 MB); install/opt-in wiring NOT done yet (plan: install where no system cecd, /etc/systemd/user/cecd.service + dbus service, uinput uaccess only while TV remote on). CEC on owner LG with SIMPLINK: standby+wake+input WORK (verified via LG power state), volume/mute ignored (3 variants, as active source). Ming TXZRSC (0.7.266, AMD 9070XT Trebleet, Fire TV): (1) TV off at Safe Detach re-woken -> AMD egpu-generic sent tvoff BEFORE Game Mode restart; moved after session move (4154c7a; cause 'likely' Steam CEC wake). (2) panel on after wake: resume logged 'panel off again' - need report right after a wake. (3) reboot hang at Legion logo: boot -1 journal ends at 'Stopping egpu-buddy-shutdown' (AMD -> script exits at once) -> hang after, kernel side; ask Ming w/o DP-CEC adapter. (4) sleep CEC flaky = SteamOS cecd/cec-mote side ('Reset USB CEC Adapter on System Resume' failed, not ours). App CEC hint UI still uncommitted pending owner OK.
- 2026-11-11 18:36: linux-cec BUNDLED: release.yml builds prebuilt/cecd (rust:1-bookworm, BUILD-ID=sha of build.sh); install.sh installs /usr/local/lib/egpu-buddy/cecd/cecd + /etc/systemd/user/cecd.service when no /usr/lib/systemd/user/cecd.service; egpu-screen cecd_bundled(): tvset cec_remote on -> udev 60-egpu-buddy-cecd.rules (cec+uinput uaccess) + dbus activation file + /var/lib/nvegpu/cecd-on + user service enable --now; off -> all removed + setfacl -x. _steamos() true for bundled only when on. BUG FIXED (all systems): SetActiveSource needs 'i' (we passed 'q 12288' -> signature mismatch -> never switched input via cecd, SteamOS too). Verified live: cecd found cec0, TV livetv->hdmi3 via cecd. OPEN: NVIDIA Safe Detach/yank with cecd holding /dev/cec0 untested; TV remote keys -> 'cecd DP-10' input device untested by owner.
- 2026-11-11 18:55: CEC-vs-detach design: kernel unregister only AUX-writes if adapter ENABLED (LAs/monitor) -> keep idle. (1) _cec_direct clears LAs after every call (verified mask 0x0000). (2) egpu-cec-release <bdf>|--restore: hold file /run/nvegpu/cec-hold + drop-in /etc/systemd/user/cecd.service.d/egpu-buddy-hold.conf ConditionPathExists=! (runtime mask loses to /etc unit), stop cecd, fuser -k + S_LOG_ADDRS 0 on eGPU adapters; wired into egpu-generic (all AMD docks, after tvoff, restore in trap) + egpu-safe-detach (NVIDIA, also shutdown teardown; trap restore). Verified: D-Bus activation refused during hold, mask 0x0000, restore restarts cecd. NVIDIA yank safe by our 180 patch (AUX refused inRemoval/inSurpriseRemoval). OPEN: AMD yank with cecd enabled (SteamOS cecd always on) = stock amdgpu crash risk remains.
- 2026-11-11 19:01: option 1 done: egpu-cec-release --yank (udev 98 rules: thunderbolt_device remove + sound card remove vendor 1002/8086/10de, RUN direct) kills cecd, S_LOG_ADDRS 0 on non-handheld non-USB PCI CEC adapters, hold+drop-in, restore timer 60 s; no-op if hold exists (Safe Detach). Simulated: 126 ms, mask 0x0000. Race vs amdgpu teardown UNPROVEN -> needs Ming yank test (crash risk). Caveat: any TB device unplug stops cecd for 60 s.
- 2026-11-11 19:30: RELEASED 0.7.268 (fbfd837, run 43003727992, owner asked). cecd built in release (prebuilt/cecd with LICENSE). Installed here via egpu-buddy-update: rc 0, 'Valve's CEC service bundled', gamescope kept (fingerprint matched), patched-driver message now correct, cecd active (remote on). Pending tests: Ming AMD yank with CEC (risky, warn), NVIDIA Safe Detach with cecd, TV remote keys, eGPU Game Mode sound-follow, desktop-yank logout.

## 2026-11-13 18:00 — UNRELEASED on master (after 0.7.284): Perf Lab now records real games (MangoHud no_display killed logging), 90 s start delay, all-cores CPU rule; old-name download copies only 0.7.284-0.7.288. VERIFIED on hardware: Cyberpunk benchmark diagnosis (CPU-limited), undervolt (same FPS, 102->78 W), driver trial start-lab -> kept -> revert-lab round trip. Next: release 0.7.285 when owner OKs.

## 2026-11-13 17:15 — 0.7.284 RELEASED (local): Driver Lab no-AI port engine + proof + weekly watch; Performance Lab diagnosis; undervolt; Big Art menu fix moved to NVIDIA settings; desktop lab-on-every-page brace fix; builds renamed EGPU-Buddy-<ver> with SteamOS-EGPU-Buddy-<ver> copies kept for installed updaters (verified: 0.7.283 updater -> 0.7.284 ok). Next: driver-trial rehearsal (Game Mode), Perf Lab + undervolt in a real game.

## 2026-11-13 17:00 — UNRELEASED on master: Driver Lab no-AI port engine + proof (615->620 13/13, same code as hand port; blind 610->615 4/10) + weekly release watch; Performance Lab measured diagnosis (sampler) in app + report; Advanced Tinkering undervolt. Lab marker patch at /var/lib/nvegpu/driver-lab/patches/900-*. Next: owner OK to release, driver-trial rehearsal (Game Mode), Perf Lab + undervolt in a real game.

## 2026-11-13 08:17 — 0.7.283 RELEASED: AMD shutdown logs running procs / GPU users / D-state stacks (report JVJHES: ~2 min wait after journal stops on every warm restart after a stream until hard power-off). Ming confirmed 0.7.282 panel-off after wake works. Awaiting Ming report; TV-home-wake failure once (needs report at the time).

## 2026-11-13 03:25 — 0.7.282 RELEASED (local): AMD wake panel watch now its own unit (was killed with oneshot resume svc, report 2YZMGX); Driver Lab phase 4 (port-proof + start-lab/revert-lab trial, CachyOS). Ming: restart after stream self-recovers ~2 min (guard), root cause unseen (no pstore). Next: owner-present driver trial rehearsal; Ming wake test.

## 2026-11-12 03:50 — 0.7.269 RELEASED (run 43081168046) + installed here: egpu-screen _cecd restarts cecd once when its call fails (no hold) — Ming NQ7KNJ "TV not reached" at 2nd Safe Detach. Ming reboot hang after detach still open: asked for Esc photo at logo + reboot without CEC adapter.

## 2026-11-12 — 0.7.270 RELEASED: cecd retry gated to gpu-vendor=amd (owner: fix is for Ming/AMD configs); 0.7.269 notes edited (AMD wording, NV GPU Buddy line removed).

## 2026-11-12 — 0.7.271 RELEASED: AMD post-Safe-Detach shutdown hang guard (hung_task_panic 60s, panic=10, pstore) + power-off finished at next boot (--boot, marker <150s). Ming AP3WSW: TV-off fixed by 0.7.270; awaiting report after reboot test.

## 2026-11-12 — 0.7.272 RELEASED: egpu-notify (Safe Detach toast/notification) + "Don't turn the TV on when the device wakes" (cecd wake_tv=false drop-in ~/.config/cecd/config.d/zz-egpu-buddy.toml, shown under TV remote when on). Ming: tv-power-on.service is his own/other tool.

## 2026-11-12 — 0.7.273 RELEASED: off_at_poweroff (egpu-screen tvoff --poweroff from egpu-shutdown-teardown, poweroff/halt only, direct cec-ctl), AMD resume 30 s backlight guard. Open: Steam Link Home wakes TV (Steam D-Bus Wake, all-or-nothing block offered); reboot hang guard left no pstore (ask Ming if self-restarted). System SSD cleanup: A1 images deleted, ESP backup moved to LegionGo-Backup/esp-backups.

## 2026-11-12 — 0.7.274 RELEASED: stream_no_wake (user svc egpu-stream-cec holds cecd via ~/.config/systemd/user/cecd.service.d/egpu-buddy-stream.conf while streaming_log.txt / sunshine log says active; idea credit steamos-cec-toolkit MIT); CEC advanced fold. Real Steam Link stream untested.

## 2026-11-12 — 0.7.275 RELEASED: AMD resume watch uses eDP dpms + forced crtc_off + fb blank (EGPU_PANEL_CRTC_FORCE), max 3 tries, logs state. Ming 9ENA2E: stream TV hold works.

## 2026-11-12 — 0.7.276 RELEASED: reverted 0.7.275 wake CRTC/fb-blank change (Ming: boot to GM with TV Legion logo, handheld on, desktop 3 min, report empty); egpu-report fallback (next main.py, then basic report w/ journal). Awaiting Ming report.

## 2026-11-12 — 0.7.277 RELEASED: ROOT CAUSE of Ming boot hang = egpu-stream-cec (0.7.274): stale "Starting" log line held cecd from boot + blocking `systemctl start cecd` in EXIT trap deadlocked gamescope-session restart (PartOf graphical-session) 90 s. Fixed: only streams newer than service start, all --no-block. Also version picker (PICKER_SINCE 0.7.277). 0.7.275 wake change was NOT the cause (still reverted).

## 2026-11-12 — 0.7.278 RELEASED: AMD shutdown releases eGPU CEC (egpu-cec-release --yank) + hang guard armed on every AMD shutdown (V2ZU2F: hang after stream, no detach; hypothesis = cecd restarted in session). Asked Ming: stream+restart, and cecd restart+restart.

## 2026-11-12 — 0.7.279 RELEASED: NVIDIA settings > Advanced Tinkering phase 1 (egpu-nv-lab, nvidia-lab.env via shim, 4 userspace switches, read-only report). Plan + corrections: agent-context/RESEARCH-NVIDIA-ADVANCED-TINKERING.md. Later phases (per-game, perf lab, display, Driver Lab) await owner approval.

## 2026-11-12 — 0.7.280 RELEASED via release-local.sh (first non-Actions release): Advanced Tinkering phase 2 (screens, Performance Lab, Driver Lab dry-run). Item 11 closed. Next (needs OK): Driver Lab trial install via egpu-driver-trial, per-game, display overrides.

## 2026-11-12 — 0.7.281 RELEASED (local): per-game lab behind optional switch (default all games). Display overrides: not built (black-screen risk). Driver Lab trial: deferred until NVIDIA > 620.70.06 exists; owner wants no per-game driver.

## EGPU-020 — Unified narration voices and music choices | done | unclaimed | media / gh-pages only

- Owner approved the slower helmet voice for both presentations, then reported that the local file link failed remotely. Creating a separate helmet-preview/ web address; the existing landing page stays unchanged.
- Owner supplied five additional music tracks; adding them alongside SciFi with crossfaded loops and synchronized selectors. The natural baseline recording remains local and separate.
- Files owned: new helmet-preview/ paths on gh-pages, plus this coordination checkpoint. No app, driver, hardware, or release changes.
- Published separately at https://denver8989.github.io/EGPU-Buddy/helmet-preview/ (gh-pages commits 85df1e1, 6903080). Existing main landing page unchanged.
- Validation: 53 spoken chapters transcribed with no flagged omissions; local HTTP tests passed all six tracks, intro skip, playback handoff and seek alignment. Public URL returns HTTP 200; final deployed-player check recorded in the local preview validation. No hardware actions or app release.
- Files currently owned: none.

- Owner correction, 2026-11-16: corrected natural voice must be DEFAULT; helmet voice with fun notes is OPTIONAL via a visible voice selector. Earlier helmet-only preview misunderstood that requirement. Regenerating plain narration from the approved new reference, adding per-mode timing/scripts, preserving all six music choices; updating the public presentation entry page once verified. No app/runtime changes.
- Files currently owned: presentation HTML/JS/audio on gh-pages, and this coordination checkpoint.

- Corrected implementation (gh-pages b988199): the main presentation URL and helmet-preview/ now default to the approved corrected natural voice. A visible Narration voice selector enables the helmet voice with jokes and breathing. Voice changes preserve the current slide and select matching scripts/timing; reload returns to natural. Both presentations retain all six music choices, extended to cover the longer natural track.
- Validation: all 53 new natural chapters passed transcription checks. Browser checks passed natural default/reload, both directions of voice switching, current-slide preservation, all music choices, seek sync and mutual pause. The deployed public page passed the same browser checks, with no JavaScript or asset errors. No app/runtime/hardware changes.
- Files currently owned: none.

## 2026-11-17 — Presentation voice labels and pacing | waiting-user | unclaimed | gh-pages media only

Owner requests App Author voice / Helmet voice daft presentation names; natural slightly faster and helmet slightly slower. Applying pitch-preserving 1.05 / 0.95 playback with matching scene timing in isolated Pages checkout. Owns root and helmet-preview HTML, music-player.js, mode labels; next browser validation and Pages publication. No app/hardware changes.

- Checkpoint: labels renamed to App Author voice (default) and Helmet voice daft presentation. Helmet playback 0.95 with pitch preserved and scene/caption times scaled; natural speed stays 1.0 after owner explained loss of expression/pauses, so a speed-only fix is insufficient. gh-pages 5b8c016. Local browser passed both players, voice switching/slide preservation, six music choices, mutual pause, no asset/JS errors.
- Added short experimental delivery-preview/ comparison (earlier delivery context + corrected speaker embedding, versus earlier and current corrected clips). Generated words checked with Whisper; subjective accent/intonation is NOT verified. Full natural audio unchanged. Next: owner compares trial; if inadequate, a short owner-read narration passage would directly supply intended rhythm/emphasis rather than inferring from casual reference. No raw private reference published. No runtime/hardware changes or retained ownership.

- Publication verified: gh-pages cc87aa0 deployed successfully. Public main page passes voice label/default/rate/timing/music/playback checks. https://denver8989.github.io/EGPU-Buddy/delivery-preview/ is available (HTTP 200), short comparison only. Full natural delivery still pending owner review.

## 2026-11-17 — Helmet pacing and music level | done | unclaimed | gh-pages only

Owner requests another 5% helmet slowdown and slightly louder music. Owns shared music-player.js and four cache-query HTML references. Apply 0.9025 rate (0.95 × 0.95), music -12 dB instead of -14 dB; browser-check and publish. Author delivery approval clarification pending separately.

- gh-pages 35921ba: helmet rate 0.9025 (another 5% relative slowdown), music gain raised by 2 dB to -12 dB. Pitch preserved; scene/caption timeline retimed. Local browser checks passed both modes, expected rate/duration, gain, all six tracks and pause handoff. Author audio unchanged; owner message “ok fo updated author voice” is being clarified via pending question before full replacement. No hardware/app changes.

- Public verification: successful Pages deployment of 35921ba; browser checks passed new helmet speed, music gain, mode selection/default, all six music tracks and synchronization.

## 2026-11-17 — Full author delivery replacement | done | unclaimed | gh-pages media only

Owner explicitly approves delivery trial approach for BOTH full App Author narrations, and stresses natural talking speed/phrasing. Generate separate author-delivery-tracks using same original 03 performance context + corrected speaker embedding. Preserve sentence pauses, check pace/outliers, transcribe every section, retime scenes, retain helmet 0.9025 and music -12 dB. Owns natural audio/mode timing plus cache URLs in isolated Pages tree. No app/hardware actions.

- Generated both full tracks; all 53 sections pass transcription and pace checks. Raw speech kept at native speed with original generated pauses; integrity verifies no chapter waveform alteration/truncation. Local browser passes timing/mode/music/default checks; ending playback has no repeated sync seeks. gh-pages 8d93ca9 publishing. Helmet 0.9025 and music -12 dB retained. Public verification next.

- Public verification complete: gh-pages 8d93ca9 deployed; both presentations pass narration default/selection/timing, preserved helmet rate and music level, all six music choices and pause handoff, no JS/asset errors. Fresh URL: https://denver8989.github.io/EGPU-Buddy/?revision=delivery-05 . No ownership retained.

## 2026-11-17 — Optional radio host narration | done | unclaimed | gh-pages media only

Owner supplies 11.264 s reference and asks another radio-host style narration with adjusted daft jokes. Add third radio mode for both presentations; keep author default, helmet 0.9025, music -12 dB. Owns new radio audio/scripts/timing and shared mode selectors/cache URLs. Raw reference stays local. Generate native-pace speech, verify words/pace, browser-test and publish.

- Additional owner request: replace helmet breathing with new “Kimikagecho … 4” sample. Supplied attachment is a 28-byte UTF-8 .txt containing only the recording name, NOT audio. No matching audio available in attachments/Downloads. Asked owner to attach actual .m4a; breathing update waits for file while radio work continues. Existing breathing unchanged.

- Owner approves radio-host preview (“what I had in mind”). New 2.965 s .m4a (“Kimikagecho … 6”) contains a spoken line, not breathing; owner asks updated HELMET SAMPLE based on that voice. Generating separate reference-style helmet preview with current breathing and 0.9025 pacing; full helmet tracks stay unchanged pending sample review. Uploaded raw voice stays local. Previous new-breathing request still needs actual breathing audio.

- Radio-host full versions deployed as gh-pages 0a5b9c4. New optional radio mode in global/per-player selectors; author still default, helmet 0.9025, music -12 dB unchanged. 53 radio sections pass transcription; one GPU-list low word-rate reviewed (spelled models/acronyms), intact waveform/integrity checks. Public browser checks pass all three voices, radio audio/scripts/jokes for both players, same-slide mode switching, six music choices, mutual pause and natural on reload; no JS/asset errors.

## 2026-11-17 — Revised helmet voice/breath sample | done | unclaimed | preview approved for full rollout

- Owner rejected first generated helmet preview as unlike supplied voice/breath. That preview used old breath and Qwen clone from 2.965 s spoken “6.m4a”; DO NOT use it or replace full helmet tracks from it. The earlier “4.txt” was only a filename.
- Owner then supplied actual Breathing.m4a (5.589 s). New local preview uses full actual breath waveform at native speed (gain only), then Seed-VC conversion of generated custom speech to the “6.m4a” spoken voice reference. Current 0.9025 pacing applied to speech only, no extra helmet filtering, one opening breath. New audition is helmet-new-sample/helmet-new-reference-v2.mp3, 16.720 s. Words verified by Whisper; subjective voice likeness remains for owner to judge.
- Full helmet voice/breath tracks remain unchanged while revised SAMPLE is reviewed; radio and author editions published. Next: owner judges v2 audition; after requested full rollout, rebuild helmet tracks/timings with approved voice and new actual breathing. Raw references and experiment files stay local. No app/hardware actions or retained ownership.

## 2026-11-17 — Approved v2 helmet full rollout | done | unclaimed | gh-pages media only

Owner says “yeah use that” to v2 preview. Apply SAME spoken-reference Qwen + Seed-VC conversion, 0.9025 speech pace, actual new Breathing.m4a at native speed, to both full helmet narrations. Preserve existing helmet jokes/text, author/radio/default and music settings. Owns helmet audio/timings and generic per-mode playback metadata/cache URLs. Verify all final sections, spacing/complete breath cycles, browser and publish.

- Full v2 helmet tracks generated and checked: 53 sections, full native-speed 5.589 s breathing, breath spacing >=56.537 s; EGPU 991.954 s and NV 330.410 s. Speech 0.9025 baked, mode playbackRate=1 prevents double slowdown. Hashes confirm author/radio audio and mode data unchanged. Local full browser and ending sync checks passed. gh-pages a846b82 pushed; public verification next.

- Public verification COMPLETE: a846b82 deployed; live browser tests pass new helmet audio/durations for BOTH players, all three voices, preserved author default and radio, six music choices, slide preservation, pause handoff and reload. No JS/asset errors. https://denver8989.github.io/EGPU-Buddy/?revision=helmet-v2-07 . No ownership retained; approved full voice/breath rollout complete.

## 2026-12-15 — 0.7.318 RELEASED (1cb37bc, owner OK)
- Intel handhelds (Claw 8 EX AI+, Atlas 8): Intel iGPU paths, one-time Intel welcome, ClawDeck offer (official GitHub, Decky installer), CLAWDECK_XMX=0 on every eGPU render path (57bcaf0), cleared on detach.
- Atlas 8: antifreeze (hidraw reader) + NEW egpu-atlas8-inputplumber on|off = Bazzite PR #6125 InputPlumber config in /etc/inputplumber (devices.d/70-egpu-buddy-acer-atlas8.yaml, capability_maps.d/egpu-buddy-acer-atlas8.yaml), offered once by the plugin on Atlas 8 + SteamOS/CachyOS when /usr/share/inputplumber/devices has no atlas config. Antifreeze deletes our copy when native (InputPlumber 0.86+) appears. SteamOS keep list carries both files. Uninstall runs `off`.
- InputPlumber verified: CachyOS 0.84 (no Atlas config, reads /etc devices.d + capability_maps.d); SteamOS 0.77.x unverified for Atlas; native Atlas config since 0.86; Bazzite ships its own. InnoVision's Bootsmith (has an Atlas 8 preset) is closed source; nothing reusable public.
- NOT tested on real Intel hardware. Open: outline SVGs msi-claw-8-ex / acer-predator-atlas-8 still untracked, awaiting owner OK (kept out of 0.7.318). Optional: ClawDeck issue re per-game XMX=1 overriding env 0 (owner OK needed).

## 2026-12-16 — 0.7.319 committed (59a8802), NOT released (awaiting owner OK)
- Keep awake on the desktop = user script ~/.local/bin/egpu-keep-awake (kde-inhibit --power / gnome-session-inhibit, suspend only), replacing the logind idle block that kept screens on. Owner approved for every setup.
- Owner machine: new keep-awake running live; powerdevilrc [AC][Display] TurnOffDisplayWhenIdle=false removed (the 615-era mitigation). Wake from idle screen-off on driver 620 is UNTESTED: if the eGPU monitor comes back with no signal, DP replug at the eGPU recovers; then restore the setting.

## 2026-12-16 — 0.7.320 committed (d00fa36), NOT released (awaiting owner OK)
- Root cause of "no signal after desktop idle screen-off" on the Acer X49 V (DP-8, driver 620): after DPMS off the monitor never locks on again; KWin/kernel/DDC all read on. Replug fixes. Software replug PROVEN live 2026-12-16: `echo off > /sys/class/drm/card0-DP-8/status; sleep 2; echo detect > …/status` -> KWin re-adds the output, picture back.
- egpu-wake-guard: desktop_wake() replugs (priv dp-replug) 3 s after an NVIDIA connector comes back on after >= 20 s off while kwin_wayland runs; 35 s quiet window (KWin lit the LG TV DP-7 during the replug and it got replugged too before this). Input reading is NOT used: the guard can read only 11/33 input nodes here (BT keyboard/mouse not readable).
- Owner machine: new guard + helper deployed locally; KDE idle screen-off ON again (powerdevilrc key deleted). Auto-recovery seen working once (14:06:56) before the quiet-window change; quiet-window version deployed, not yet re-tested live.
