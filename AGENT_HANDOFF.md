# Labaman — handoff as of 2026-12-30T02:25:38+03:00

2026-12-30T02:25:38+03:00 LAB-071 passed on Bazzite 45.20261228, Legion Go S 83N6, AG02 RX 9060 XT. Owner approved installation, session change, DP test and both fork branches. Installed integration d1ef65a egpu-generic and Selfheal, verified after return. Private backup egpu-lab071.nXdHaKEO. Automatic selected Z1/eDP at 02:22:08 MSK. Reconnecting DP triggered one restart to RX/DP-1 at 02:24:06, rc=0 and wake logged. Panel disabled and Off. Owner confirmed automatic transfer, full darkness and normal KDE colors. KWin on RX at 1080p144 SDR, monitor sink selected. No audio playback test. 99 tests and replay passed. Missing or wildcard route cases remain fixture-only. Publish integration and b452605 as fix/bazzite-gamescope-attach. Verify remote tips. PR #17 still open. No upstream submission or further hardware action. Ownership released.

2026-12-30T02:18:20+03:00 LAB-070 local review complete. Upstream fe1291d, open #16 67ca8ed and #17 02e7ed3 verified. Candidate local/attach70 b452605 touches only egpu-generic and its tests. Integration d1ef65a restores stock behavior for missing or wildcard routes. 37 standalone, 53 combined and 99 integration tests passed. See integration_eGPU.md for four expected scope differences in simulated launch selection. LAB-064 hardware coverage ends at 63331de. No install or push. Next recheck #17 before submitting the local Attach draft. Ownership released.

2026-12-30T02:13:47+03:00 LAB-064 closed on 63331de. The owner confirmed both Automatic and saved DP-1 runs. Steam appeared on the handheld before reconnecting DP, switched to the monitor automatically, and the panel backlight went fully dark. KDE colors were normal after both runs. Automatic restored. Next review the attach follow-up against PR #17. Local notes pending commit. Ownership released.

2026-12-30T02:13:00+03:00 LAB-064 Both monitor return checks passed in logs on 63331de. Automatic Z1/eDP to RX/DP at 02:05:18 MSK. Saved DP-1 unavailable at 02:09:30, Gamescope PID 152809 selected Z1/eDP without losing the preference. At 02:10:56 PID 170231 selected RX/DP after reconnection with matching EDID. One restart each, both switches rc=0, eDP disabled and Off, default sink moved to RX HDMI. No audio playback test. Automatic restored, temporary selection archived under /var/lib/nvegpu/lab064-return.vcntirI2. KWin on RX at 1080p144 SDR. No further live actions approved. Local plan and notes pending commit. Next review the attach follow-up against #17. Ownership released. Await owner visual confirmation before final closure.

2026-12-30T02:08:22+03:00 LAB-064 Owner approved two Game Mode cycles with DP unplugged at startup and temporary DP-1 preference. Integration 63331de. Automatic started Z1/eDP at 02:04:49 MSK. Monitor return triggered one switch to RX/DP at 02:05:18, panel disabled and Off, default sink RX HDMI, rc=0. Desktop returned. Saved DP-1 plus matching EDID with Buddy. Wait for physical DP removal before the second launch. Restore Automatic after return. 96 tests and attach replay passed. Updated integration_eGPU.md locally. No PR changes.

2026-12-30T01:57:24+03:00 LAB-064 Horizon Zero Dawn Remastered (2561580) on the handheld display, Legion 83N6 and AG02 RX 9060 XT, Bazzite 45.20261228. Fork integration push verified at 5dcf725 including 2be3b96. Owner approved the session change and ran the game. Gamescope selected Z1 Extreme and eDP-1, DP Off. Horizon inherited VULKAN_ADAPTER=1002:15bf and opened both GPUs. Across 67 DRM fdinfo samples from 01:54:55 to 01:56:38 MSK the game's RX client accumulated 36.49 s gfx and 23.96 s compute. No gfx or compute activity reported on its Z1 client. Separate engine counters are not additive. This confirms RX rendering for this title and configuration only. No routing changes. Automatic restored, KWin on RX at 1080p144 SDR, eDP disabled and Off. Observer stopped. Local evidence egpu-lab069.VZG9ZUyp/renderer. Owner approved publishing this summary to the fork. Raw samples remain local. No further live tests approved. Ownership released.

2026-12-30T01:52:52+03:00 LAB-069 2be3b96 matches the installed helper and Selfheal on Legion. Both direct panel exit and LAB-064 B3 restored normal SDR. 96 tests, modetest hint, attach replay and diff checks passed. Owner requested publication to integration/legion-go-s. Verify origin after push. Next LAB-064 check requires separate permission for a fresh Game Mode session. Measure Horizon GPU engine activity separately from Gamescope on eDP. No release. Ownership released.

2026-12-30T01:51:27+03:00 LAB-064 B3 after LAB-069 on Legion 83N6, RX 9060 XT and Bazzite 45.20261228. B3 passed for screen selection and color recovery. Owner confirmed physical DP unplug and reconnect with Steam staying on Legion. DP status polling never captured disconnected. Buddy cleared PQ and both LUTs at 01:48:54 MSK while DP was off. Both attach jobs at 01:49:19 and :39 exited successfully. Gamescope PID 4050729 stayed on iGPU eDP-1 until desktop transition. DP restored at 01:50:03, KWin SDR with default active AMD properties at :05. Owner confirmed normal colors. RX 1080p144, panel disabled and Off. Automatic restored, observer stopped. Evidence in egpu-lab069.VZG9ZUyp/b3retry. No game renderer tested. No further live actions approved. Ownership released.

2026-12-30T01:47:03+03:00 LAB-069 handheld exit passed once. Owner approved installation and session change on Bazzite 45.20261228, 7.3.9-ogc1.1, Legion Go S 83N6 and AG02 RX 9060 XT. Local helper and Selfheal match 5e7daeadeaa953dc11ba36d9e95a623e3cd3bea3093fe1a14c1564355f09195e. Backup egpu-lab069-install.prJVYChy. Trace egpu-lab069.VZG9ZUyp/candidate. At 01:45:22 MSK Buddy blanked DP on switching to eDP. Atomic reset succeeded at :23. Active CRTC 123 and primary plane 83 changed from 10/1/8/3 and two LUTs to defaults with empty LUTs while HDR metadata remained. DP restored at 01:46:04, KDE cleared metadata at :07. Owner confirmed normal colors. Automatic restored and verified, KWin on RX at 1080p144 SDR, eDP off, observer stopped. Existing amdgpu input parameter warnings also preceded installation. Physical DP unplug and return during handheld use remains untested with this change. Separate consent needed for B3. No publication. Ownership released.

2026-12-30T01:43:08+03:00 LAB-069 candidate on da3a250, offline only. In the existing handheld session helper, require one active primary plane matching the RX DP framebuffer, BT.2020 PQ metadata, the observed AMD transforms and both LUT lengths. Only while DP is off, test a six-property atomic reset before committing without modeset. Replay matched panel/{028,029,052,054} only across 47 local dumps. 96 unit tests passed, including simulated commit rejection and DPMS restoration. Attach replay, modetest hint and diff checks passed. Both installed copies still match HEAD. Pending owner approval for installation and the handheld exit test. Verify driver acceptance, active plane and CRTC defaults, SDR appearance and Automatic. Ownership released.

2026-12-30T01:37:55+03:00 LAB-069 recovery confirmed on da3a250. Direct external Game Mode to KDE control looked normal. Switching Game Mode to the panel and returning directly to KDE reproduced washed-out SDR without touching DP or USB4. The active RX primary plane retained both LUTs matching B3 and the CRTC retained PQ after HDR metadata cleared. Starting from that affected KDE session, owner kept Game Mode on RX and confirmed normal colors on returning to KDE without Safe Detach. At 01:36:20 MSK Gamescope still had HDR metadata but active CRTC 123 and primary plane 83 had reverted to defaults with empty LUTs. At 01:36:33 KDE cleared metadata. Inactive planes 100 and 109 still held transforms. Check active bindings, not all planes. Automatic verified, observer stopped. Evidence in local egpu-lab069.VZG9ZUyp/{panel,recovery}. Single recovery, no permanent fix. Next review the display handoff before any new hardware test. No further live actions approved. Ownership released.

2026-12-30T01:30:41+03:00 LAB-064 B3 color recovery on da3a250. Safe Detach removed RX at 01:28:27 MSK before USB4 disconnect at :32. Dock returned :43, RX :47 and Plasma restarted. Owner confirmed normal colors. KWin on RX, DP-1 1080p144 SDR, eDP Off, HDMI sink. All 12 affected-session modetest samples including the temporary HDR test showed active CRTC 123 AMD_CRTC_REGAMMA_TF=10 (PQ inv_EOTF), active primary plane 83 AMD_PLANE_DEGAMMA_TF=1, SHAPER_TF=8, BLEND_TF=3, SHAPER_LUT 32768 bytes and LUT3D 39304 bytes. Both healthy samples showed default 0 and empty tables. Before and after: HDR metadata absent, colorspace Default and RGB Automatic. Normal standard gamma alone missed this difference. KWin saved priority for disabled eDP changed from 0 to 1. Local egpu-b3-color.gFwUqMfy snapshots include preDetach.drm, postAttach.drm and confirmed.drm. Correlation only. Next compare a direct Game Mode to KDE control with B3, capturing active AMD properties at each transition. No further live actions approved. Ownership released.

2026-12-30T01:26:44+03:00 LAB-064 B3 color comparison. Owner saw normal colors on the Legion and washed-out colors on DP with the same Firefox chart in one KWin session. No desktop-wide filter found. RX DRM properties during comparison differed from the previous snapshot only in framebuffer IDs. DP remains primary 1080p144 SDR, eDP disabled and Off. Restored the saved configuration byte-for-byte after KWin changed the disabled eDP priority. Live KScreen still showed priority 1 for the disabled panel versus 0 before. Color recovery open. Next inspect monitor picture settings without resetting. No further live tests approved. Ownership released.

2026-12-30T01:23:28+03:00 LAB-064 B3 color issue remains open. Gamescope reported HDR output enabled at 00:59:07 MSK on RX before switching to Z1. The monitor OSD photo confirmed HDR off at 144 Hz on return to KDE. Owner confirmed no improvement after three separately approved DP-1 tests: 144 to 120 to 144 Hz, RGB Automatic to Full to Automatic, and HDR + WCG on then off. DRM confirmed Full and BT2020_RGB with metadata in their respective tests. The owner also tried the monitor power button without improvement. Two automatic attach calls at 01:22:14 and 01:22:15 exited successfully. KWin PID unchanged, config identical to baseline, 1080p144 SDR Automatic, panel disabled. Only a framebuffer ID differed in the before-HDR vs post-button DRM dumps. No workaround or cause established. Next distinguish system-wide from app-specific fading before further live actions. Ownership released.

2026-12-30T01:14:57+03:00 LAB-064 B3 follow-up: screen selection passed, desktop color recovery is open. Owner reported washed-out external image after KDE return. At 01:13 MSK the GM238-FFS ran at 1920x1080 144 Hz on RX DP-1. KWin HDR, WCG, Night Light off, sRGB, no ICC. DRM default colorspace, no HDR metadata, link Good, RGB Automatic, max requested 10 bpc. Active CRTC LUT linear within 1/65535 across all 4096 entries, equal channels. Effective RGB range and monitor state unverified. Snapshot egpu-b3-color.gFwUqMfy in local state. No changes to display settings. Investigate before B4. No live test approved.

2026-12-30T01:12:58+03:00 LAB-064 B3 passed for screen selection. Owner confirmed unplugging DP for about 10 seconds and reconnecting it. Steam stayed on the Legion panel. Both automatic attach jobs left Gamescope running. DRM polling did not capture a disconnected state. Brief flicker was not assessed. Automatic restored. Next proposed check: identify the game renderer separately from Gamescope on the internal display. No new hardware approval.

2026-12-30T01:01:32+03:00 LAB-064 B3 on da3a250, Bazzite 45 AMD, Decky 0.7.324 with the shortcut patch. Started Automatic RX DP-1 at 00:59:03 MSK. Explicit eDP-1 on Z1 at 00:59:21. Two automatic attach jobs at 00:59:42 and 00:59:53 exited successfully. Same Gamescope PID 3390881, panel On, DP Off until desktop transition. Flight recorder agrees on iGPU and eDP. One-second samples of DP status remained connected. Await owner confirmation of cable handling and visual behavior before grading physical reconnect. DP restored at 01:00:18, KDE RX and HDMI sink verified. Automatic restored, hook 1002:7590 DP-1,eDP-1. No further live actions approved. Ownership released.

2026-12-30T00:48:52+03:00 LAB-068 owner requested fork publication. Decky eb2171c and manual attach 51bb578 passed the recorded Legion checks. Rebuilt plugin, checked types, Python syntax, screen info and route replay. Next LAB-064 B3 requires separate approval. No release.

2026-12-30T00:46:54+03:00 LAB-068 passed on Legion Go S with Bazzite and RX 9060 XT. Owner confirmed the external monitor card appeared on the main Buddy page and returned Game Mode to DP without opening Setup. Both directions verified. Automatic restored. Local changes installed, uncommitted and unpublished. Next LAB-064 B3 requires separate approval.

2026-12-30T00:46:07+03:00 LAB-068 installed three local Decky files with 0.7.324 release substitutions. Backup egpu-lab068.Z6XOVeht. Plugin loaded, both switch jobs succeeded on Legion Go S Bazzite AMD. RX DP-1 00:44:26 MSK, Z1 eDP-1 00:44:50 with DP Off a second later, RX DP-1 00:45:15 with panel Off. Await owner confirmation of shortcut use and visual result. KDE RX, monitor audio selected, Automatic restored and installed files verified. No game test, commit or push. Ownership released.

2026-12-30T00:42:42+03:00 LAB-068 local uncommitted Decky change on 51bb578. Main view offers connected AMD eGPU targets from eDP-1 on Bazzite with the AMD install, using Setup wake filtering. No renderer claims changed. Baseline build matched tracked output. Build, typecheck, AST, screen info, 10 simulated backend and 7 UI cases plus game lock inspection passed. No install or push. Next obtain approval to install and repeat both directions via cards on hardware. Ownership released.

2026-12-30T00:39:05+03:00 LAB-064 Decky Buddy 0.7.324 screen switch, 51bb578. Started Automatic RX/DP at 00:36:57 MSK. Two successful switch jobs. Z1/eDP at 00:37:17, DP Off 00:37:18. RX/DP again at 00:38:05, panel held Off. Owner confirmed returning to the external monitor required Setup. The main view gates shortcuts on on_egpu or egpu_handheld. Review the AMD panel path separately. No game render test. Back in KDE verified RX, DP On, panel disabled and HDMI sink. Saved explicit DP-1 as lab064-ui-20261230-003803.saved and restored Automatic, hook 1002:7590 DP-1,eDP-1. No push. B3 still pending.

2026-12-30T00:33:37+03:00 LAB-064 / LAB-067 manual Attach retest passed on Bazzite 45.20261228, Legion Go S + RX 9060 XT, Decky Buddy 0.7.324. Installed and verified 51bb578 egpu-generic and Selfheal, backup egpu-lab067.acH1SlD2. Explicit eDP-1 on Z1, DP connected but Off. Owner confirmed four manual presses at 00:32:23–41 MSK without flicker. All four skipped restart with move marker present. Gamescope PID 3008558 unchanged until exit. DP restored at 00:32:51, KDE and Automatic at 00:32:53. Verified RX renderer, DP On, panel disabled, HDMI sink. About 10 s after last press before exit. No game, forced recovery or physical reconnect tested. EBUSY cause unresolved. Next B3 requires separate approval. No push. Ownership released.

2026-12-30T00:27:26+03:00 LAB-067 implemented in local integration 51bb578. Four regressions reproduced before editing. Passed 19 attach tests, 94 total, syntax, modetest and 28 paired simulations. Normal manual attach skips a verified matching route even with a move marker. Forced recovery still requests restart, avoiding DP wake and audio follow on a panel target. No Decky UI changes. Confirmation text can still predict a restart. No live install or push. Installed and published 0e935d9. EBUSY holder unverified. Next LAB-064 hardware retest requires approval for egpu-generic and Selfheal, then an eDP Game Mode test. Ownership released.

2026-12-30T00:23:35+03:00 LAB-067 owner confirmed both manual Attach presses. External DP woke but never displayed an image on either attempt. Steam returned on eDP. Both switches reported OUTPUT_CONNECTOR=eDP-1, yet the manual path requested DP wake and audio follow. The panel helper also restores DP on session exit. On the second restart logind returned EBUSY opening card2 (Z1); the next attempt succeeded. Holder unknown. Separate from automatic B2. No live changes. Ownership released.

2026-12-30T00:21:48+03:00 LAB-064 B1 measured Z1/eDP at 00:19:16 and DP Off at 00:19:17. B2 one automatic attach 00:19:28 returned 0. Same PID 2823756, eDP On and DP Off after 12 s, no deferred attach. Existing move marker short-circuited the handler. Separate read-only route check matched the panel. Manual attach jobs at 00:20:19 and 00:20:47 restarted Game Mode and requested DP wake. Confirm intent and visuals. DP restored at 00:21:17. KWin RX, DP On, panel Off, monitor audio selected. Automatic restored and hook checked. Test service finished. No further live actions approved. Ownership released.

2026-12-30T00:16:10+03:00 LAB-064 owner confirmed manual Safe Detach and USB4 reconnection. A1/A2 preceded the Decky update (0.7.322). PluginLoader installed 0.7.324 at 00:09:28 MSK and loaded it at 00:09:29. E1/E2 logged on 0.7.324, including Safe to unplug notice at 00:10:02 and RX/DP return. Visual confirmation of E1/E2 pending. Core and Selfheal version 0.7.324, all four 0e935d9 hashes still match. No new tests or system changes. Ownership released.

2026-12-30T00:13:43+03:00 LAB-064 A1/A2 passed on 0e935d9. Owner confirmed full panel darkness and no visible artifacts. Separate later sequence: detach at 00:09:37, Gamescope Z1/eDP, USB4 disconnect and return, RX/DP at 00:10:29 on card0, panel off. Back in KDE with RX renderer and monitor sink. Confirm user actions before crediting E1/E2. A3 not established. No new live actions. Ownership released.

2026-12-30T00:09:28+03:00 LAB-064 A1/A2 measured on 0e935d9, Bazzite 45.20261228. Waydroid stopped. At 00:08:44 Gamescope chose RX 9060 XT and DP-1. Buddy held eDP-1 off. At 00:08:59 one automatic egpu-generic attach returned 0 and explicitly skipped restart without a move marker. Same Gamescope PID 2688133 after 12 s. DP enabled On, eDP disabled Off before and after. No pending flags. Monitor audio sink still selected. No matching kernel reset or link loss. Transient test unit exited successfully. Visual confirmation pending. No new action approved. Ownership released.

2026-12-29T22:22:38+03:00 LAB-064 installed 0e935d9 on Bazzite Deck 45.20261228, 7.3.9-ogc1.1. Verified 312711f baseline and all four new hashes, syntax, permissions and Selfheal files. Backup ~/.local/state/egpu-lab064.89uPkeOf. Automatic preference. Same KWin PID, Waydroid running. Installation only. A1 and A2 require new approval. Ownership released.

2026-12-29T22:04:53+03:00 LAB-066 pushed 0e935d9 to Labaman integration/legion-go-s. All 12 published branch tips verified against local refs. Master matches upstream fe1291d. Local notes, replay and review branches remain unpublished. No upstream or live changes. Next LAB-064 with separate approval. Ownership released.

2026-12-29T22:02:55+03:00 LAB-065 local integration 0e935d9 supersedes both standalone candidates. 90 tests passed and 21 replay cases agreed across two simulated AMD pairs. No install or push. Use LAB-064 for the single combined hardware run, subject to approval. Installed and published integration still 312711f. Local coordination edits remain uncommitted. Ownership released.

2026-12-29T21:55:23+03:00 LAB-063 local implementation complete on local/legion-attach-route 188f9c8. See LABAMAN-SCOPE.md for replay and limitations. Temporary merge tests 84 integration and 26 upstream. Integration HEAD and installation unchanged. No publication or hardware action. Local notes and replay remain uncommitted. Ownership released.

2026-12-29T21:50:38+03:00 LAB-062 replayed 20 cases per handler (312711f, 20cba77, fe1291d) with fixed integration hook. Keep LAB-011. Explicit eDP and non-first saved DP expose redundant requests and a false move marker. See LABAMAN-SCOPE.md and replay_attach.py. No runtime edits, live actions, commit or push. Prior local notes preserved. Ownership released.

2026-12-29T21:42:47+03:00 LAB-061 synced 12 published tips, verified 312711f and ed7d659. No deployment or upstream changes. Kept LAB-011 after isolated replay and a historical skip. See LABAMAN-SCOPE.md. Local coordination edits remain uncommitted. Review LAB-062 before any LAB-060 live run. Ownership released.

2026-12-29T21:35:30+03:00 LAB-058/059 reviewed combined panel ed7d659 and documented the simulated DP rearm limitation. Local AMD automatic attach prototype 20cba77 passed 23 standalone and 81 combined tests. See agent-context/LABAMAN-SCOPE.md. Integration runtime remains 312711f. No deployment, push or live test. PRs #16 and #17 open, no scope reply observed. Next verify the prototype on Legion with separate permission before proposing broader coverage. Existing integration documentation remains uncommitted. Ownership released.

2026-12-29T20:00:27+03:00 LAB-056 passed. Owner confirmed the external monitor stayed dark in Game Mode and returned correctly in KDE. Installed integration 312711f, panel topic ed7d659. Automatic routing restored. No additional sleep or detach test on this revision. Local draft updated. Recheck PR #17 and review the panel diff against the merged routing changes before submission. No new live action or publication approved.

2026-12-29T19:40:36+03:00 LAB-056 installed 312711f with Selfheal, all four hashes verified. Gamescope Z1 eDP-1 120 Hz at 19:34:20. Independent helper logged DP off 19:34:21 and restore 0 at 19:38:10, before Gamescope service stopped at 19:38:11 and KWin started at 19:38:12. KDE rendered on RX, DP On and eDP Off. Automatic preference restored and verified 1002:7590 DP-1,eDP-1. Visual confirmation pending. No new logout approved. Ownership released.

2026-12-29T19:34:19+03:00 LAB-056 installed 312711f, all four files verified. Backups ~/.local/state/egpu-lab056-life.Fqy4x9. One authorized Game Mode transition now with temporary eDP-1. Verify egpu-legion-dp-* service off and restore logs and KDE. Restore automatic mode after KDE by backing up temporary game-screen if still eDP-1. Both preference files originally absent.

2026-12-29T19:23:02+03:00 LAB-056 ed7d659 integrated in 312711f. A transient user service follows the original Gamescope invocation and PID outside its KillMode=mixed group. Real systemd test with fake DRM and a SIGKILLed dummy session logged off then restore 0. Topic 31 and integration 78 Python tests, shell syntax and modetest checks passed. Hardware still on 658b707. No push.

2026-12-29T19:19:05+03:00 LAB-056 installed 658b707 on Bazzite 45.20261228. All four hashes verified after KDE return. At 19:16:33 Gamescope used Z1 eDP-1 120 Hz. Helper PID 2281010 logged DP off at 19:16:34, confirmed by owner photo. At 19:17:37 systemd killed that PID with SIGKILL during Gamescope teardown. No helper restore log. KWin started at 19:17:39. RX rendering, DP On and eDP Off confirmed. Automatic preference restored and hook returned 1002:7590 DP-1,eDP-1. Review independent cleanup before claiming guaranteed restore. No additional logout approved. Ownership released.

2026-12-29T19:16:32+03:00 LAB-056 installed four verified files from 658b707. Backup ~/.local/state/egpu-lab056-install.dGV8ao. Buddy temporarily set eDP-1. Approved one transition now. Check journal for Buddy DP: off and restore, Gamescope and KWin. After KDE return restore automatic selection by backing up the test game-screen only if still eDP-1. Both preference files originally absent.

2026-12-29T19:13:19+03:00 LAB-057 published Gamescope routing at 02e7ed3 and verified https://github.com/denver8989/EGPU-Buddy/pull/17 open for review against master with five commits and four files. Repeated 28 Python tests, syntax checks and modetest shell tests on a simulated merge with fe1291d. No panel changes published. Ownership released. Integration and panel work remain local. LAB-056 installation and live checks need separate approval.

2026-12-29T19:05:24+03:00 LAB-056 implementation a2e56ae on fix/bazzite-legion-panel integrated in 658b707. Explicit eDP preference only, single connected DP on removable RX. Checks Gamescope PID and invocation, panel route and DPMS property. Holds RX DRM master while blanked. Restores on session exit or lost panel if the same connector is still connected. No permanent version installed or pushed. 30 topic and 77 integration Python tests, shell syntax and modetest suite passed. Replayed real journal and modetest with mocked writes. Only the earlier temporary prototype ran on hardware. Keep Gamescope PR at 02e7ed3 separate. Before any authorized install back up and verify both helpers and Selfheal copies. Check explicit panel startup, DP restoration, KDE handoff and Safe Detach separately. Automatic routing was restored before development.

2026-12-29T19:00:38+03:00 LAB-055 passed. Owner confirmed fast, smooth panel startup and DP return with the saved monitor absent at launch. Hardware evidence applies to integration b1aa317. Automatic selection restored. LAB-056 external blanking remains experimental. PR draft updated locally. Before publication recheck upstream and the four-file diff of 02e7ed3. No new push, PR or live action authorized.

2026-12-29T18:58:42+03:00 LAB-055 saved DP test verified in logs. With DP-1 saved and unplugged, Gamescope selected Z1 and eDP-1 at 1920x1200 120 Hz at 18:55:12. Buddy detected DP-1 at 18:56:56. A new Gamescope process selected RX 9060 XT and DP-1 at 1080p144 at 18:56:58. Repeated selections at 18:57:09 had the same PID. KDE started at 18:57:20. Both temporary preference files verified and moved to lab055-game-screen and lab055-game-screen.edid under /var/lib/nvegpu. Automatic mode restored. Visual confirmation pending. No new logout approved. Ownership released.

2026-12-29T18:51:22+03:00 LAB-055 restored automatic routing. Codex inherited NoNewPrivs=1 from a ChatGPT child process. The system manager authorized a one-shot move of the temporary game-screen file to /var/lib/nvegpu/lab056-saved-edp via systemd-run --system --wait --collect. No policy changes. Both preference files absent. Hook dry run selected 1002:7590 DP-1,eDP-1. No new login or installation. Missing saved DP test still pending.

2026-12-29T18:48:48+03:00 LAB-056 trial3 visually confirmed. External monitor dark with Steam visible on the handheld during the 71.45 s hold. Transition flicker unverified. Session-only experiment, no permanent fix. LAB-055 automatic selection still pending. Test eDP-1 pick remains because sudo reported no new privileges. No new session approved.

2026-12-29T18:47:55+03:00 LAB-056 trial3 on 83N6. Gamescope selected Z1 and eDP-1 at 18:45:33. DP turned off at 18:45:39 and stayed off for 71.45 seconds until Gamescope exited. DP restored at 18:46:51 before KWin started at 18:46:52. Both outputs briefly on at 18:46:53. Later KDE DP On and eDP Off. Verify visual behavior during both transitions. No permanent fix installed. Saved eDP-1 remains pending cleanup. Ownership released.

2026-12-29T18:44:07+03:00 LAB-056 owner confirmed monitor went dark and returned showing prior desktop content alongside Game Mode on eDP. Trial explicitly restored DP at 18:37:37. KWin was stopped from 18:37:09 to 18:42:44. Timed DPMS test verified. Session-long blanking and handoff remain untested. Saved eDP-1 still set. No further logout approved.

2026-12-29T18:43:31+03:00 LAB-056 trial2 verified Z1 and eDP-1 at 1920x1200 120 Hz. DPMS on RX DP-1 changed to Off at 18:37:22 and On at 18:37:37, both calls returned zero. Panel stayed On at both observations. Later KDE DP On, eDP Off. Visual result pending. No persistent DPMS change. Temporary eDP-1 preference still needs restoration after tests. Ownership released.

2026-12-29T18:36:17+03:00 LAB-056 first trial stopped before opening DRM. Reading Gamescope environ failed with EACCES. Owner photo confirms desktop frame still visible. User journal verified Z1/card2/eDP-1 for PID 1764784. Prepared ~/.local/state/egpu-dp56.xqdc6Z/trial2.py with journal guard, tested offline. Back in KDE with eDP-1 preference still saved. Another logout requires approval. Ownership released.

2026-12-29T18:30:34+03:00 LAB-055 partial. KWin and Plasma stopped at 18:24:07. Gamescope selected Z1 and eDP-1 at 1920x1200 120 Hz at 18:24:08. Owner photo confirms Steam on panel but prior desktop contents visible on external DP, both outputs enabled and On. KWin only restarted at 18:25:19. Suspect retained frame, exact mechanism unknown. KDE now DP on, eDP off. Temporary eDP-1 pick still present. Restore automatic selection after tests. No further logout approved.

2026-12-29T18:24:07+03:00 LAB-055 approved Game Mode transition with DP connected. Both user hooks match b1aa317, backup ~/.local/state/egpu-screen-55.dsyeX0. Buddy saved eDP-1 and preflight selected 1002:15bf eDP-1. Verify actual Gamescope route after this timestamp and ask about Steam visibility. Original game-screen and game-screen.edid absent. Restore automatic selection after tests. No approval for another logout.

2026-12-29T18:18:03+03:00 LAB-054 combined LAB-003 and LAB-051 in 02e7ed3, integrated in b1aa317. Three new tests failed before the change. All 13 routing suite tests, 28 Python tests on the simulated merge with fe1291d, shell syntax and modetest checks, and 72 integration tests passed. Saved choices tested offline only. No installation or push. Ownership released. The topic is one commit ahead of origin. Integration retains the separate backlight helper and untracked .codegraph/. Review the four-file diff before submission. Use gh CLI after approval.

2026-12-29T18:10:49+03:00 LAB-053 published only fix/bazzite-kde-monitor-return at 67ca8ed. Verified https://github.com/denver8989/EGPU-Buddy/pull/16 open for review against master with two files. No system changes. Ownership released. For future approved submissions use gh pr create as Labaman. The connector returned 403 for upstream PR creation. Git HTTPS push worked with the command-scoped gh auth git-credential helper. Integration remains local. Next review Gamescope separately.

2026-12-29T18:03:34+03:00 LAB-052 prepared the LAB-048 PR draft using LAB-047 hardware results. Both remote master refs matched fe1291d. Clean topic 67ca8ed passed diff check, bash syntax, 18 Python tests and the modetest shell suite. No code change, live action, push or PR. Ownership released. Integration was 20 commits ahead before this documentation change. Leave untracked .codegraph/ alone. Await permission to push only fix/bazzite-kde-monitor-return and open the PR. T4 and Gamescope are separate.

2026-12-29T17:02:22+03:00 LAB-047 completed all nine scenarios on 83N6. T7 passed with LAB-051 (6ee4ddc). Cold boot c9f2fb19 with AG02 attached and DP unplugged showed the Bazzite logo and Steam on the panel, followed by a successful KDE transition. Gamescope selected Z1 Extreme and eDP-1 at 16:02:13. KWin rendered on Z1 with eDP enabled and on. RX 7590 remained enumerated. T4 remains a separate observation. After DP returned, the external display worked at 1080p144 while KWin continued rendering on Z1. The cause remains unconfirmed. No further cold boot pending. Review T4 independently before changing KDE policy.

2026-12-29T16:00:57+03:00 LAB-047 T5 and T6 passed on 6ee4ddc. Owner confirmed Steam appeared quickly on the panel and backlight went fully off after DP returned. T7 cold start authorized after the fix. Pre-poweroff checkpoint, boot 623f77b0. Ownership released. Owner will unplug only DP after poweroff. Verify new boot, first session and its DRM and renderer before assessing T7. Check the Plasma login drop-in and report actual startup mode.

2026-12-29T15:59:50+03:00 LAB-051 installed 6ee4ddc. T5/T6 telemetry confirmed Z1 eDP then RX DP and eDP Off. Await visual feedback before T7. Ownership released.

2026-12-29T15:55:09+03:00 LAB-047 owner confirmed T5 failed (black backlit panel, no Steam UI) and T6 partially recovered (external image, black panel still lit). T7 pending separate poweroff consent.

2026-12-29T15:54:06+03:00 LAB-047 T3–T6 measured. KDE started on Z1 and kept it after DP return. Gamescope selected RX with a virtual screen until DP returned. See LABAMAN. Await owner observations and separate cold start approval. Ownership released. Temporary lab047-final expires at 16:46 MSK or shutdown.

2026-12-29T15:42:07+03:00 LAB-050 passed one KDE Safe Detach and USB4 reconnect on 089ddf4 with the upstream 0.7.324 KWin helper. RX card1 to Z1 to RX card0, internal pin cleared, DP 1080p144 restored. Ownership released. PR #15 follow-up available locally. Temporary lab048-monitor expires around 15:49 MSK.

2026-12-29T15:40:07+03:00 LAB-047 T8/T9 passed on 089ddf4. DP absent for about 66 seconds, RX rendering on internal panel. Monitor restored at 1080p144. Buddy skipped logout at 15:37:20 MSK. KWin PID 12052 persisted through 15:39:51. Ownership released. Next KDE Safe Detach with owner approval. Temporary lab048-monitor expires around 15:49 MSK.

2026-12-29T15:23:23+03:00 LAB-047 T1/T2 passed on the installed 089ddf4 build. At 15:20:27 MSK Buddy logged “KWin already rendering on card1, skipping logout for DP-1”. KWin PID 12052 and session 3 persisted past 150 seconds. No logout request. Ownership released. Next check a sustained DP disconnect before KDE Safe Detach. Temporary lab048-monitor expires around 15:49 MSK.

2026-12-29T15:09:53+03:00 LAB-049 installed local integration 089ddf4 (0.7.324) with owner approval. Verified ten SHA-256 matches and the backup, running and saved kernel arguments, active recorder and RX renderer. Ownership released. Next LAB-047 with a fresh docked boot and absent moved marker. Obtain approval before reboot or session tests. Test monitor return before Safe Detach. No jobs running.

2026-12-29T15:06:07+03:00 LAB-048 integrated upstream fe1291d and separate KDE monitor return fix 67ca8ed in 8812673. Offline checks passed. The live predicate matched the active RX desktop. Hardware cycle pending under LAB-047. Ownership released. PR #15 merged. See LABAMAN for exact helper comparison. Next check monitor return with a fresh docked login before a detach creates the moved marker. Require saved work and separate approval for deployment and live cycles.

2026-12-29T11:57:42+03:00 LAB-047 paused after a confirmed unintended Buddy logout on monitor return in KDE. Owner reported Konsole blocked logout and no manual exit. Save work before any further display test. Next reproduce the redundant KDE attach offline. No runtime edits or installation. The temporary read-only display monitor expires around 12:19 MSK. No further live tests authorized.

2026-12-29T11:22:53+03:00 LAB-045 submitted [PR #15](https://github.com/denver8989/EGPU-Buddy/pull/15) from Labaman:fix/bazzite-kwin-env at ad84b77 against master at e40f89e. Verified open for review, two files and exact draft body. No branch push or installation. Ownership released. No running jobs. Await review. No further submissions authorized.

2026-12-29T11:21:29+03:00 LAB-042 and LAB-043 completed. Local, fork and upstream master matched e40f89e (0.7.323). PR #14 merged at 0382427. Integration c907d23 added version and documentation only. Offline tests passed. No installation, push or new PR. Ownership released. No running jobs. Next candidate is the existing KWin topic ad84b77. Recheck refs before submission. The installed baseline remains unchanged.

2026-12-29T11:12:51+03:00 LAB-041 adopted local/legion-base 7a01921 in integration commit c6c2035. Keep all eight fixes including Flight Recorder. Retired the profile switches. Offline validation only. No installation or publication. Ownership released. No running jobs. Next review installation, update, Selfheal and removal offline. Keep the installed configuration and both historical worktrees intact.

2026-12-29T10:41:59+03:00 LAB-040 checked mixed detector versions offline. Keep 7a01921 as the daily candidate. Leave 72028e3 isolated. No installation or publication. Ownership released. No running jobs. If revisiting device detection, test partial upgrades before changing either consumer.

2026-12-29T10:37:59+03:00 LAB-038 submitted [PR #14](https://github.com/denver8989/EGPU-Buddy/pull/14) from Labaman:fix/bazzite-modetest at 55f62d8 against master at 4ae6d0d. Verified open, ready for review, four files and approved text. No attachment, branch push or merge. Ownership released. No jobs running. Await review. No other PRs authorized. Coordination notes remain local.

2026-12-29T10:35:35+03:00 LAB-038 prepared the first PR locally. See LABAMAN-PR-DRAFTS.md. Verified 55f62d8 against 4ae6d0d, 42 simulated checks, Zenity on Xvfb and package ownership. No installation, push or GitHub submission. Ownership released. Await explicit submission instructions. Recheck refs before sending. Integration notes remain uncommitted. No running jobs.

2026-12-29T10:32:03+03:00 LAB-039 completed the device audit. Prototype local/legion-detect 72028e3 on c632257. Detector selftests, 57 Python tests, shell syntax and installer tests passed. Real detection only. No installation, merge or publication. Ownership released. Keep the two detector consumers together with their matching helper. See LABAMAN.md for four remaining direct gates and caveats. Local coordination notes remain uncommitted. No running jobs. LAB-038 remains available for modetest.

2026-12-29T10:26:25+03:00 LAB-037 completed local/legion-minimal c632257 on 4ae6d0d. Reduced build passed 57 Python tests and the installer suite. Two separate desktop recorder cases require the optional fix retained in 7a01921. See LABAMAN.md. No deployment or publication. Ownership released. Local worktrees for both candidates are clean. LAB-035 through LAB-037 integration notes remain uncommitted. No jobs running. Next review the independent modetest topic against current upstream before any submission. No publication or hardware action authorized.

2026-12-29T10:21:54+03:00 LAB-036 completed the local candidate at local/legion-base 7a01921 from 6170121. 61 Python tests and the modetest shell suite passed. Read-only checks on the Legion passed. No install, merge, reboot, push or PR. Ownership released. Candidate worktree EGPU-Buddy-legion-base is clean. LAB-035/036 integration notes remain local and uncommitted. No jobs running. Next proposed step is LAB-037 per integration_eGPU.md.

2026-12-29T01:06:29+03:00 LAB-035 recorded the December 29 primary Legion configuration and cold start. See integration_eGPU.md and LABAMAN.md. Local documentation only. No installation, repeat hardware cycle or publication. Six local files remain uncommitted. No known breakage or running jobs. Next proposed review is LAB-036 on the profile layer. No further actions authorized. Ownership released.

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

2026-12-28T16:08:29+03:00 LAB-012 pre-poweroff checkpoint. Owner authorized one docked poweroff after saving work. Treat authorization as consumed. Cold start reviewed above. Long sleep and touch deferred by owner. Bazzite Deck 45.20261228, profile C, KDE on RX, DP-7 On, eDP Off, Waydroid stopped. Shutdown service active and three teardown hashes matched. Ownership released.

2026-12-28T16:03:54+03:00 LAB-009. Two owner-operated Horizon cycles passed on 51c711b, profile C. First wake coincided with mouse movement. Second wake used the power button with keyboard and mouse untouched. Neither reported as spontaneous. Long sleep and touch remain pending. Ownership released.

2026-12-28T14:17:09+03:00 LAB-009 idle sleep passed on 51c711b with profile C. Owner confirmed a button wake, normal operation and manual return to KDE. The owner subsequently performed two Horizon cycles. Ownership released.

2026-12-28T14:11:51+03:00 LAB-008 passed the idle Game Mode round trip on 51c711b, profile C. RX to Z1 and back to RX. Two PCI bridge power errors at physical disconnect. Owner confirmed normal colors on reconnect and a fully dark internal panel. LAB-018 did not recur in this cycle. Idle sleep subsequently tested. Ownership released.

2026-12-28T14:08:38+03:00 LAB-007 passed on 51c711b. One approved KDE cycle returned KWin from RX to Z1 and back to RX at 1080p144. Waydroid stopped. LAB-008 subsequently completed. Ownership released.

2026-12-28T14:06:16+03:00 LAB-016 verified on the owner-run Horizon Zero Dawn Remastered to KDE Wayland transition. The recorder kept its PID and continued RX sampling. KDE cycle recorded in LAB-007. Ownership released.

2026-12-28T13:10:21+03:00 LAB-030 complete. Owner approved 17 replacements and a recorder restart. Installed the 51c711b runtime on Bazzite Deck 45.20261228. All 25 audited hashes matched. Owner subsequently ran the LAB-016 transition. Ownership released.

LAB-031. Published integration through 3e531aa and seven updated topics to Labaman/EGPU-Buddy. Verified all nine topic tips. Ownership released. LAB-029 complete. Session hook protection, NV dialog exclusions and scoped DMA, recorder and panel checks passed on review/eight 6170121 and integration 51c711b. Installation recorded in LAB-030. Ownership released.

The modetest screenshot is local. Check remote tips before publication. Leave .codegraph/ untracked.

- LAB-019, LAB-020, LAB-021 and the local portion of LAB-016 are complete. Eight drafts are in agent-context/LABAMAN-PR-DRAFTS.md. Start with fix/bazzite-modetest. Claim new tasks before editing. Never submit the integration branch upstream.
- LAB-030 installed the updated files. Previous session tests cover earlier revisions. No outstanding authorization for host changes, PRs, pushes, workflows or releases. Upstream agent sessions were not inspected.
- Profiles remain experimental. See LAB-009, LAB-014, LAB-015, LAB-017 and LAB-018 for pending checks. Keep the load test separate and do not resume it automatically.
- The owner requested English for all repository material. Use the user's language in chat. The public fork still defaults to master. Select integration/legion-go-s to see the combined changes.

---

## Upstream records for reference only

# EGPU Buddy — shared handoff

Read this first, then `agent-context/ACTIVE_TASK.md`, `AGENTS.md`, and `CLAUDE.md`.

## Checkpoint — 2026-12-03 (Claude remote session_01VL2HtjLTr9tZCDReBmPqeS)

- EGPU-QAMTABDUP (Czeladnik's sidebar of plug/GPU icons, optional QAM tab on) fixed; EGPU-BZ45 (1khanfusion, Bazzite: /usr/local hidden, likely by a new easyanticheat_eos system extension) diagnosed + Bazzite-only diagnostics added. Both on master as 0.7.316, NOT released (owner not asked yet; Actions workflow only on request). Details in the ledger. Stand-in tested only.
- Nothing broke; no live machine touched (remote session). No ownership retained. Other sessions' tasks untouched.

## Checkpoint — 2026-11-30 (Claude on-device session_01Xtj5c2GBYWmjUXykQ3KMuT)

- RELEASED 0.7.310 (SteamOS 620 driver base paths: driver lost every restart, issue #11; boot-enumerate never unbinds an in-use GPU) and 0.7.311 (Decky pre-release repair installed stable Decky: shared installer picks by file name). Both stand-in tested only.
- EGPU-GPUKEEP on master 78b042c, NOT released, waiting for the owner's OK on the preview. Ledger has the test status and next steps.
- Owner to confirm: keep the 0.7.310 in-use guard on every setup (reference-path bug in a shared script); reply on issue #11 still to post.
- Nothing broke; no live machine changes beyond reading logs. No ownership retained.

## Checkpoint — 2026-11-23 (Claude remote session_01VL2HtjLTr9tZCDReBmPqeS)

- EGPU-ALREADYINSTALLED: the .run front end and get-egpu-buddy.sh detect an existing install (owner request: a user ran all 3 install methods). RELEASED as 0.7.309 on 2026-11-23 through the Actions workflow (owner asked: LG2 offline; 34 s run). install.sh, plugin, selfheal, updater untouched. Stand-in tested only. Details + one pre-existing bug found (front end VERSION overwritten by /etc/os-release on Bazzite, not fixed) in the ledger.
- Nothing broke; no live machine touched (remote session). No ownership retained. Other sessions' open tasks (EGPU-TVDSC stopped by owner, etc.) untouched.

## Checkpoint — 2026-11-18 evening (Claude on-device session 8fc08078)

- EGPU-STUCKLOGO SOLVED + released as 0.7.305 (includes all of unreleased 0.7.304; owner chose to fix before releasing). Cause: Steam menu fix library's dlsym hook ahead of Steam's gameoverlayrenderer.so in game launches breaks the overlay's close()/read() hooks -> SLR _v2-entry-point hangs in its first $(...). Fix: library drops itself from LD_PRELOAD in game launches (SteamAppId/SteamGameId). Verified live on owner LG2 (menu fix on: Big Art menu ok, Cyberpunk + another game launched). Details in ledger.
- Plugin no longer re-offers the menu fix after a manual off (steam-ui-fix.off marker).
- Open: Cyberpunk-only GPU hang on owner LG2 (Xid 109/31, DLSS MFG x3); DLSSFrameGen turned off in its UserSettings.json (backup kept) as a test, result pending. Mod Maniac toggle hardware check (0.7.304 feature) still to do on the LG2.
- Live actions: replaced ~/.local/lib/nv-egpu-buddy/steam-ui-fix/{libegpu-steam-ui.so,pl/lib/...} + ~/.local/bin/egpu-steam-ui-fix before the release; killed Steam's frozen webhelper GPU process once and restarted Game Mode via egpu-gamemode-switch (after the Cyberpunk Xid). Nothing broke. No ownership retained.

## Checkpoint — 2026-11-18 late (Claude remote session_01VL2HtjLTr9tZCDReBmPqeS) — FOR THE ON-DEVICE CLAUDE

- 0.7.304 is on master (897e22d + this ledger commit), NOT released. Owner said "ok release that". The remote session built and verified it (checksums, new files inside) but may not create GitHub releases. DO: `git pull`, `./release-local.sh` (tree clean, no container rebuilds needed: prebuilt IDs match 0.7.303), verify v0.7.304.
- 0.7.304 contents: XG Mobile fan mode on every attach; report: running game launch with full command lines, DRM clients/framebuffers at a failed Ally desktop detach, gamescope versions no longer masked; NEW Extras toggles "Mod Maniac diagnostic help" (other Decky plugins off via Decky's disabled_plugins, exact restore, recommendations) and "Silver Player rank" (cosmetic). Mod Maniac is stand-in tested only: flip it once on the LG2 after the release (plugins must come back when turned off; ~/homebrew/settings/loader.json "disabled_plugins"; record /var/lib/nvegpu/mod-maniac.json).
- NEW, top priority: owner reproduces the never-ending Steam logo on game launch in Game Mode on the LG2. See ledger EGPU-STUCKLOGO for evidence, the A/B order and the candidate fix. Diagnose live, read-only first.
- Open (Ally): desktop Safe Detach leaves nvidia_drm loaded (regression, cause unknown; 0.7.303 guard asks for a restart). Waiting for SilverplayerX's report on 0.7.304.
- Nothing broke; no live machine touched by the remote session. No ownership retained.

## Checkpoint — 2026-11-18 (Claude remote session_01VL2HtjLTr9tZCDReBmPqeS)

- SilverplayerX 0.7.303 reports 7UJ5MF (game stuck on logo, eGPU Game Mode) + R3ZRC5 (desktop/reattach). Findings in the ledger entry of 2026-11-18. Main lead: the Steam menu fix (STEAM_RUNTIME_STEAMRT override, NVIDIA route only) is in the stuck launch's path; unproven, tester asked to turn it off.
- 0.7.304 on master (dec828d), NOT released (no gh login in the remote container; Actions minutes saved): XG Mobile fan mode sent on every attach; report lists the running game launch with full command lines. Release with ./release-local.sh on the owner's machine.
- Later the same day: owner said the tester never needed a restart between desktop detach and attach before -> treated as a regression (cause unknown; 0.7.304 logs DRM clients/framebuffers at a failed desktop detach). Owner asked for "Mod Maniac diagnostic help" (Extras toggle): built into 0.7.304, see its ledger entry; stand-in tested only.
- Nothing broke; no live machine touched (remote session: owner machine and local Claude state unverified). No ownership retained.

## Checkpoint — 2026-11-17 (Codex helmet-v2-full-20261117)

- Owner approved v2 helmet audition (“yeah use that”). Rebuilt BOTH full helmet narrations using the exact approved approach: Qwen with supplied spoken reference, Seed-VC conversion to that reference, speech pace baked at 0.9025, complete actual new Breathing.m4a (5.589 s) at NATIVE speed. No extra helmet filters. Existing jokes/text preserved.
- EGPU: 991.954 s, 40 chapters, 14 complete breath clips, minimum interval 56.537 s. NV: 330.410 s, 13 chapters, 5 complete breath clips, minimum interval 56.956 s. Both fit existing 1200 s music beds, including EGPU intro. New breath waveform preserved; encoded correlation >0.997 with actual recording. All 53 final sections pass text checks; four slower technical/credit/safety sections reviewed, no pauses over 2 s.
- IMPORTANT: new helmet mode playbackRate=1 because 0.9025 speech pace is already baked into its audio; this keeps breathing at native speed. Do NOT apply the former global 0.9025 slowdown again. Controller reads per-mode playbackRate, defaults to 1. Scene/caption/chapter timing follows new full audio.
- Author/radio audio and mode data byte/semantic hashes unchanged; App Author remains default, music -12 dB/all six choices retained. Local browser passes all 3 voices, audio for both players, voice switching/current slide, music, default/reload and mutual pause. Late-track playback has no repeated sync seeks and <0.13 s drift. gh-pages a846b82 deployed successfully; live browser checks passed new helmet audio for BOTH players, all 3 voice modes, all 6 music choices, same-slide switching, pause handoff and author default/reload. No JS/asset errors.
- No app/hardware changes or breakage observed; no ownership retained or unpushed media work. Local provenance/checks: Desktop/EGPU-Buddy-Voice-Experiments/helmet-v2-tracks/, generate_helmet_v2_sources.py, assemble_helmet_v2.py and integrate_helmet_v2.py. Private spoken reference stays local; actual breathing is included only as authorized in the combined generated tracks.

## Checkpoint — 2026-11-17 (Codex radio-host-20261117)

- Radio-host voice and adjusted daft jokes added to BOTH full presentations as optional radio mode; owner approved preview. Published gh-pages 0a5b9c4; public browser checks passed all three modes/audio/scripts, six music choices, pause handoff, author default/reload and synchronization, no asset/JS errors. Author audio unchanged, helmet still 0.9025, music -12 dB. All 53 radio sections passed transcript/integrity checks; GPU-list pace outlier reviewed as spelled model names.
- Separate helmet sample request: first Qwen clone + OLD breath preview was rejected as unlike references. Do NOT use it. Actual new Breathing.m4a now received (5.589 s); new v2 audition uses full real breath at native speed, then Seed-VC conversion to short supplied spoken voice reference, paced 0.9025. Native sample: Desktop/EGPU-Buddy-Voice-Experiments/helmet-new-sample/helmet-new-reference-v2.mp3 (16.720 s). Words checked; likeness needs owner review. No full helmet audio/breath changes published.
- No app/hardware changes or breakage observed; no ownership retained. Next: review revised helmet audition before any full voice replacement. Raw/private references remain local; generated radio speech/scripts only published. Seed-VC dependencies/models and minor compatibility edits are isolated in helmet-new-sample/, existing TTS environment not modified.

## Checkpoint — 2026-11-17 (Codex author-delivery-20261117)

- Owner explicitly approved the new delivery-trial approach for both full App Author narrations, then stressed natural talking speed. Generated 40 EGPU + 13 NV sections with the same earlier narration performance context plus corrected speaker embedding; no speed filtering. Sentence pauses retained, 0.28 s chapter gap; private reference remains local.
- All 53 sections passed transcription checks and pace review (118–189 words/minute; technical lists affect this measure). Whole-track integrity checks prove chapter samples preserved with no clipping/truncation. EGPU speech 727.280 s; NV speech 225.160 s. Scene/caption timings updated; App Author remains default. Helmet 0.9025 and music -12 dB preserved.
- Local browser passed modes, six music choices, labels/default, sync and mutual pause. Late-track playback at normal rate had no repeated seeking and <0.11 s drift in both players. gh-pages 8d93ca9 deployed successfully; public browser checks passed new narration audio/timing, default/reload, both modes, six music choices and playback handoff with no asset/JS errors. Full speech follows the approved trial approach; subjective naturalness is ultimately the owner's judgment.
- No app/hardware changes, no breakage observed. Public verification complete; no ownership retained. Local provenance and checks: Desktop/EGPU-Buddy-Voice-Experiments/author-delivery-tracks/ and generate_author_delivery.py. No raw voice references uploaded.

## Checkpoint — 2026-11-17 (Codex mix-20261117)

- Owner requests another 5% helmet slowdown and slightly louder music. gh-pages 35921ba sets helmet rate 0.9025, music +2 dB (-12 dB); synchronized scene/caption timing and pitch preservation. Local playback checks passed both presentations, modes, all six tracks and gain.
- Natural audio remains unchanged. Owner said “ok fo updated author voice”; pending clarification asks whether to apply the new delivery trial to full narration for both. Do not silently replace based on ambiguous wording while question is pending.
- No app/hardware changes or retained ownership. No breakage observed. GitHub deployment succeeded and the public page passed the same browser checks, including new gain and helmet rate; no JS/asset errors.

## Checkpoint — 2026-11-17 (Codex voice-pacing-20261117)

- Owner asked for App Author voice and Helmet voice daft presentation labels; renamed across both presentations. Helmet slowed 5% with pitch preserved, narration scene/caption timing scaled. Natural speed remains unchanged: owner clarified corrected accent lost natural delivery, emphasis and pauses.
- A short delivery-preview/ trial compares earlier performance context with corrected speaker embedding against both prior versions. Full natural audio NOT replaced; subjective approval pending. Raw voice reference stays local. Local playback/mode/music checks passed, generated trial transcription complete. Published gh-pages cc87aa0; public player checks passed both modes, labels, helmet speed/pitch, all six music choices and pause handoff with no asset/JS errors. Delivery comparison URL returns HTTP 200.
- Nothing broke on the live machine; no app/runtime/hardware work or retained ownership. Next: review short trial before any full narration replacement.

## Checkpoint — 2026-11-16 (Codex voice-default-correction-20261116)

- Owner clarified the corrected natural voice must be DEFAULT, with the helmet voice and fun notes OPTIONAL. Full natural narration generated from the approved new reference for both presentations; the private reference recording itself stays local.
- gh-pages b988199 updates the main presentation URL and helmet-preview/: visible Narration voice selector, separate timing/scripts/audio per mode, all six music choices, natural on reload. Local browser checks passed every mode/music switch and playback handoff; 53 natural chapters passed transcription checks. Public deployed-player checks passed: natural default and reload, optional helmet, current-slide preservation, all six music choices, and mutual pause; no JavaScript or asset errors.
- No app code, hardware, services or release changes; no task ownership retained. Previous helmet-only preview was a scope misunderstanding, now corrected.

## Checkpoint — 2026-11-16 (Codex helmet-preview-20261116)

- Approved helmet character editions for both presentations are at https://denver8989.github.io/EGPU-Buddy/helmet-preview/, separate from the main landing page. Added five owner-supplied background options alongside SciFi, with six-second loop crossfades, shared selectors, and separate narration. Full breathing cycles are spaced at longer chapter breaks.
- Media-only gh-pages commits: 85df1e1 and 6903080. No app code, driver, services, GPU/display state, or releases changed. Nothing broke on the live machine. The private new natural-voice reference stays local and separate; only generated character speech and previously public demo speech are in this preview.
- The earlier local file link failed for the remote user; use the web URL above. No task ownership retained. Other app/tester tasks remain untouched.

## Checkpoint — 2026-11-10 (Codex banner-publish-20261110)

- Owner approved replacing the old repository banner with the animated gear banner. README now uses docs/assets/gear-playground.gif (18-second infinite loop, centered opening labels). Documentation/media only; nothing broke or changed on the live machine.
- Work prepared in an isolated checkout from origin/master; no unrelated code included. No task ownership retained. Prior waiting tasks remain in the ledger.


## Checkpoint — 2026-11-10 (Claude, session 43bbea5e)

- Released 0.7.251 (6912dbb, run 42738108610, v0.7.251 verified). EGPU-001 done; EGPU-002 waiting for Ming's report. No task ownership retained. Nothing broke; no live machine changes.

## Checkpoint — 2026-11-10, Asia/Tokyo

- Last writer: Codex, persistent counterpart chat `01a1c2fe-3ae3-7ef0-a7c3-0e4871d91c7c`. No task ownership is retained after this turn.
- Work done: established this repo's shared startup, task ledger, and transfer rules. No runtime code, installed files, services, GPU/display state, or Claude process changed.
- What broke: none observed. Coordination is a documented protocol; it cannot force an agent that ignores its startup instructions to comply.
- Important existing work: local `master` contains `a3feb2d`, the AMD/Titan Ridge CEC fix. At catch-up, GitHub master was `1c6c0a0`, latest published release `v0.7.250`, and `VERSION` was `0.7.250`. Recheck before publishing. The coordination publication must not publish this pending code accidentally.
- Next product action: task EGPU-001, release 0.7.251, already approved in Claude. This coordination request has not executed that release.
- Claude identity: desktop launcher `Legion-Go-2-Claude.desktop` -> `/home/deck/claude-rc-attach.sh`; existing tmux session `claude-rc`; transcript `/home/deck/.claude/projects/-home-deck/43bbea5e-9a14-4f45-a79a-d7a91173133e.jsonl`. These are local-only references, not remote-accessible files.
- Claude last observed paused at its usage limit after the owner's `yes` to 0.7.251. Its input line also showed `release it`, not submitted. Never submit it or assume a later resume has done nothing: read-only capture and check git/GitHub again.
- Hardware state: not probed or modified by this coordination work. Prior memory is not a current hardware measurement. Do not update the owner's machine while away or run detach/display tests to validate documentation.
- Historical context: local Claude memory is extensive and contains superseded claims. Recent actionable items are in the ledger; older-history reconciliation remains explicitly open as EGPU-010. Raw private history is not published.

Both agents must update these files before stopping so unfinished work and prior approvals survive the next switch.
