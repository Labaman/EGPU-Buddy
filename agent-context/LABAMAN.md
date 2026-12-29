# Labaman fork — Legion Go S

2026-12-29T17:02:22+03:00 LAB-047 completed all nine scenarios on 83N6. T7 passed with LAB-051 (6ee4ddc). Cold boot c9f2fb19 with AG02 attached and DP unplugged showed the Bazzite logo and Steam on the panel, followed by a successful KDE transition. Gamescope selected Z1 Extreme and eDP-1 at 16:02:13. KWin rendered on Z1 with eDP enabled and on. RX 7590 remained enumerated. T4 remains a separate observation. After DP returned, the external display worked at 1080p144 while KWin continued rendering on Z1. The cause remains unconfirmed. Both installed session hook copies matched SHA-256 f4354332568977f3ef3d8c1f56b27854589255268e02a4cfeca72458eaaa32c7. No link down, GPU reset, ring timeout or Thunderbolt disconnect matched the kernel log at inspection.

2026-12-29T16:00:57+03:00 LAB-047 T5 and T6 passed on 6ee4ddc. Owner confirmed Steam appeared quickly on the panel and backlight went fully off after DP returned. T7 cold start authorized after the fix. Pre-poweroff checkpoint, boot 623f77b0. Ownership released.

## LAB-051

29 December 2026 MSK, Bazzite 45, 83N6, RX 9060 XT. Owner confirmed manual return to KDE after the original T6. Prioritized correction before T7. Regression reproduced with empty route on the previous hook. Local 6ee4ddc passed 70 Python tests and shell syntax. With approval, updated the user hook and Selfheal copy, verified both against source. Backup ~/.local/state/egpu-lab051.hxfC06BV.

At 15:58:10 Gamescope selected Z1, card2 and eDP-1. DP returned at 15:58:44. Buddy dropped an old moved marker, switched Gamescope and reported success. At 15:58:47 the new compositor selected RX card0 and DP-1. The existing helper held eDP disabled and Off. The previous marker was older than 90 seconds. This cycle does not cover rapid reconnect with a fresh marker. Sources were the Gamescope journal, DRM monitor, generic and Game Mode logs.

2026-12-29T15:55:09+03:00 LAB-047 owner confirmed T5 failed (black backlit panel, no Steam UI) and T6 partially recovered (external image, black panel still lit). T7 pending separate poweroff consent. The Bazzite hook returns before adapter selection and panel helper startup when no eligible monitor is connected. The same Gamescope PID remained on RX across DP return. Revisit LAB-003 and LAB-004 together before submission. The reason for returning to KDE remains unconfirmed.

### LAB-047 desktop and Game Mode starts without DP

29 December 2026, Bazzite 45, 089ddf4, boot 623f77b0, MSK. The dock stayed attached after the LAB-050 cycle. Evidence from DRM sampling, KWin supportInformation, Gamescope journal and egpu-generic.log.

- T3/T4. KDE started at 15:47:49 without DP on Z1 with eDP enabled. DP returned at 15:49:20 at 1080p144 and eDP turned off. KWin PID 457085 kept rendering on Z1 for over a minute. The attach job ran. The earlier session-moved marker could explain the lack of migration, but its state was not verified.
- T5/T6. With DP absent, Gamescope PID 481325 selected RX card0 at 15:50:49, found no connected connector and used a virtual 1080p144 screen. The panel state alone cannot establish visible output. The session hook returns without selecting an adapter if no external connector qualifies. Process environment access was denied. At 15:52:19 the same compositor selected DP-1. Both outputs remained enabled through 15:52:29. KDE started at 15:52:33 on RX and disabled eDP.

## LAB-050

2026-12-29T15:42:07+03:00 LAB-050 passed one KDE Safe Detach and USB4 reconnect on 089ddf4 with the upstream 0.7.324 KWin helper. RX card1 to Z1 to RX card0, internal pin cleared, DP 1080p144 restored. Ownership released.

Bazzite 45, 83N6, AG02 + RX 9060 XT, MSK. Buddy removed the RX at 15:41:05. KWin on Z1 with eDP On and KWIN_RENDER_NODES=/dev/dri/renderD129. Thunderbolt disconnected at 15:41:08 and enumerated at 15:41:22. Bringup requested the expected desktop logout at 15:41:27. KWin reported RX at 15:41:29 with card0 first and eDP Off. No GPU reset or ring timeout observed. Sources were the temporary DRM and KWin recorder, egpu-generic.log, kernel journal and kscreen-doctor. The installed build includes local patches, including the independent automatic attach guard. This cycle used bringup on reconnect.

2026-12-29T15:40:07+03:00 LAB-047 T8/T9 passed on 089ddf4. DP absent for about 66 seconds, RX rendering on internal panel. Monitor restored at 1080p144. Buddy skipped logout at 15:37:20 MSK. KWin PID 12052 persisted through 15:39:51. Ownership released.

DRM DP-1 disconnected at 15:36:12.721. Buddy logged output=none at 15:36:44. DP-1 reconnected at 15:37:19.157 and enabled by 15:37:19.515 with eDP-1 disabled. All 16 post-return samples through 15:39:51.929 showed the same session process and output configuration. This covers a running desktop. Startup without DP remains pending.

2026-12-29T15:23:23+03:00 LAB-047 T1/T2 passed on the installed 089ddf4 build. At 15:20:27 MSK Buddy logged “KWin already rendering on card1, skipping logout for DP-1”. KWin PID 12052 and session 3 persisted past 150 seconds. No logout request. Ownership released.

Bazzite 45, 83N6, RX 9060 XT. All ten installed files passed the post-boot hash check. DP-1 disconnected briefly at 15:20:26, eDP-1 became active, then DP-1 returned by 15:20:27.557. External 1080p144 and eDP Off confirmed. RX remained the renderer. Two attach jobs ran. One hit the lock and the other reached the new guard. The protected marker was not inspected directly. Journal checked through 15:23:07.

## LAB-049

2026-12-29T15:09:53+03:00 LAB-049 installed local integration 089ddf4 (0.7.324) with owner approval. Verified ten SHA-256 matches and the backup, running and saved kernel arguments, active recorder and RX renderer. Ownership released.

Bazzite 45 AMD 83N6. Updated egpu-generic, egpu-kernel-cmdline, egpu-kwin-env, Plasma environment script, version and matching Selfheal sources. Private rollback archive ~/.local/state/egpu-lab049.R9KOsBK9 contains paths, before and candidate trees and checksums. The existing session still uses its original startup environment. Monitor return and the requested KDE detach cycle on the updated build remain pending.

## LAB-048

2026-12-29T15:06:07+03:00 LAB-048 integrated upstream fe1291d and separate KDE monitor return fix 67ca8ed in 8812673. Offline checks passed. The live predicate matched the active RX desktop. Hardware cycle pending under LAB-047. Ownership released.

The installed KWin helper, Selfheal copy, hardware build 51c711b and PR #15 merge dae96b4 all have blob 7763b3ee274f937969532e083c4a157b5e3d0b4e. Earlier LAB-007 exercised this helper in a fork build. The later upstream fe1291d adds a separate Bazzite NVIDIA check at startup. No complete 0.7.324 hardware cycle yet.

On a simulated 83N6 a returning monitor caused logout on fe1291d. The dedicated topic passed three regression tests and 15 upstream KWin tests. Integration passed 68 Python tests and the installer suite. A read-only evaluation against live KWin reported card1 and DP-1 and selected the skip. The check requires a connected output, KWin routing to this card first and the RX 9060 XT renderer. Missing or unexpected support information falls back to existing behavior. The simulated tests do not establish the timing of a real reconnect.

For LAB-047 capture the first monitor return after a fresh login with the RX attached and no moved marker. Check the same KWin PID, no logout request, active external mode and panel state for over two minutes. Separately verify real KDE Safe Detach, internal rendering and USB4 reconnect. Record the exact build for each run.

## LAB-047

2026-12-29T11:57:42+03:00 LAB-047 paused after a confirmed unintended Buddy logout on monitor return in KDE. Owner reported Konsole blocked logout and no manual exit. Save work before any further display test. Next reproduce the redundant KDE attach offline. No runtime edits or installation.

29 December 2026 MSK, Bazzite 45, 7.3.9-ogc1.1, installed 0.7.322 with local changes, Legion 83N6 and AG02 RX 9060 XT. Sources were the temporary DRM/CRTC and KWin recorder, egpu-generic.log, the system journal and owner observations.

- T1/T2. Panel flashed only as the monitor came back. DP-1 disconnected at the 11:52:10 sample and returned by 11:52:11. KWin already rendered on RX throughout. Automatic attach at 11:52:10 triggered a logged Plasma logout and org.kde.Shutdown at 11:52:11. KDE teardown began at 11:54:11 and a new KWin started at 11:54:14. Konsole exited with status 1. The specific reason for the delay is unverified.
- T8/T9. DP-1 was still connected during KDE restart. From 11:54:15.791 to 11:55:20.447 the samples switched to the internal 1920x1200 panel and back to external 1080p144. RX remained the renderer. The second attach finished successfully with no recorded second logout. This does not establish startup behavior with DP already absent.
- The installed attach script checks generic-session-moved before handling output. It creates that marker before logout. The extra redundant attach check applies to Gamescope only. A marker could explain the quiet second event. Its timestamp was inaccessible. Test the missing-marker KDE case separately from real GPU changes and manual attach.

2026-12-29T11:22:53+03:00 LAB-045 submitted [PR #15](https://github.com/denver8989/EGPU-Buddy/pull/15) from Labaman:fix/bazzite-kwin-env at ad84b77 against master at e40f89e. Verified open for review, two files and exact draft body. No branch push or installation. Ownership released.

## LAB-042 and LAB-043

2026-12-29T11:21:29+03:00 LAB-042 and LAB-043 completed. Local, fork and upstream master matched e40f89e (0.7.323). PR #14 merged at 0382427. Integration c907d23 added version and documentation only. Offline tests passed. No installation, push or new PR. Ownership released.

All 61 integration tests and the modetest shell suite passed. In an isolated e40f89e archive the KWin suite from ad84b77 failed four of eleven tests (AMD reattach, dock removal, Intel host reattach and dock renumbering). All eleven passed after applying only the topic helper. The remote topic matches ad84b77. The PR diff has two files. No hardware run on 0.7.323.

## LAB-041

2026-12-29T11:12:51+03:00 LAB-041 adopted local/legion-base 7a01921 in integration commit c6c2035. Keep all eight fixes including Flight Recorder. Retired the profile switches. Offline validation only. No installation or publication. Ownership released.

Only documentation and coordination differ from 7a01921. Recorder and tests match a1f5e9b. Both modified shell scripts passed syntax checks. All 61 Python tests and the installer hint suite passed. No active profile references in runtime or tests. The installed 51c711b baseline and its Selfheal payload remain unchanged. No new hardware validation.

2026-12-29T10:41:59+03:00 LAB-040 checked mixed detector versions offline. Keep 7a01921 as the daily candidate. Leave 72028e3 isolated. No installation or publication. Ownership released.

Temporary archive of 7a01921 with the c632257..72028e3 delta passed 61 Python tests, detector selftests and the installer hint suite. Restoring only the base detector broke three tests covering wake, brightness restoration on detach and duplicate attach suppression. The old detector returns generic for 83N6. The reverse combination passed 61 base tests. Selfheal checks version and sentinel executables, so a same-version partial replacement may go unnoticed. This is a simulated risk. Both live scripts matched the 51c711b Selfheal sources after installer substitutions on Bazzite. The installed generic script still checks 83N6 directly. No hardware cycle needed for this comparison.

2026-12-29T10:37:59+03:00 LAB-038 submitted [PR #14](https://github.com/denver8989/EGPU-Buddy/pull/14) from Labaman:fix/bazzite-modetest at 55f62d8 against master at 4ae6d0d. Verified open, ready for review, four files and approved text. No attachment, branch push or merge. Ownership released.

## LAB-038

29 December 2026. Issue 13 requests a single modetest PR against master.
The GitHub comparison matched the local refs, three commits ahead, zero
behind. Only install.sh, installer/steamos-egpu-buddy, docs/TECHNICAL.md
and tests/test_modetest_hint.sh changed. No matching PR found at review.
Bash syntax and whitespace passed. Ran the topic archive with eight preflight
and 34 completion checks including two NV track cases. Captured the actual
warning alone on Xvfb. Verified drm-utils-2.4.134-2.fc45.x86_64 on the
Legion. No full install or cross-platform hardware validation. Standalone
body and screenshot are outside Git in Pictures/EGPU-Buddy-4oy4_ehw under
modetest-55f62d8.md and modetest-55f62d8.png. No publication.

## LAB-039

29 December 2026. Audited direct and indirect --device consumers at c632257.
Most routing checks compare rog-ally or legion-go-2 explicitly. The handheld
test treats a non-generic profile as a match, but the existing family regex
already matches this unit. Hardware repair records the label for diagnostics.
The app and plugin already have a separate Legion Go S display name.

The prototype requires product_name 83N6 and product_family Legion Go S 8APU1.
Read-only comparison on the owner's hardware changed --device from generic
to legion-go-s. Both versions reported handheld and usb4. The independent
--untested warnings for host and GPU stayed intact. The dockless case used
fake sysfs. No other machine was physically tested.

Six direct 83N6 gates in five files covered three scenarios. Two in
egpu-generic now reuse its sourced detector for wake and duplicate attach.
Keep both scripts at matching revisions. A missing or changed family string
can suppress these two paths. The panel launcher, panel helper, DRM helper
and kernel command line helper retain direct DMI checks. The installer runs
the kernel preflight before a matching detector is guaranteed on disk.
Do not expand RX-specific behavior, infer a disconnected GPU vendor from
the host, or declare new hardware tested. Review cross-version consistency
before considering adoption. Keep this prototype outside independent PRs.

## LAB-037

29 December 2026. Reassembled the six functional topics, Bazzite modetest
hint and local boot policy in two ways. Applying their deltas to 4ae6d0d
produced the same tree as removing the recorder delta from 7a01921.
The resulting local/legion-minimal tip c632257 differs from 7a01921 only
in egpu-flight-recorder and tests/test_bazzite_recorder.py. The recorder
itself matches upstream exactly. No experimental profiles were added.

- Six fixes plus local policy passed 57 Python tests. Adding the installer
  hint kept all 57 green and passed the modetest shell suite. The first
  commit has the same tree as the modetest topic 55f62d8.
- Running the four recorder tests separately against the reduced tree
  exposed two known KDE failures. The old recorder samples stale process
  data after exit and attempts to open /proc//environ without Gamescope.
  Reapplying a1f5e9b relative to 4ae6d0d restored all 61 passing tests.
  Keep that fix on the diagnostic branch. No evidence of a graphics failure
  from these two tests.
- Verified every cumulative step with the applicable installer and Python
  tests. Checked shell syntax, Python parsing, final tree and whitespace.
  No installation or hardware test on this build. No publication.
- The hardware record stores the host, integrated GPU and dock type.
  The shared AMD/Intel marker cannot identify an absent RX. Avoid making
  policy depend on hotplug timing. Keep c632257 local and exclude it from
  upstream submissions. The existing LAB-035 system remains in use.

## LAB-036

29 December 2026. Local candidate `7a01921` on Bazzite rpm-ostree, model
83N6, installed AMD/Intel path, excluding NV GPU Buddy. The gate works before
USB4 enumeration and without a dock. The vendor marker is shared with Intel.
It cannot distinguish a different enclosure on this model. Hardware evidence
is limited to the owner's AG02 and RX 9060 XT. Keep this policy local.

- Keep host_reset=0, native PCIe services and the original reservation with
  noaer on a fresh install. Preserve the exact existing reservation without
  noaer on the diagnostic setup. Refuse custom or multiple pci= tokens on apply.
- Stop requesting pcie_aspm=off and thunderbolt.clx=0. Existing flags are
  left in place. Explicit iommu.passthrough=0 still prevents adding iommu=pt.
  Review existing conflicting arguments separately before migration.
- The owner reported unreliable starts with host reset enabled on SteamOS.
  This motivates retaining the flag. The Bazzite cold start changed several
  arguments together. No SteamOS changes or causal attribution.
- Passed bash syntax, git diff --check, 61 Python tests including repeated
  simulated rpm-ostree writes, and tests/test_modetest_hint.sh. Verified
  egpu-generic matches 6170121. Real --check and --written accepted the
  live LAB-035 configuration. No real writes, installer or full Selfheal
  cycle, NVIDIA hardware test or candidate boot. No publication.

## LAB-035

29 December 2026, MSK. Primary local baseline for Legion Go S 83N6, Z1 Extreme,
AG02 over USB4 and RX 9060 XT. Bazzite Deck 45.20261228, kernel
7.3.9-ogc1.1, Buddy 0.7.322 AMD. Full integration runtime from 51c711b
with the prior recorder update. Changes through e332a60 after 51c711b
were documentation only. [Profile and boot arguments](../docs/LEGION-PROFILES.md#primary-configuration-on-29-december-2026).

| Configuration | Evidence on this unit |
|---|---|
| A, 27 Dec | Upstream tuning and Buddy arguments except iommu=pt after LAB-013. BDM load, KDE detach and docked power cycle passed. |
| C, 28 Dec | Upstream tuning without the five Buddy PCIe and Thunderbolt arguments. Both idle detach cycles, short sleep, Horizon resume and docked start passed. Early link loss recovered before Gamescope. |
| D, 28 Dec | Same kernel policy as C with automatic RX tuning. Both detach cycles, Horizon resume, BDM and powered-dock startup passed. Later, after reseating the GPU and removing power, the dock disappeared around +12 s. USB4 reconnection restored output. |
| Primary, 29 Dec | C settings plus three explicit arguments. Reboot and one fully unpowered start passed. The owner waited for the red AG02 light to go out, restored dock power, connected USB4 and powered on the Legion. No cable retry. |

On the cold start the kernel detected the dock at +1.63 s and initialized RX
at +5.17 s. Gamescope selected RX and external DP at +18.10 s (1080p144).
The owner saw boot output on both panels, then only the monitor in Game Mode.
DRM showed DP enabled/On and eDP disabled/Off. RX used manual DPM and
3D_FULL_SCREEN. Horizon used RX during a short KDE sample. AER bound to
the RX root port. All three root error counters remained zero at review.
The kernel repeated 12 allocation failures for a 512 MiB bridge window on
a different, empty port. No Link Down was found on this boot.

Read-only recheck confirmed matching selected boot arguments in the running
and persisted configurations, successful Selfheal, both Buddy command line
checks and EAC readiness 10/10. No EAC game validation or battery measurement.
One cold start does not isolate a causal flag. Detach and resume results
above belong to earlier configurations. No repeat matrix or reduced-build
hardware run was performed for this record.

2026-12-28T20:30:36+03:00 LAB-034 reviewed six omissions. Retain all six for the stated scope. See integration_eGPU.md for results, local installation and upstream boundaries. Private D archive restored and verified, 56 tests passed. No hardware installation or publication. Ownership released.

2026-12-28T20:27:20+03:00 LAB-033 scoped the smallest candidate evaluated so far against 4ae6d0d. See integration_eGPU.md. Core passed 51 tests, core plus local profiles 56. Only full integration was hardware tested. No deployment, publication or further experiments authorized. Ownership released.

2026-12-28T20:15:39+03:00 LAB-032 read-only PCIe review. On this Navi 44 and kernel the SMU PCIe force callback returns success without applying the requested level. Do not treat C as a proven PCIe lock. Audio cause unresolved. No hardware writes or test authorization. Ownership released.

Bazzite 7.3.9-ogc1.1, RX 9060 XT MP1 14.0.2. USB4 reports two 20 Gb/s lanes per direction. ASMedia downstream to AMD upstream reports 16 GT/s x4. AMD downstream to RX endpoint reports 32 GT/s x16, the value sampled by egpu-flight-recorder line 83. Neither measures tunnel throughput. DPM rows 1 and 2 have identical Gen4 x4 but different LCLK (616/1143 MHz). Linux [formatter](https://github.com/torvalds/linux/blob/v7.3/drivers/gpu/drm/amd/pm/swsmu/smu_cmn.c#L1456-L1494) compares generation and width only. Buddy logs the first star. The earlier C line naming level 1 cannot verify level 2.

Linux [SMU callback](https://github.com/torvalds/linux/blob/v7.3/drivers/gpu/drm/amd/pm/swsmu/smu14/smu_v14_0_2_ppt.c#L1331-L1409) skips SMU_PCIE. Running and installed module build IDs match. Kernel BTF gives SMU_PCIE 15 and the installed callback falls through to zero return for 15. Manual DPM and workload profile changes remain separate. Do not extrapolate to other GPUs or kernels.

2026-12-28T20:09:17+03:00 LAB-032 passive review only. Owner declined playback. RX FIFO messages recurred under light desktop load without detach. Compare matched monitor playback on C and D only if separately authorized. No system changes or pending actions. Ownership released.

Bazzite AMD 51c711b D. Last early message at 19:45:52 MSK. At 19:50 internal speakers were default and RX PCM closed. Between 19:53:27 and 20:08:14 kernel logged 1603 RX 0x28 and 13 RX 0x08 lines with rate limiting. No concurrent Link Down, GPU reset, AER or matching user xrun log. Between 19:54 and 20:08 exclusive 247 KDE RX auto samples averaged 0.41% busy and 8.34 W. At 20:08:14 RX hdmi-stereo was default, PipeWire IDLE, PCM running and both PCI functions active. Route switch time unknown. Neither sustained GPU load nor reconnect is required. No isolated DPM, ASPM or runtime PM attribution.

Linux [dc9edf5](https://github.com/torvalds/linux/commit/dc9edf5878286beb140c401f4e0c3549d529049a) adds rate-limited reporting and notes AMD low-power cases. [Bazzite 2533](https://github.com/ublue-os/bazzite/issues/2533) and [SteamOS 2818](https://github.com/ValveSoftware/SteamOS/issues/2818) describe different hardware and symptoms. [Method 3](https://github.com/ewagner12/all-ways-egpu/blob/4e28e02693866e3d646d8f64a81401016c32cd86/all-ways-egpu#L410-L438) sets compositor preferences without a FIFO workaround. C and D retain GPU runtime guards. D skips manual tuning, PCIe level selection and keeper. No evidence for changing defaults or NVIDIA paths.

2026-12-28T19:52:10+03:00 LAB-032. RX HDA status 0x08 and 0x28 both include FIFO error. Await approval for two targeted silent playback trials on D. No host changes. No root cause established. Ownership released.

Bazzite 45.20261228 kernel 7.3.9-ogc1.1 include/sound/hda_register.h defines SD_INT_FIFO_ERR 0x08 and SD_STS_FIFO_READY 0x20. Two retained C windows (14:14 onward and 16:11 boot) have no matching messages. D boots logged 448/4 and 69/1 RX messages (0x28/0x08), with rate limiting. Unmatched routes and unequal durations preclude causal comparison. At 19:50 MSK KDE defaulted to internal speakers. RX DisplayPort sink hdmi-stereo suspended, PCM closed, audio function runtime suspended, GPU active. Earlier D reconnect used HiFi HDMI1. No RX DMA message between 19:45:53 and 19:51:49.

2026-12-28T19:49:53+03:00 LAB-015 complete for the tested 83N6 and RX 9060 XT. Owner confirmed docked cold start. D remains active, C is the rollback baseline. BDM, both idle detach cycles, Horizon resume and cold start passed. LAB-032 remains open for audio comparison. No further power actions authorized. Ownership released.

Bazzite Deck 45.20261228, kernel 7.3.9-ogc1.1, installed 51c711b. Shutdown service succeeded at 19:42:13 MSK, CEC released, no GPU users, hung-task guard unavailable. Next boot at 19:44:06 without intervening logged boots. RX path down/up at +1.562/20.659 s, amdgpu ready at +21.627 s. No later loss or GPU reset through initial inspection. Gamescope RX DP-7 1080p144 HDR with panel held Off. KWin RX, DP On and eDP disabled/Off. RX renderD129, APU renderD128, BAR0 16 GiB. Auto BOOTUP_DEFAULT, keeper inactive. Selfheal succeeded, six hashes and both kernel argument comparisons matched, translated IOMMU and EAC readiness 10/10. RX audio logged 70 DMA messages from 19:44:31 through 19:45:52 with rate limiting. No causal inference or default change.

2026-12-28T19:42:01+03:00 LAB-015 D cold start checkpoint. Owner gave the go-ahead after the poweroff request. One docked poweroff follows. Treat permission as consumed. Compare private egpu-lab015-cold snapshot, shutdown journal and boot count. Verify RX, BAR, screens, auto DPM, Selfheal and EAC. Ownership released.

At 19:41 MSK Waydroid was stopped, RX present in KDE, D active, shutdown unit active and six helper checksums verified.

2026-12-28T19:30:48+03:00 LAB-015 D owner-run Horizon sleep passed. Owner confirmed button wake, normal gameplay and sound, then manual exit. LAB-032 remains open. Cold start pending explicit poweroff approval. Check previous shutdown, boot count, DPM, BAR, screens, Selfheal and EAC on return. Ownership released.

Bazzite Deck 45.20261228, installed 51c711b. Kernel s2idle entry 19:24:52.908 and exit 19:26:22.600 MSK, 89.7 s including transitions, success 1 fail 0. Gamescope and Horizon PIDs persisted across resume. DP-7 Off and eDP On at 19:26:22, reversed by 19:26:24. RX stayed auto in samples. No logged link loss or GPU reset. RX audio DMA messages recurred. Steam stopped tracking Horizon at 19:27:27. At 19:30 KDE rendered on RX, DP-7 On, eDP Off, Waydroid stopped, shutdown service active, D config and six helper hashes matched.

2026-12-28T19:20:35+03:00 LAB-015 D owner confirmed normal monitor sound, no flashes during switching and a fully dark internal screen after reconnect. LAB-032 remains open. Recorder shows KDE by 19:18:34 MSK. RX audio DMA messages recurred at 19:19:31 through at least 19:20:08 in KDE (0x28 and 0x08). Kernel suppressed callbacks, so message counts are not event totals. Cause unknown. Next compare audio under matched conditions. No live actions approved. Ownership released.

2026-12-28T19:19:07+03:00 LAB-015 D Game Mode graphics round trip passed. LAB-032 tracks RX audio DMA bursts. Ask owner about sound and image. No further live actions approved. Ownership released.

Bazzite AMD 51c711b, MSK. Idle RX DP-7 auto. Detach started 19:17:16. Gamescope Z1 eDP 1920x1200@120 at 19:17:17. RX removed 19:17:19. Link Down 19:17:40, Up 19:18:05. Gamescope RX DP-7 1080p144 and eDP Off 19:18:11. HDR enabled 19:18:17. Auto BOOTUP_DEFAULT, keeper inactive. HDMI1 default and running at 19:18:28. No GPU reset or timeout observed.

LAB-032. Twenty snd_hda_intel stream 3 DMA errors 0x28 on RX audio per burst at 16:18:11–17, 19:16:47–53 and 19:18:11–17. Includes startup without detach. No further messages through 19:18:41. No matching entries in retained C journals including 14:11 reconnect and 16:11 boot. Audible impact and cause unknown.

2026-12-28T19:15:34+03:00 LAB-015 D passed one approved KDE Safe Detach and reconnect. Waydroid stopped. KWin RX to Z1 to RX verified. Approval consumed. Game Mode cycle requires separate approval. Ownership released.

Bazzite AMD 51c711b, MSK. Generic detach started 19:14:26. Audio and RX removal completed by 19:14:38. KWin Z1 and eDP enabled/On at 19:14:41. Link Down 19:14:42, Up 19:15:05. RX initialized 19:15:06. Buddy skipped tuning and keeper at 19:15:09. KWin RX by 19:15:16, DP-7 1080p144 On, eDP disabled/Off, auto BOOTUP_DEFAULT, keeper inactive. No matching kernel GPU reset, timeout or AMDGPU fault.

2026-12-28T19:13:17+03:00 LAB-015 D sustained BDM check passed. Same process for 2 h 51 min 32 s through 19:12:43 MSK. All 2982 RX samples auto. Game still running at inspection. Next seek approval for KDE Safe Detach after game exit. No host actions approved. Ownership released.

Bazzite AMD 51c711b, game process 45889, 16:21:11 to 19:12:43. No matching kernel link loss, AER, GPU reset, ring timeout, AMD fault or suspend. Maximum recorder gap 4 s. RX cap 182 W throughout. Full D means 30.3% busy, 1748 MHz, 37.85 W, 46.41 C edge. Peaks 100%, 1854 MHz, 79 W and 50 C. First 76 minutes C/D from Dec 27/28: 1143/1319 readings, mean busy 22.69/29.93%, clocks 1738.08/1738.29 MHz, power 31.59/36.90 W, peak edge 50 C each. Remaining 1663 D readings averaged 30.6% busy and 38.61 W. Card-wide samples only. Scenes unmatched, no FPS or efficiency conclusion.

2026-12-28T16:44:01+03:00 LAB-015 D passed initial 22 min of BDM. Same main PID through 16:43:33 MSK. All 382 RX readings auto. If play continues, compare 76 minutes at 17:37:11 MSK. Detach and sleep still pending separate approval. Ownership released.

Bazzite AMD 51c711b. First 1320 seconds after BDM process start on C (Dec 27 21:49:36) and D (Dec 28 16:21:11). Recorder C/D sample counts 332/382, maximum gap 4 s each. All samples RX manual/auto respectively. Mean busy 21.7/30.3%, peak 100% both, mean clock 1647.7/1726.1 MHz, mean power 29.4/37.1 W, peak power 78/75 W, edge peak 49/50 C. No matching kernel link loss, AER, GPU reset, ring timeout or AMD fault during D. Keeper inactive and BOOTUP_DEFAULT observed. Card-wide sample averages, unmatched scenes and no FPS measurement. No efficiency conclusion.

2026-12-28T16:24:05+03:00 LAB-015 D early BDM load. Owner launched the game, main PID 45889 observed through 16:23:47 MSK. RX stayed auto. Recheck PID, recorder and kernel after sustained play. No power actions approved. Ownership released.

Bazzite AMD 51c711b, D. Live Waydroid gralloc and configured DRM bind point to RX renderD129, Mesa EGL, Radeon Vulkan, no_presentation true. First 120 s from approximate process start (16:21:11) versus C (Dec 27 21:49:36), recorder averages D/C from 35/30 samples: 22.8/15.5 percent busy, 27.7/22.2 W. Different loads. Separate 31 one-second RX readings 16:23:09–39 averaged 36.1 percent busy, 40.7 W, 3031 MiB VRAM. Peak edge/junction/memory 50/53/70 C. All auto, BOOTUP_DEFAULT observed afterward. No logged Link Down, GPU reset, ring timeout or matching AMD fault during the initial run. Card-wide metrics only. Scene, FPS and preset unverified.

2026-12-28T16:20:04+03:00 LAB-015 D boot verified on 83N6. RX auto in Gamescope and KDE, keeper inactive, EAC readiness 10/10. Reboot approval consumed. Next compare owner-run BDM load with C. Detach and sleep on D pending separate approval. Ownership released.

Bazzite Deck 45.20261228, 7.3.9-ogc1.1, installed 51c711b. Boot ID changed. Both live and persisted arguments matched C. Translated IOMMU, Selfheal success, RX BAR0 16 GiB, RX renderD129 and APU renderD128 unchanged this boot. RX path down/up at +1.562/11.570 s, driver initialized at +12.694 s. No later loss, GPU reset or ring timeout during initial inspection. Buddy skipped tuning at 16:18:08 MSK. All five Gamescope and 18 KDE RX samples through 16:19:30 showed auto. Gamescope DP-7 1080p144 HDR, panel held Off. KWin RX, DP-7 enabled/On and eDP disabled/Off. RX BOOTUP_DEFAULT, runtime control on. No load or efficiency conclusion.

2026-12-28T16:17:22+03:00 LAB-014 complete for the tested 83N6. Keep C as the rollback baseline. Boot, KDE and Gamescope Safe Detach, short sleep, Horizon resume and docked cold start worked without the five Buddy PCIe and Thunderbolt arguments. LAB-017 and LAB-018 remain separate. LAB-015 D staged with owner approval. Only amd_tuning changed to automatic, root:root 0644. Saved C and boot baseline in private egpu-lab015 state. rpm-ostree kargs unchanged. One approved docked reboot follows this checkpoint. Treat permission as consumed. Compare boot ID before proceeding. Check DPM, keeper, RX BAR, nodes, screens, Selfheal and EAC on return. No further power actions. Ownership released.

On 2026-12-27 21:49:39 through 2026-12-28 01:47:57 MSK the two flight logs contain 3,580 samples, all RX manual, maximum gap 5 s. Only 76 minutes of BDM process continuity were verified. The PID changed by 01:48 and that boot is no longer retained in journald. The cause of the PID change remains unknown. No game FPS conclusion.

Bazzite 45.20261228, kernel 7.3.9-ogc1.1, installed 51c711b. RX port Link Down/Up at +1.564/13.295 s and +1.577/15.590 s on consecutive boots. Compare boot enumeration separately from in-session link loss. C preflight confirmed removable 1002:7590, manual 3D_FULL_SCREEN, runtime power control on, iommu.passthrough=0. All five profile fixture tests passed. No NVIDIA hardware test or change to distribution defaults.

2026-12-28T16:14:36+03:00 LAB-012 passed one docked cold start on profile C, Bazzite AMD 51c711b. No repeated poweroff. Early PCIe link loss recovered before Gamescope. No further power actions authorized. Long sleep and touch deferred. Ownership released.

Bazzite Deck 45.20261228, 7.3.9-ogc1.1.fc45.x86_64, Buddy 0.7.322. Previous shutdown at 16:08:42 MSK released CEC and reported no GPU users. Hung-task sysctls unavailable, no guard marker found after boot. Next journal starts at 16:11:09 with no intervening boot. Guard service started at 16:11:22, 160 seconds after teardown. This cycle does not exercise recovery within 150 seconds or a real panic.

Kernel journal on the RX path shows Link Down at +1.577 s, Link Up at +15.590 s and RX amdgpu initialization at +16.547 s. No further loss, GPU reset or ring timeout through initial inspection. Cause undetermined. Flight recorder confirms Gamescope on RX. Gamescope selected DP-7 at 1920x1080 144 Hz and Buddy reported eDP-1 held Off at 16:11:29. KWin reported RX 9060 XT and DRM showed DP-7 enabled/On and eDP-1 disabled/Off. Selfheal succeeded, all 25 tracked live files matched expected hashes, kernel arguments unchanged, ujust check-anticheat passed 10/10.

2026-12-28T16:03:54+03:00 LAB-009. Two owner-operated Horizon cycles passed on 51c711b, profile C. First wake coincided with mouse movement. Second wake used the power button with keyboard and mouse untouched. Neither reported as spontaneous. Long sleep and touch remain pending. Ownership released.

Bazzite Deck 45.20261228, 7.3.9-ogc1.1. Owner performed all transitions and reported successful recovery. Kernel s2idle entry to exit intervals in MSK were 14:23:53.315 to 14:24:35.481 and 14:24:47.047 to 14:25:41.586. These include transition time. The last wake IRQ was 7. First wake source inferred from owner observation. Gamescope PID persisted through both exits. Direct process sampling covered the first wake. Steam tracked the original Horizon PID through 14:26:07 and recorder samples showed the game on RX after each wake. Panel held Off 1.15 and 1.14 seconds after resume. Concurrent attach attempts hit the lock. No observed GPU reset or Link Down. Two ioremap errors per wake and one xpad submission error on first resume. Input registered again on both cycles. No direct FPS comparison. KDE recorded at 14:26:26.

2026-12-28T14:17:09+03:00 LAB-009 idle sleep passed on 51c711b with profile C. Owner confirmed a button wake, normal operation and manual return to KDE. Next seek approval for a separate Horizon sleep cycle. Ownership released.

Bazzite Deck 45.20261228, 7.3.9-ogc1.1. Gamescope RX 9060 XT on DP-7 1080p144, HDR enabled before suspend. Kernel s2idle entry 14:14:18.814537 MSK, exit 14:15:43.450611 (84.64 seconds). IRQ 7 pinctrl_amd. Same Gamescope PID logged after wake. Buddy held eDP Off 1.128 seconds after exit and released DRM master. The resume task skipped the brightness watchdog. Three attach events hit the busy lock, so the specific LAB-011 route check remains unverified here. Five RX game-mode samples through 14:15:57. KDE on RX by 14:16:00 per recorder and later KWin renderer check. No Link Down or GPU reset observed. Two ioremap errors and an unavailable input node on resume. Impact unknown. Long sleep, touch and game checks remain separate.

2026-12-28T14:11:51+03:00 LAB-008 passed the idle Game Mode round trip on 51c711b, profile C. RX to Z1 and back to RX. Two PCI bridge power errors at physical disconnect. Owner confirmed normal colors on reconnect and a fully dark internal panel. LAB-018 did not recur in this cycle. Next seek approval for the LAB-009 sleep check. Ownership released.

Bazzite Deck 45.20261228, 7.3.9-ogc1.1. At 14:09:48 MSK Gamescope selected RX 9060 XT on DP-7 1080p144. HDR at 14:09:54. Buddy detach invoked 14:10:03. At 14:10:04 Z1 Extreme on eDP-1 1920x1200 120 Hz, confirmed enabled and On. RX removed by 14:10:07. Physical disconnect 14:10:28 coincided with inaccessible D0 to D3hot transitions on PCI bridges 05:00.0 and 06:00.0. USB4 discovery 14:10:59, Link Up 14:11:01. RX DP-7 1080p144, eDP held Off and DROP_MASTER succeeded at 14:11:06. HDR and switch rc=0 at 14:11:12. Same six-second HDR delay on both starts. HDMI1 default. No kernel errors from rediscovery to 14:11:29. No GPU reset seen. Audio playback remains unverified.

2026-12-28T14:08:38+03:00 LAB-007 passed on 51c711b. One approved KDE cycle returned KWin from RX to Z1 and back to RX at 1080p144. Waydroid stopped. Next LAB-008 requires approval for Game Mode and detach. Ownership released.

Bazzite Deck 45.20261228, 7.3.9-ogc1.1, profile C. Buddy desktop launcher started at 14:07:33 MSK. KWin on Z1 with eDP enabled and On at 14:07:40. Buddy logged removal at 14:07:42. Physical disconnect and Link Down at 14:07:46, USB4 discovery at 14:07:56, Plasma restart requested at 14:08:02. At 14:08:09 KWin reported RX 9060 XT. RX retained card0/renderD129. The APU render pin cleared. DP-7 enabled and On at 1920x1080 144 Hz, eDP disabled and Off. Default audio changed from internal speaker to RX HDMI1. Playback and subjective responsiveness require user observation. Recorder PID persisted. No GPU reset or kernel errors seen after reconnect through 14:08:16.

2026-12-28T14:06:16+03:00 LAB-016 verified on the owner-run Horizon Zero Dawn Remastered to KDE Wayland transition. The recorder kept its PID and continued RX sampling. Next seek approval for a KDE Safe Detach cycle on this revision. Ownership released.

Bazzite Deck 45.20261228, kernel 7.3.9-ogc1.1, profile C, integration 51c711b with recorder a1f5e9b. Recorder started 13:09:44 MSK. One transient unknown iGPU label at 13:56:12 preceded the measured run. From 13:58:09 to 14:04:21 all 72 game samples included RX, thr and fpslimit. Steam stopped tracking the game by 14:04:23. At 14:04:25 and 14:04:29 Gamescope still had fpslimit with game=- and no thr. From 14:04:33 through 14:05:45 all 22 KDE samples showed RX and game=- with both fields absent. No /proc//environ errors since restart. Zero service restarts. KWin rendered on RX with DP enabled and eDP disabled. The absence of fields alone cannot establish every internal process lookup.

2026-12-28T13:10:21+03:00 LAB-030 complete. Owner approved 17 replacements and a recorder restart. Installed the 51c711b runtime on Bazzite Deck 45.20261228. All 25 audited hashes matched. Next obtain session approval for LAB-016, keeping the recorder running across a Steam game exit and return to KDE. Ownership released.

Bazzite Deck 45.20261228, 7.3.9-ogc1.1, Buddy 0.7.322 AMD, profile C. Before installation EAC readiness passed 10/10, translated RX DMA, KWin on RX. All eight live helpers matched their previous Selfheal sources after templating. Saved 25 files under the private egpu-lab030 backup directory. Updated five system helpers, two user hooks and ten cached sources. Shutdown helper already matched. For rollback use only candidate manifest paths with matching originals from before, preserve ownership, modes and labels, then verify checksums. Recorder restarted at 13:09:44 MSK. New desktop samples recorded RX and idle game state. DP enabled and On, eDP disabled and Off. Existing KDE session retained. Full transition and a subsequent Selfheal boot remain pending.

2026-12-28T13:04:54+03:00 LAB-029 complete locally. Session hook protection, NV dialog exclusions and scoped DMA, recorder and panel checks passed on review/eight 6170121 and integration 51c711b. Next compare installed files and Selfheal with the candidate before approved device tests. Ownership released.

2026-12-28T11:13:19+03:00 LAB-028 complete. Four NV track guards and fixtures committed locally. All nine topic suites passed. See integration_eGPU.md for review/eight b95ad30 and integration ed39429. Local work awaits publication. Next LAB-016 device validation with fresh approval. Ownership released.

2026-12-28T10:51:55+03:00 LAB-028. Nine topic builds and integration passed fixtures. Resume shared script review in integration_eGPU.md. Trial initializer removal reverted due to inherited state. Local documentation edits pending. Ownership released.

## LAB-027 — Plan checkpoint at 2026-12-28T10:48:45+03:00

[Integration plan](../integration_eGPU.md) requested by Labaman. Remote upstream master matched 4ae6d0d. Verified the nine local tips and merge bases, local links, nine fixture paths and preserved upstream records. The panel branch includes 2eed183. Profiles share files with the DMA and session fixes. Full hunk review and test execution are pending. No new hardware evidence.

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

## LAB-010 installed 2026-12-27 09:30 MSK

Supersedes earlier pre-install notes. Bazzite Deck 45.20261221, kernel 7.3.9-ogc1.1. Installed 97aaf51 via stock install.sh --amd with EGPU_COMPONENTS=core,session and EGPU_AUTO_YES=0. Kept stock version 0.7.322, prebuilt assets from existing 0.7.322, Decky and upstream update source. Auto-update off. Do not select upstream Update expecting local changes to survive. No LAB-006 release channel planned now.

Private archive and rollback data in ~/.local/state/egpu-lab-97aaf51.pBEyrL. Check before.sha256 and package.sha256 there. original/ contains the former ogui-steam and 05-legion-egpu-env.conf. before/ contains live patched sbin files, user overrides and old Selfheal tree. Stock root --check reported zero differences. Selfheal tree matched stage recursively, no forced repair performed. For rollback after approval preserve current changes first, restore those three sbin files, KWin generator, drop-in and original client script, remove only newly generated steam and bazzite-session-env after ownership checks, restore previous Selfheal tree and reload user manager. Do not apply across versions.

27 Python tests plus package hint and detector selftests passed. NVIDIA clean and AMD-to-NVIDIA hook generation matched stock in temporary homes. NVIDIA panel off/on simulation matched original. No physical NVIDIA test. Existing NVT files match backup. No changes to NVIDIA driver or boot arguments.

At 09:31 MSK Gamescope journal confirmed RADV RX 9060 XT, card1 DP-1. Probe game-mode.log showed 0x7590 DP enabled On, 0x15bf eDP disabled Off, successful DROP_MASTER. Reading process environment denied, confirmed options in journal instead. Old KDE session predates install. No new KDE, detach, cold boot, sleep or visual check yet. No second selector needed.

## LAB-009 sleep and LAB-011 finding, 2026-12-27 MSK

User visually confirmed darkness at initial launch. New KDE 09:32:59 ran RX 9060 XT without 05 workaround. With explicit approval returned to Game Mode and suspended once. Kernel and powerbuttond confirmed 302.104 s asleep. See wake.log in LAB-010 private directory. At 09:42:33 first sample eDP On, DP Off. DP On at +0.25, eDP Off at +1.26, then DP Off/eDP On at +1.76, DP On at +2.26 and eDP disabled Off from +2.76 through +38.19. Brightness and actual returned to 49151, bl_power 0.

System journal showed four automatic egpu-generic attach jobs on wake. Three skipped on lock. egpu-generic.log identified AMD card1 DP-1. egpu-gamemode.log explicitly restarted Game Mode at 09:42:35 with force=0, success at 09:42:42. Its absent label checks only NVIDIA. Gamescope PID 526916 changed to 534632 and reselected RX and DP-1. Resume skipped panel-watch at 09:42:39. A restart is confirmed, a crash or PCIe loss is not established. No game tested. Investigate before repeating with games.

## LAB-011 live verification on 2026-12-27

Bazzite AMD 83N6 + removable RX 9060 XT only. Base 4ae6d0d reproduced switch without generic-session-moved. At boot 08:55:30 the dock had arrived before the session existed. The later login chose RX itself. 6302a07 checks Gamescope's primary DRM node, requested adapter, active output and display preference before automatic session switching. No time-based suppression. Manual and forced attach keep existing behavior. 32 tests, rendered template tests and detector checks passed. No NVIDIA hardware test.

Installed only d9f51ee egpu-generic and its Selfheal source. Backup before and before.template plus sleep logs under LAB-010 private directory lab011/. Its parent package still represents 97aaf51. Archived the empty prior generic-session-moved flag under /run/nvegpu with suffix .before-lab011 to reproduce first wake. No permanent service change.

At 09:56:18 MSK after 133.620 seconds asleep, Gamescope PID 649944 in the original invocation selected DP-1. Buddy logged skipping automatic restart at 09:56:20, skipped brightness watchdog at 09:56:24. DP On +0.25 s. eDP disabled Off +1.26 s through +38.19 s (148 consecutive samples). Both brightness readings recovered to 49151. Session stopped at 09:58:03 for KDE. Transient input event29 add/remove and open error at 09:56:19, functional impact unknown. No game, physical reattach or cold boot validation on this revision.

## LAB-007 KDE hardware verification, 2026-12-27 MSK

Live hashes matched d9f51ee. Initial KWin RX 9060 XT on card1, DP-1 On. Stock egpu-buddy --detach at 15:12:18. Audio and RX removed at 15:12:25. Confirmed Z1 Extreme via KWin supportInformation, card2 eDP On, renderD129 pinned. Physical USB4 link down 15:13:01 and up 15:13:13 after safe removal. bringup detected RX on card0, issued Plasma logout 15:13:17. KWin dropped the internal render pin, card0 first. External DP-1 enabled On and eDP disabled Off at 15:13:19. KWin RX reconfirmed at 15:13:29 and 15:13:49. KDE 1920x1080 144 Hz, Steam default GPU RX. No GPU reset or timeout in checked window. No old 05 drop-in. Only one KDE cycle, no game or Game Mode attach tested. Private logs in LAB-010 directory hotplug-1510/.

## LAB-008 Game Mode round trip, 2026-12-27 MSK

Bazzite AMD d9f51ee, 7.3.9-ogc1.1. No game running. OpenGamepadUI owns a reaper itself. Use egpu-game-running to distinguish it. Gamescope first selected RX 9060 XT on DP-1 at 1080p144. Buddy --detach started at 15:16:17. Gamescope selected Z1 Extreme on eDP-1 at 1920x1200 120 Hz. HDMI audio and GPU removed by 15:16:22. Physical Link Down at 15:16:43, Link Up 15:16:56. Real bringup switched Game Mode at 15:17:00. RX DP-1 1080p144 at 15:17:01, eDP disabled Off and DROP_MASTER confirmed at 15:17:02. gamemode-switch rc=0 at 15:17:08. No repeated restart before the switch to KDE at 15:17:39. KWin also confirmed RX. The switch log's eGPU=absent only queries NVIDIA. WirePlumber active, Navi HDMI/DP outputs enumerated. No playback test. Private samples under LAB-010 directory gm-1515/. No cable yank, live game, sleep or cold boot in this test.

## LAB-009 Horizon Zero Dawn Remastered, 2026-12-27 MSK

Bazzite AMD d9f51ee, Game Mode on RX 9060 XT DP-1 1080p144. User approved Game Mode and game launch. Sleep occurred independently before the pause signal and before the high-frequency probe started. No second sleep was requested. At 15:36:18 Gamescope 1820827, Horizon 1840426, Steam reaper 1839728 identified by Buddy. Suspend entered 15:36:24, exit 15:36:45, 11.376 s suspended per powerbuttond. Same three processes and start times at 15:36:55. Original Gamescope invocation logged eDP held Off at 15:36:46.622, about 1.13 s after kernel exit. Brightness 49151, DP enabled On and eDP disabled Off in post-wake samples. No gamemode-switch. No proof LAB-011 itself caused the skip. High-frequency recording only covers post-wake, see private LAB-010 folder horizon-1531.

Steam stopped tracking the game 15:37:05. Game Mode stopped 15:37:12, KDE on RX confirmed. User confirmed Horizon resumed without lag or freezes and was closed manually. Controls and audio were not separately confirmed. amdgpu VM memory stats non-zero when fini messages for game and other processes on exit, no GPU reset or PCIe Link Down observed. Impact undetermined. No input or audio validation inferred from PIDs.

## LAB-009 docked cold start, 2026-12-27 MSK

LAB-009 RX cold start verified on final boot. Buddy requested poweroff on an intermediate boot. Manual versus automatic first start remains unconfirmed. Bazzite Deck 45.20261221, kernel 7.3.9-ogc1.1, same deployment, command line and Bazzite-adjusted d9f51ee egpu-generic hash before and after. Poweroff requested 16:02:00 following earlier Safe Detach cycles. Intermediate boot 16:04:01. egpu-shutdown-teardown --boot logged marker age 134 s at 16:04:19 and logind attributed poweroff to egpu-buddy-shutdown.service at 16:04:20. The guard accepts age under 150 s alone without a pstore backend. Backend (null), no archived crash record. The log message alone cannot prove a kernel hang. A similar guard event at 01:40:38 had age 42 s.

Final boot 16:04:55. At 16:05:20 Gamescope selected RX 9060 XT, DP-1 1920x1080 144 Hz. Buddy held eDP Off and dropped DRM master. Game Mode stopped 16:06:20. KWin on RX verified, DP enabled On, eDP disabled Off. RX changed from card0 to card1 at the same PCI address. Selfheal finished. No observed Link Down or GPU reset. amdgpu dcn401_set_mcm_luts warning at 16:05:27 also appeared before test. Kernel rejects hpmemprefsize=16G. No causal link established. Private evidence in egpu-lab009-cold.F7Inzk.

## LAB-013 translated DMA, 2026-12-27T16:49:49+03:00

LAB-013 | staged | Bazzite AMD/Intel only, NVIDIA unchanged. 4d5ca40 integrated at 79ab50a. Waiting for new boot. No commands scheduled. Bazzite 45.20261221 AMD on f8c55397. EAC readiness 9/10, passthrough default, RX DMA, Z1 identity. iommu=pt present since 0e92e30. NVIDIA helper documents DMA translation overhead. No evidence that this AMD setup requires it. This change only stops requiring or adding iommu=pt alongside explicit iommu.passthrough=0. Existing explicit conflicts are not removed automatically. No change to NVIDIA, non-Bazzite, or the upstream EAC notice. Two original fixture failures, 36 Python tests and modetest hint passed after patch. NVIDIA simulated only.

Backups and kargs diff in ~/.local/state/egpu-lab013.ZCcPW6. Installed egpu-kernel-cmdline and matching Selfheal source. Removed only iommu=pt via rpm-ostree. Both copies accept staged arguments via --written and simulated --check. Confirm new boot ID, Selfheal and hashes, rpm-ostree kargs, translated default and group types, ujust check-anticheat, Gamescope RX/DP/eDP and KDE. Recheck suspend and detach only with approval. Readiness is distinct from an EAC game test. No push.

### LAB-013 post-reboot check, 2026-12-27T16:52:44+03:00

LAB-013 | verified on Bazzite AMD 1f931d9b | EAC readiness 10/10. Translated default, RX on Gamescope and KDE. No further live actions approved. Bazzite Deck 45.20261221, kernel 7.3.9-ogc1.1. No iommu=pt in running or persisted arguments. Both retain iommu.passthrough=0. Selfheal completed, template and installed helper match integration. --check and --written passed. Groups: 28 DMA-FQ, 2 DMA (including RX), 1 identity (Z1). At 16:50:59 Gamescope selected RX 9060 XT, DP-1 1080p144, panel held Off and DRM master released. KDE on RX, DP enabled On and eDP disabled Off. No Link Down or GPU reset seen through 16:52. Prior dcn401_set_mcm_luts warning recurred at 16:51:06. EAC game launch, suspend and detach not tested on this boot. No publication.

User observation on boot 1f931d9b after LAB-013: the internal panel went completely dark with no visible residual glow. The external monitor briefly showed console output and a logo during boot, then displayed Game Mode and KDE correctly. The user heard normal audio through the monitor speakers. Playback was not reported separately for each session.

## LAB-014/015 baseline A, 2026-12-27 MSK

LAB-014/015 baseline A | Stage 0 accepted by owner. BDM stable for approximately three hours. LAB-012 shutdown guard next. No active claims or live actions scheduled. Boot 1f931d9b after LAB-013, Buddy kernel settings except iommu=pt, AMD tuning enabled. Owner reported overall stability under load and no noticeable effect from incidental errors. Earlier iGPU session excluded. After manual Waydroid GPU switch, DRM clients confirmed Black Desert Mobile and SurfaceFlinger on RX 9060 XT. Same two BDM PIDs across 2143 RX samples from 16:58:01 to 19:57:33 (2:59:32, max gap 6 s). DP-1 enabled On throughout samples. RX mean/peak: busy 32.5/76%, power 39.1/76 W, VRAM 3.48/4.00 GiB, edge 47.7/50 C, junction 50.4/53 C, memory 70.4/72 C. No logged Link Down, GPU reset, ring timeout or AMD-Vi event in checked interval. AER disabled. Waydroid cgroup read-only warnings at 16:58:02. No FPS or frame timing measurements. Process lifetime does not establish continuous gameplay. Post-LAB-013 suspend and Safe Detach remain separate checks. Private CSV in ~/.local/state/egpu-lab013.ZCcPW6/bdm-1655/.

## LAB-012 shutdown guard, 2026-12-27T20:53:09+03:00

LAB-012 installed | Bazzite AMD/Intel only, NVIDIA unchanged. 1439385 integrated at 2702b69. Hardware shutdown test pending. No power actions approved or scheduled. Kernel 7.3.9-ogc1.1 has no CONFIG_DETECT_HUNG_TASK and no active pstore backend. Original helper reproduced a repeat poweroff at marker ages 42 and 134 seconds in isolated fixtures. Actual reason for the earlier intermediate boots remains unverified. On Bazzite AMD/Intel, check sysctls and restore earlier writes on setup failure. No new marker without a working guard and configured pstore. A recent marker also needs newer readable dmesg evidence of a hung-task panic. Missing, truncated or differently formatted evidence can leave a restarted machine on. CEC and NVIDIA teardown unchanged.

44 Python tests plus modetest hint and bash syntax passed. Power operations and other platforms simulated only. Owner authorized installation without shutdown. System helper and Selfheal template verified identical to integration, SHA256 4e5f1612301ea8a451a985a678e6d579b57031454dfa2071f19d684ea0ea42d2. Backup ~/.local/state/egpu-lab012.hIOQv0. No service restart. Pending separate approval for Safe Detach, reconnect, poweroff and quick manual power-on, then check boot count and shutdown log. No push.

### LAB-012 before poweroff, 2026-12-27T20:55:20+03:00

LAB-012 one approved KDE detach and reconnect completed. One poweroff approved next. After boot inspect journal, egpu-shutdown.log and boot count. Do not repeat power actions. On 1f931d9b after LAB-013, Waydroid stopped. KWin RX before detach at 20:54:21. Audio and RX removed by 20:54:28. eDP On, KWin Z1 verified. USB4 disconnect 20:54:39 and reconnect 20:54:48. RX returned as card0 instead of card1. DP On and eDP Off at 20:54:55. KWin RX verified at 20:55:03. Private evidence ~/.local/state/egpu-lab012.hIOQv0/cycle-2054. Owner instructed to wait 15 seconds after shutdown and power on once.

### LAB-012 post-boot, 2026-12-27T20:58:16+03:00

LAB-012 passed one docked power cycle on Bazzite AMD after KDE Safe Detach and reconnect. No repeat poweroff. No pending commands or live approvals. 1f931d9b poweroff requested 20:55:27 MSK. At 20:55:31 helper logged unavailable hung-task sysctls. Direct next journal boot d87a3b05 at 20:56:17. Shutdown service completed 20:56:27 (56 s after the guard log, within the old 150 s window). No intermediate boot or poweroff request, no marker present. Selfheal finished and both helper hashes match the patch. Translated DMA default. Gamescope on RX 9060 XT at 20:56:35, DP-1 1080p144, eDP held Off, DROP_MASTER successful. Owner reports apparent first-try start with no extra flicker or visible console text. No causal inference for those visual observations. No induced panic or independent warm reboot test.

## LAB-014/015, 2026-12-27T21:04:46+03:00

LAB-014/015 profiles installed, C staged only. Still booted on A (d87a3b05). No reboot authorized or scheduled. Approved local install without reboot. Topic 1b9381f integrated at 4529734 with LAB-013. Bazzite 83N6 AMD path, automatic DPM only on removable 1002:7590. NVIDIA behavior unchanged in fixtures. 49 Python tests and modetest hint passed. Installed egpu-generic with Bazzite substitutions and egpu-kernel-cmdline plus matching unrendered Selfheal templates. Backups and full kargs in ~/.local/state/egpu-lab014.jHpYs5. /etc/nv-egpu-buddy/legion-go-s.conf selects distribution and upstream tuning. Exactly five arguments removed from next deployment as documented in docs/LEGION-PROFILES.md. Live cmdline unchanged, keeper active. Both checks passed on simulated next cmdline and actual persisted configuration. Runtime port guards, error masks and EAC settings retained.

After a separately confirmed reboot verify C, new boot, effective parameters, Selfheal hashes, BAR size, IOMMU and EAC, RX outputs and actual Waydroid render mapping before comparing to A. Observe boot enumeration and Safe Detach with approval. No hardware evidence yet for C or D. No publication.

## LAB-014 C boot check, 2026-12-27T21:09:02+03:00

LAB-014 C boot verified on 22eb36aa. EAC 10/10, RX in Game Mode and KDE. Waydroid stopped and still configured for renderD128 (now Z1). No further live actions approved. Bazzite 45.20261221 7.3.9-ogc1.1. Booted and persisted args match C excluding deployment paths. Both helper pairs verified, Selfheal succeeded. host_reset and clx Y. Negotiated PCIeHotplug+, PME+, DPC+, LTR+, AER- via ACPI. Buddy port masking still logged. RX runtime PM control on, manual DPM, 3D_FULL_SCREEN, keeper active. Default DMA translated. Previous dcn401_set_mcm_luts warning recurred.

A (d87a3b05) RX initialized at +5.132 s, Z1 +5.937 s. C first enumerated RX +1.074 s, root port 00:03.1 Link Down +1.568 s, Z1 initialized +5.204 s, Cardwire resolved Z1 +13.574 s, Link Up +14.456 s, RX initialized +15.473 s. Gamescope selected RX +20.095 s. No further Link Down or GPU reset through 21:08 MSK. Multiple kernel arguments changed together. Full 16384 MiB BAR. DP-7 1080p144, eDP off, DROP_MASTER succeeded. KWin RX. RX renderD129, Z1 renderD128 on this boot. Verify mapping before Waydroid load. No C load, suspend or detach test yet. Private boot-C files in ~/.local/state/egpu-lab014.jHpYs5.

### LAB-014 C dock cycles, 2026-12-27T21:13:19+03:00

LAB-014 C passed one idle Safe Detach and reconnect in each of KDE and Game Mode on 22eb36aa. RX renderD129, Waydroid previously set to Z1 renderD128. No live actions pending. Each cycle authorized. KDE KWin RX -> Z1 -> RX verified via D-Bus. Audio and RX removed 21:10:57 MSK, eDP On 21:10:58. Physical link down 21:11:05, up 21:11:24. DP-7 On and eDP Off 21:11:30. Game Mode started RX 21:11:48. Detach 21:11:59, Gamescope Z1 1200p120 at 21:12:00. Audio and GPU removed by 21:12:02. Link down 21:12:25, up 21:12:38. RX 1080p144 at 21:12:43 with eDP held Off, DROP_MASTER successful. Switch rc=0 at 21:12:49. Same Gamescope PID 90148 at 21:13:00. Use journal and direct process check for Gamescope, the sampler's exact-name pgrep missed it. Both BARs on reattach 16384 MiB. No observed GPU reset, ring timeout or DMA fault during cycles. No subjective lag, audio or backlight assessment inferred. Private logs egpu-lab014.jHpYs5/cycles-2110. C load and suspend still pending.

### LAB-014 C Game Mode visual observation, 2026-12-27T21:16:38+03:00

LAB-014 C dock cycles passed functionally. User saw transient distortion then a blink and normal picture on Game Mode reconnect. HDR transition observed, cause unconfirmed. No live actions pending. Boot 22eb36aa journal (MSK): Gamescope selected DP-7 1080p144 at 21:12:43.301, client reported server HDR false at 21:12:43.927, Gamescope enabled HDR at 21:12:49.243. Steam systemdisplaymanager logged the same resolution and refresh rate. Ordinary Game Mode entry also went from 1080p144 at 21:11:48.696 to HDR enabled at 21:11:54.757. Same mode reselected at 21:13:12. No precise visual timestamp to identify the blink. No evidence tying distortion to the profile C kernel argument changes.

### LAB-014 C docked idle suspend, 2026-12-27T21:19:08+03:00

LAB-014 C docked Game Mode resumed with the same Gamescope process after a 7.63 s s2idle cycle. Wake source unresolved. No further live actions approved. Boot 22eb36aa. Authorized one transition and suspend without a game. RX 9060 XT, DP-7 1080p144, HDR enabled before suspend. Journal 21:17:50.809 to 21:17:58.436 MSK includes suspend and resume overhead. Kernel success 1 fail 0, last_hw_sleep 0, no confirmed deep residency. Wake IRQ 9 ACPI. Gamescope 153790 survived. At 200 ms sampling DP-7 enabled On by 21:17:58.642, eDP enabled On 21:17:58.441 to disabled Off by 21:17:59.647. DROP_MASTER succeeded, manual DPM restored, Buddy skipped brightness watchdog. Four pciehp command timeouts on ASMedia bridge 06:00.0 and two ioremap errors. No observed Link Down or GPU reset. Prior A had bridge timeouts during detach, no matched sleep comparison. Private measurements in egpu-lab014.jHpYs5/sleep-C.dLB7dc. Probe stopped. BDM load and longer sleep untested.

### LAB-014 C owner-run Horizon sleep and idle wake clarification, 2026-12-27T21:23:41+03:00

LAB-014 C Horizon resumed normally after button wake and owner closed it manually. Earlier idle suspend woke spontaneously. Trigger unknown. No further live actions approved. Boot 22eb36aa. First idle cycle via systemctl: owner confirmed spontaneous wake, steamos-powerbuttond reported 2438 ms suspended, wake IRQ 9 ACPI. Second cycle via short power press and Steam with Horizon Zero Dawn Remastered (2561580) running since 21:18:25 MSK: kernel entry 21:20:18.154, exit 21:21:06.438, steamos-powerbuttond reported 40772 ms suspended. Owner woke with button, IRQ 7 pinctrl_amd. Same Gamescope PID 153790 saw DP-7 again. Buddy held eDP Off by 21:21:07.574, DROP_MASTER succeeded, AMD tuning restored by 21:21:12. Steam removed game at 21:21:28 following manual exit. Kernel success 2 fail 0, hardware sleep counters zero. Each cycle had four 06:00.0 pciehp timeouts and two ioremap errors without observed GPU reset or Link Down. Game presence and suspend request method both changed. Repeat idle via power button to check spontaneous wake separately. BDM load still pending.

### LAB-014 C idle power button control, 2026-12-27T21:26:39+03:00

LAB-014 C idle power-button suspend restored RX and Gamescope. Owner confirmed manual button wake after 25.64 s of suspend. Earlier systemctl idle wake unexplained. No further live actions approved. Boot 22eb36aa. No game. Short power press 21:25:02 MSK, Steam dbus-send path. Kernel s2idle 21:25:04.634 to 21:25:35.459, steamos-powerbuttond reported 25644 ms suspended. IRQ 7 pinctrl_amd. Kernel success 3 fail 0. Gamescope 228941 RX 1080p144 HDR before suspend, same process rediscovered DP-7. DP On by 21:25:35.664, eDP disabled Off by 21:25:36.669. Buddy DROP_MASTER succeeded and tuning restored by 21:25:40. Same four 06:00.0 pciehp timeouts and two ioremap errors. No observed Link Down or GPU reset. Private logs egpu-lab014.jHpYs5/button-C.bAbU4e. Probe stopped. BDM pending.

### LAB-014 C early BDM load, 2026-12-27T21:55:41+03:00

LAB-014 C BDM load started. Owner switched Waydroid to RX renderD129 and manually relaunched BDM at 21:49:36 MSK. Early samples only. Long run pending. Boot 22eb36aa KDE. First launch 21:31:43. Second PID 505468 still running at 21:55:04. Waydroid live gralloc and only configured DRM bind both RX 09:00.0, Mesa EGL, Radeon Vulkan, persist.waydroid.no_presentation true. Per-process DRM descriptors inaccessible unprivileged. FPS and preset unverified. AMD manual 3D_FULL_SCREEN. Two 31-point 1 Hz card-wide series starting 21:54:03 and 21:54:52. Mean utilization 31.5% and 39.5%, maximum 38% and 55%. Power 36–41 W, VRAM 3002–3049 MiB rounded, maximum edge/junction/memory 48/51/71 C. No matching kernel events for Link Down, GPU reset, ring timeout or audio DMA errors from 21:31:40 through 21:55:22. Port masking remains a limitation. No continuous monitor left running.

### LAB-014 C BDM follow-up, 2026-12-27T23:06:21+03:00

LAB-014 C BDM PID 505468 still running after 76 min at 23:05 MSK. No logged PCIe loss or GPU reset. Variable load. Check end of run before D. Boot 22eb36aa KDE. Owner relaunched 21:49:36, process observed through 23:05:58. Live gralloc RX renderD129, no_presentation true. Buddy flight.log 21:49:39–23:05:34: 1143 card-wide samples, gap at most 5 s, all 09:00.0 manual. GPU mean 22.7%, median 13%, peak 100%, 470 readings below 10%. Power mean 31.6 W peak 78 W. Edge 42–50 C. No game-specific FPS data. Separate 31-point interval 23:05:05–35: mean 36.8%, VRAM 3934 MiB, max junction 48 C, memory 70 C. Kernel from 21:31:40 through 23:05:58 showed no Link Down, GPU reset, ring timeout or audio DMA errors. Port masking limits interpretation. gdbus segfault 22:26:25, no available coredump or established link to game. Recorder line 95 repeatedly reads /proc//environ in KDE with empty Gamescope PID, also before the test. GPU samples preserved. No settings changed.

## LAB-016, LAB-020 — audit as of 2026-12-28T01:51:44+03:00

Codex session lab-20261227-233823-msk. The owner requested alignment with upstream rules and regular checkpoints. Work resumed from 5783dd3 after a usage limit interrupted the session. Verified public base 4ae6d0d. No PRs were open at the time. Tested local integration a637e56.

- Checked each of nine branches in a separate temporary directory using git archive. git diff --check, Bash syntax and Python AST checks passed for the changed files. Final diffs contain no local coordination files, LAB IDs or owner-specific paths. Earlier experimental profile commits may contain LAB IDs. This branch is excluded from submission.
- modetest 567304e covered four combinations of platform and tool availability in a shell test. Python tests by branch included KWin 92bf19a (10), Gamescope 2eed183 (7), panel f94ff1a (18 including the seven Gamescope tests), repeated attach 79fb229 (5), IOMMU 021f711 (6), shutdown 1439385 (8), recorder 5bdd601 (4) and profiles ff239b1 (5). Integration passed 56 distinct Python tests and the shell test. The recorder and attach fixtures disable shell startup files.
- Tested the actual templ and differs functions from install.sh for six changed system helpers using temporary paths, UID 1000/1001 and Bazzite flag 0/1. All 24 outputs passed syntax and reproducibility checks. The Bazzite UID 1000 templates passed 39 tests on rerun. User hook installation and removal were exercised in a temporary home. Reviewed system file mapping and Selfheal. No full OS update, installation, removal or Selfheal cycle was run for the new revisions.
- Recorder fixtures reproduced stale Steam data and an empty PID lookup on the original release. IOMMU tests included partial output from a failed rpm-ostree command. The separate panel hold path checks the model, OS, install type, mode and APU. The new revisions were not tested on physical hardware, NVIDIA, SteamOS or CachyOS. The plugin was unchanged and was not rebuilt.
- Profiles ff239b1 remain local experiments. The independent IOMMU policy and profile changes overlap in rpm-ostree handling. Integration verified preservation of custom pci= arguments on C/D. Recheck the base and overlap before any profile submission. Nothing was published.

## LAB-023 — Missing modetest on Bazzite, 2026-12-28T02:06:14+03:00

The previous hint at 567304e failed the new guidance check. Topic 321a029 passed all eight terminal checks and 32 final-dialog cases with simulated tool availability, platform, component set, GUI mode and result. A Zenity stub returns failure to simulate closing the warning. No package or reboot commands run. The integration at e17f3ad passed the same shell matrix, Bash syntax checks and 56 Python tests. No real Zenity, Decky or OS installation was run. Decky uses the existing install.sh log path and has no new popup. No release or remote changes.

## LAB-025 — Real Zenity warning, 2026-12-28T02:10:36+03:00

Captured the warning from installer/steamos-egpu-buddy at 321a029 using Zenity 4.2.2 in English on a private Xvfb display. Verified title, complete instructions, command, reboot reminder and OK button. Native KDE window decorations may differ. The installer and package command were never executed. The PNG is outside Git in the owner's Pictures directory under EGPU-Buddy-4oy4_ehw/modetest-bazzite.png.
