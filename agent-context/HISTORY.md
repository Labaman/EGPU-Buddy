# Coordination history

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

2026-12-29T20:00:27+03:00 LAB-056 passed. Owner confirmed the external monitor stayed dark in Game Mode and returned correctly in KDE. Installed integration 312711f, panel topic ed7d659. Automatic routing restored. No additional sleep or detach test on this revision.

2026-12-29T19:40:36+03:00 LAB-056 installed 312711f with Selfheal, all four hashes verified. Gamescope Z1 eDP-1 120 Hz at 19:34:20. Independent helper logged DP off 19:34:21 and restore 0 at 19:38:10, before Gamescope service stopped at 19:38:11 and KWin started at 19:38:12. KDE rendered on RX, DP On and eDP Off. Automatic preference restored and verified 1002:7590 DP-1,eDP-1. Visual confirmation pending. No new logout approved. Ownership released.

2026-12-29T19:23:02+03:00 LAB-056 ed7d659 integrated in 312711f. A transient user service follows the original Gamescope invocation and PID outside its KillMode=mixed group. Real systemd test with fake DRM and a SIGKILLed dummy session logged off then restore 0. Topic 31 and integration 78 Python tests, shell syntax and modetest checks passed. Hardware still on 658b707. No push.

2026-12-29T19:19:05+03:00 LAB-056 installed 658b707 on Bazzite 45.20261228. All four hashes verified after KDE return. At 19:16:33 Gamescope used Z1 eDP-1 120 Hz. Helper PID 2281010 logged DP off at 19:16:34, confirmed by owner photo. At 19:17:37 systemd killed that PID with SIGKILL during Gamescope teardown. No helper restore log. KWin started at 19:17:39. RX rendering, DP On and eDP Off confirmed. Automatic preference restored and hook returned 1002:7590 DP-1,eDP-1. Review independent cleanup before claiming guaranteed restore. No additional logout approved. Ownership released.

2026-12-29T19:13:19+03:00 LAB-057 published Gamescope routing at 02e7ed3 and verified https://github.com/denver8989/EGPU-Buddy/pull/17 open for review against master with five commits and four files. Repeated 28 Python tests, syntax checks and modetest shell tests on a simulated merge with fe1291d. No panel changes published. Ownership released.

2026-12-29T19:05:24+03:00 LAB-056 implementation a2e56ae on fix/bazzite-legion-panel integrated in 658b707. Explicit eDP preference only, single connected DP on removable RX. Checks Gamescope PID and invocation, panel route and DPMS property. Holds RX DRM master while blanked. Restores on session exit or lost panel if the same connector is still connected. No permanent version installed or pushed. 30 topic and 77 integration Python tests, shell syntax and modetest suite passed. Replayed real journal and modetest with mocked writes. Only the earlier temporary prototype ran on hardware.

2026-12-29T19:00:38+03:00 LAB-055 passed. Owner confirmed fast, smooth panel startup and DP return with the saved monitor absent at launch. Hardware evidence applies to integration b1aa317. Automatic selection restored. LAB-056 external blanking remains experimental.

2026-12-29T18:58:42+03:00 LAB-055 saved DP test verified in logs. With DP-1 saved and unplugged, Gamescope selected Z1 and eDP-1 at 1920x1200 120 Hz at 18:55:12. Buddy detected DP-1 at 18:56:56. A new Gamescope process selected RX 9060 XT and DP-1 at 1080p144 at 18:56:58. Repeated selections at 18:57:09 had the same PID. KDE started at 18:57:20. Both temporary preference files verified and moved to lab055-game-screen and lab055-game-screen.edid under /var/lib/nvegpu. Automatic mode restored. Visual confirmation pending. No new logout approved. Ownership released.

2026-12-29T18:51:22+03:00 LAB-055 restored automatic routing. Codex inherited NoNewPrivs=1 from a ChatGPT child process. The system manager authorized a one-shot move of the temporary game-screen file to /var/lib/nvegpu/lab056-saved-edp via systemd-run --system --wait --collect. No policy changes. Both preference files absent. Hook dry run selected 1002:7590 DP-1,eDP-1. No new login or installation. Missing saved DP test still pending.

2026-12-29T18:48:48+03:00 LAB-056 trial3 visually confirmed. External monitor dark with Steam visible on the handheld during the 71.45 s hold. Transition flicker unverified. Session-only experiment, no permanent fix. LAB-055 automatic selection still pending. Test eDP-1 pick remains because sudo reported no new privileges. No new session approved.

2026-12-29T18:47:55+03:00 LAB-056 trial3 on 83N6. Gamescope selected Z1 and eDP-1 at 18:45:33. DP turned off at 18:45:39 and stayed off for 71.45 seconds until Gamescope exited. DP restored at 18:46:51 before KWin started at 18:46:52. Both outputs briefly on at 18:46:53. Later KDE DP On and eDP Off. Verify visual behavior during both transitions. No permanent fix installed. Saved eDP-1 remains pending cleanup. Ownership released.

2026-12-29T18:44:07+03:00 LAB-056 owner confirmed monitor went dark and returned showing prior desktop content alongside Game Mode on eDP. Trial explicitly restored DP at 18:37:37. KWin was stopped from 18:37:09 to 18:42:44. Timed DPMS test verified. Session-long blanking and handoff remain untested. Saved eDP-1 still set. No further logout approved.

2026-12-29T18:43:31+03:00 LAB-056 trial2 verified Z1 and eDP-1 at 1920x1200 120 Hz. DPMS on RX DP-1 changed to Off at 18:37:22 and On at 18:37:37, both calls returned zero. Panel stayed On at both observations. Later KDE DP On, eDP Off. Visual result pending. No persistent DPMS change. Temporary eDP-1 preference still needs restoration after tests. Ownership released.

2026-12-29T18:36:17+03:00 LAB-056 first trial stopped before opening DRM. Reading Gamescope environ failed with EACCES. Owner photo confirms desktop frame still visible. User journal verified Z1/card2/eDP-1 for PID 1764784. Prepared ~/.local/state/egpu-dp56.xqdc6Z/trial2.py with journal guard, tested offline. Back in KDE with eDP-1 preference still saved. Another logout requires approval. Ownership released.

2026-12-29T18:30:34+03:00 LAB-055 partial. KWin and Plasma stopped at 18:24:07. Gamescope selected Z1 and eDP-1 at 1920x1200 120 Hz at 18:24:08. Owner photo confirms Steam on panel but prior desktop contents visible on external DP, both outputs enabled and On. KWin only restarted at 18:25:19. Suspect retained frame, exact mechanism unknown. KDE now DP on, eDP off. Temporary eDP-1 pick still present. Restore automatic selection after tests. No further logout approved.

2026-12-29T18:24:07+03:00 LAB-055 approved Game Mode transition with DP connected. Both user hooks match b1aa317, backup ~/.local/state/egpu-screen-55.dsyeX0. Buddy saved eDP-1 and preflight selected 1002:15bf eDP-1. Verify actual Gamescope route after this timestamp and ask about Steam visibility. Original game-screen and game-screen.edid absent. Restore automatic selection after tests. No approval for another logout.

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
