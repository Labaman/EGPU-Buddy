# EGPU Buddy integration plan

## Routing review on 30 December 2026

Integration `63331de` on Bazzite 45.20261228, Legion Go S 83N6, Z1 Extreme and AG02 RX 9060 XT. Upstream was `fe1291d` at review. PRs [#14](https://github.com/denver8989/EGPU-Buddy/pull/14) and [#15](https://github.com/denver8989/EGPU-Buddy/pull/15) merged. [#16](https://github.com/denver8989/EGPU-Buddy/pull/16) and [#17](https://github.com/denver8989/EGPU-Buddy/pull/17) were open. The older plans below describe earlier revisions.

| Area | Evidence and next decision |
| --- | --- |
| KDE | Keep #16 separate. It checks the current KWin route before skipping logout on monitor return. |
| Gamescope | #17 at `02e7ed3` already covers startup and a limited panel fallback. Keep its published scope. Review the fork's dynamic AMD adapter selection separately after upstream review. |
| Attach | Use local candidate `b452605` after reviewing the landing of #17. Recheck the saved-output decision and manual recovery on the accepted base. The old `b977a73` topic predates these checks. Replay automatic, explicit panel, missing and returning DP, pending game, duplicate IDs and forced recovery. |
| Display power and color | The panel and DP topic tips `ed7d659` and `67bdc6d` have identical trees. Use one lineage after the hook lands. Apply the tested color fix `2be3b96` once. Retain the tested hardware gates for DRM writes. |
| Decky | Keep the shortcut change separate. It exposes existing actions. |
| Other fixes | Review Flight Recorder, explicit DMA policy and shutdown independently. Keep local boot policy and coordination files out of upstream PRs. |

The Gamescope startup hook and attach handler run at different times. The first selects a GPU at launch. The second decides whether to restart a running session. Keep the two decisions consistent with the same replay cases. Never source user session code in the privileged handler.

### Attach candidate on upstream 0.7.324

Local branch `local/attach70` starts at `fe1291d`. Its diff contains only `egpu-generic` and `tests/test_bazzite_attach.py`. Never merge the entire integration branch into an upstream topic. The seven-line guard from integration `d1ef65a` is already included. Integration `d1ef65a` is installed on the Legion, including the Selfheal copy. The fork topic is `fix/bazzite-gamescope-attach` at `b452605`.

The initial extraction failed five fixture cases. Without a concrete AMD adapter and connector, it could discard the move marker or skip stock audio and wake actions after restart. The revised path preserves those actions. A deferred switch also clears the marker and skips audio and wake.

| Offline check | Result |
| --- | --- |
| Candidate on upstream | 37 tests passed including 22 Attach tests |
| Candidate with #16 and #17 applied | 53 tests passed. Both PR heads also merge independently without conflicts |
| Integration | 99 tests passed. Both simulated AMD pairs agreed on all 28 cases |

The combined PR simulation matched integration on the Legion pair. On the second simulated pair, #17 left the panel adapter unspecified in four cases involving an unavailable monitor. The replay starts with an explicit simulated route for the running process, so matching attach actions do not establish the same launch behavior. Keep the narrower #17 fallback and broader fork logic distinct. Verify the merged hook before submission. The subsequent hardware check covered Automatic with explicit adapter and connector settings. With DP initially absent, Steam appeared on the handheld. Reconnecting DP moved Steam to RX and disabled the panel. The owner confirmed normal KDE colors. Missing and wildcard route cases were simulated only.

### Monitor return on 63331de

With USB4 attached and DP disconnected at launch, Gamescope selected Z1 Extreme and eDP-1 both in Automatic and with DP-1 saved. The saved preference survived the fallback. Reconnecting the monitor triggered one Gamescope restart per run on RX and DP-1. Buddy reported success both times. The panel was disabled and Off and the default audio sink moved from the speakers to the RX HDMI device. These checks cover routing without a game. Audio playback and a monitor that returns under a different port name were not tested.

The owner confirmed both Automatic and saved DP-1 runs. Steam appeared on the handheld before reconnecting DP, switched to the monitor automatically, and the panel backlight went fully dark. KDE colors were normal after both runs.

The separate explicit eDP-1 test kept Steam on the panel through DP reconnect. In that mode Horizon Zero Dawn Remastered used the RX graphics engine while Gamescope used Z1. This result is specific to the tested title and configuration.

## Historical integration 8812673 — 0.7.324

Upstream now includes PRs #14 and #15. Keep the NVIDIA monitor fallback from fe1291d. For Bazzite 83N6 with RX 9060 XT, topic 67ca8ed handles automatic monitor return in a running KDE session. See [LAB-048](agent-context/LABAMAN.md#lab-048) for evidence and pending checks. Keep this change separate from the Gamescope attach topic.

## Historical upstream sync — 29 December 2026

Integration c907d23 includes upstream 0.7.323 at e40f89e. The installer hint is now upstream via [PR #14](https://github.com/denver8989/EGPU-Buddy/pull/14). The eight fixes remain in the build. Seven are still separate upstream candidates. KWin is next. Runtime and tests match 7a01921.

## Historical integration — 29 December 2026

LAB-041 selected `local/legion-base` (7a01921). Integration c6c2035 has the same
runtime and tests. Retain the installer hint, KWin and Gamescope routing,
panel handling, duplicate attach guard, shutdown guard, explicit DMA policy
and Flight Recorder correction. Keep the 83N6 boot policy local to the fork.
The recorder-free comparison and detector prototype are historical only.

On Bazzite rpm-ostree with the AMD/Intel installation marker on 83N6, Buddy
keeps the upstream AMD tuning flow and requires the PCI reservation,
`pcie_ports=native` and `thunderbolt.host_reset=0`. It skips adding
`pcie_aspm=off` and `thunderbolt.clx=0`. Existing flags are not purged.
A fresh PCI token includes `noaer`. The recognized diagnostic token below
stays intact without it. Explicit `iommu.passthrough=0` suppresses adding
`iommu=pt`. Check for pre-existing conflicts before migration.

The profile file is ignored. Keep it with the older scripts for rollback.
Before deployment compare the installed and Selfheal copies with the candidate
after installer substitutions. Review update and removal paths. Hardware
coverage below belongs to the older build.

## Installed baseline — 29 December 2026

Use the [December 29 configuration](docs/LEGION-PROFILES.md#primary-configuration-on-29-december-2026)
on the full integration build. Retain upstream RX tuning and the distribution
kernel policy with three explicit arguments. Keep D as the previous rollback
pair. The private D archive and its installation example below target D only.

[LAB-035 evidence](agent-context/LABAMAN.md#lab-035) separates this boot
from earlier functional coverage. Reuse those results when reviewing the
profile layer. Retest affected behavior after a relevant change or regression.
The reduced patches have only been exercised offline.

## Historical comparison without the recorder fix — 29 December 2026

LAB-037 assembled `local/legion-minimal` from the verified upstream master
`4ae6d0d` (0.7.322). This is an offline comparison build. The installed
configuration above remains the hardware baseline.

| Local commit | Original topic delta | Purpose |
|---|---|---|
| be27a9b | 55f62d8 | Explain drm-utils on Bazzite when modetest is missing |
| 061871b | ad84b77 | KWin routing |
| d8f0d35 | 021711a | Game Mode routing |
| 63996dc | 021711a..ec7c706 | Panel handling after Game Mode routing |
| 4c5e50e | b977a73 | Repeated attach |
| 93f6bd1 | 1439385 | Shutdown guard |
| b1ebfb9 | 6944fb0 | Explicit translated DMA |
| c632257 | 6170121..7a01921 | Local 83N6 boot policy only |

Single hashes in the second column are relative to 4ae6d0d. Use the original
reviewed topics for individual upstream PRs. The cumulative branch includes
local policy and must stay separate. Verify current upstream again before
submission. The first installer change gives instructions only.

The recorder correction is part of the selected build. [Omission results](agent-context/LABAMAN.md#lab-037) cover the
known tradeoff. Neither branch reads the experimental profile file. Keep
the current integration for rollback. No new UI or persistent device marker.

## Historical local candidate — 29 December 2026

LAB-036 keeps the installed LAB-035 system intact. The separate branch
`local/legion-base` at `7a01921` starts from `6170121` with eight fixes and
no profile layer. It keeps the original AMD tuning flow and the independent
DMA fix. Only the command line helper and its tests differ from that base.
The candidate ignores the experimental profile file. Keep the previous
integration scripts and configuration together for rollback.

See [scope and validation](agent-context/LABAMAN.md#lab-036). For LAB-037
compare the resulting tree with the six-topic baseline and assess the installer
hint and recorder independently. Do not merge this branch over integration
to remove profiles. Their additions are absent from its base and would survive
an ordinary merge. Keep tuning options and plugin controls deferred.

## Historical candidate review — 28 December 2026

28 December 2026. This scope supersedes the earlier eight-topic submission plan for the Legion baseline. The original plan below remains historical. Target Bazzite Deck 45.20261228, 83N6, AG02 with RX 9060 XT. Upstream reference 0.7.322 at 4ae6d0d. Preserve NVIDIA paths. At that checkpoint D was active with C available for rollback.

| Candidate | Reason to retain | Scope |
|---|---|---|
| KWin ad84b77 | Recompute DRM routing after the session changes | KDE detach and return |
| Gamescope 021711a | Select the connected external output and respect detach | Base for panel topic |
| Panel ec7c706 | Fully disable eDP and release it on return to the APU | Apply above Gamescope |
| Repeated attach b977a73 | Avoid restarting a correctly routed session on duplicate events | Resume with a running game |
| Shutdown 1439385 | Prevent a recent marker alone from causing another poweroff | Regression protection, no real panic tested |
| IOMMU 6944fb0 | Preserve explicit translated DMA for EACv2 | Compatibility requirement |

These six topics are a conservative candidate. The removal review below covers software behavior only. Keep installer and removal wiring for the hooks. Keep drm-utils installed on Bazzite for modetest. Its installer hint and the Flight Recorder fix are outside the functional set. No audio, telemetry, update-channel or additional kernel workaround belongs here.

**Local reproduction only.** Apply the profile layer after core to reproduce [D](docs/LEGION-PROFILES.md) with distribution kernel policy and automatic RX tuning. Do not silently change upstream defaults. C also passed the main functional tests. Existing kernel arguments and the administrator-owned configuration must be checked separately. Applying source patches alone does not migrate them.

**Rebuild and verify from the fork root** with Bash and the pinned local commits. The temporary index leaves the checkout untouched. The combined patch is a review artifact. Use separate topic branches for any future submissions.

```bash
set -eo pipefail
tmp=$(mktemp -d)
export GIT_INDEX_FILE="$tmp/index"
git read-tree 6170121
for rev in 55f62d8 a1f5e9b; do git diff --binary 4ae6d0d "$rev" |git apply -R --cached;done
git diff --cached --check 4ae6d0d
git diff --cached --binary 4ae6d0d > "$tmp/01-core.patch"
git diff --binary 6170121 51c711b -- system tests docs/LEGION-PROFILES.md > "$tmp/02-local-profiles.patch"
unset GIT_INDEX_FILE
mkdir "$tmp/check"
git archive 4ae6d0d|tar -x -C "$tmp/check"
echo "$tmp"
for patch in "$tmp"/*.patch; do
git -C "$tmp/check" apply "$patch"
(cd "$tmp/check"; python3 -B -m unittest discover -s tests 2>&1 |tail -4)
done
sha256sum "$tmp"/*.patch
git diff --name-only 4ae6d0d 51c711b -- system packaging uninstall.sh |grep -v 'flight-recorder'|while read f; do git show "51c711b:$f"|cmp - "$tmp/check/$f";done
echo verified
```

The reduced tree has only been tested offline. Compare future upstream changes against these behaviors first. Avoid repeating hardware tests unless a relevant runtime path changes or a regression appears.

## Removal review and installation — 28 December 2026

**Decision.** Keep six behavior changes for the full Legion scenario, including EAC readiness and rapid cold start after detach. This is the smallest set supported by this review. A smaller implementation of the same behaviors remains possible. The profile layer is local policy. Do not remove the recorder or warning from an already working machine just to match this candidate.

| Omitted runtime change | Offline result with tests retained | Consequence |
|---|---|---|
| KWin routing | Four failures including AMD reattach, removal and renumbering | Stale pins can keep KWin on the wrong GPU. |
| Gamescope routing | A no-op hook failed four routing assertions. One installer fixture could not run with the stub. | RX and the external connector are no longer selected explicitly. Detach can inherit old preferences. The panel launcher also depends on this hook. |
| Panel above Gamescope | Four assertions failed including brightness, other APU outputs, DRM lifetime and device scope. Nine tests lost required interfaces. | The original path cannot guarantee a completely dark panel and correct restoration on this Legion. |
| Duplicate attach guard | One failure with Gamescope already on the dock and the moved marker missing | The old decision requests an unnecessary switch. No proof that every wake loses a game. |
| Shutdown guard | Six failed subcases including marker ages 42 and 134 seconds with no backend | A quick boot after detach and poweroff can request another shutdown. |
| Explicit DMA policy | Five failures including Selfheal, staged arguments and read failures | Buddy again requires iommu=pt despite explicit iommu.passthrough=0. This test does not launch an EAC game. |

Method: start from 01-core.patch on 4ae6d0d. Reverse each topic's runtime delta only (system, packaging, install.sh and uninstall.sh), run the same 51 discovery tests in a disposable tree and restore before the next case. For panel use 021711a..ec7c706. Removing the entire Gamescope and panel stack together produced four failures and 18 fixture errors. For the separate routing check replace only the session hook with a shell no-op and run test_bazzite_gamescope.py. Missing fixture interfaces are not device failures. No physical rollback was performed.

### Historical D installation on an existing Bazzite Buddy 0.7.322 AMD system

The local archive already includes both patches and a copy of the matching local prebuilt directory. Do not reapply the patches or distribute this private bundle. Check SHA256SUMS in the archive directory with `sha256sum -c SHA256SUMS`, then extract into a new directory with `tar -xzf legion-D.tar.gz` and enter `legion-D`. The current machine already has the working integration. Install only when rebuilding. This procedure is for the same release, not an upgrade or a fresh OS.

1. Save work. Back up the current Selfheal source, profile and boot arguments before the installer replaces the persistent copy. Keep the existing desktop app and Decky installation. Do not overlay all-ways-egpu, legacy panel services or Cardwire edits. Ensure modetest is present (drm-utils on Bazzite). Run the following in Bash as the desktop user.

```bash
(
  set -eu
  test "$(cat VERSION)" = 0.7.322
  command -v modetest
  test -d prebuilt
  persist="$HOME/.local/share/steamos-egpu-buddy"
  test "$(cat "$persist/VERSION")" = 0.7.322
  test "$(cat /etc/nv-egpu-buddy/gpu-vendor)" = amd
  backup=$(mktemp -d "$HOME/.local/state/egpu-before.XXXXXXXX")
  echo "$backup"
  cp -a "$persist" "$backup/source"
  cp /etc/nv-egpu-buddy/legion-go-s.conf "$backup/previous.conf"
  rpm-ostree kargs > "$backup/kargs"
  cat /proc/cmdline > "$backup/cmdline"
  printf '%s\n' kernel_profile=distribution amd_tuning=automatic > "$backup/D.conf"
  sudo install -o root -g root -m 0644 "$backup/D.conf" /etc/nv-egpu-buddy/legion-go-s.conf
  EGPU_COMPONENTS=core,session EGPU_AUTO_YES=0 ./install.sh --amd
  rpm-ostree kargs | cmp "$backup/kargs" -
)
```

2. This assumes the existing translated DMA and distribution PCIe policy. Check [profile instructions](docs/LEGION-PROFILES.md) if the five arguments are still present. Do not automatically delete custom arguments. Verify the persistent copy includes both session hooks and the modified helpers. Keep upstream automatic updates disabled for this local build. Reboot with the dock connected once ready. Verify RX routing in both sessions, panel state, automatic DPM, Selfheal and `ujust check-anticheat`. Use Safe Detach before unplugging.
3. For rollback, restore the saved profile with sudo install as above, enter the saved source directory and rerun the same core/session installer. Compare boot arguments against the snapshot before reboot. The installer does not pin the local source across upstream updates.

### Upstream scope

Use the six individual branches above. Submit Gamescope before panel and rebase panel on the accepted hook. Review KWin, DMA policy, shutdown and duplicate attach separately. Exclude local profiles, hardware notes, archives and coordination files. Recheck each diff against the then-current upstream. No publication is part of this review.

## Historical plan

**28 December 2026 · LAB-027 · planning only · integration/legion-go-s**

First align the fork with the upstream author's engineering and agent rules. Resume device testing only after the review and local verification are complete. This file belongs to the fork. Exclude it from every upstream PR.

## Starting point and authority

- Upstream [master at 4ae6d0d](https://github.com/denver8989/EGPU-Buddy/tree/4ae6d0d) (0.7.322) was checked against the remote on 28 December. The integration snapshot before this plan is `0b97fcb`. Two documentation commits follow the last locally tracked origin integration tip `5ab245c`. Recheck refs when resuming.
- Read the pinned [upstream agent contract](https://github.com/denver8989/EGPU-Buddy/blob/4ae6d0d/AGENTS.md) and [engineering rules](CLAUDE.md). Use the [fork policy](AGENTS.md) for coordination and publication. Keep the upstream rules intact. Record any new conflict before acting.
- [Evidence](agent-context/LABAMAN.md), [task ledger](agent-context/ACTIVE_TASK.md), [history](agent-context/HISTORY.md) and [eight PR drafts](agent-context/LABAMAN-PR-DRAFTS.md) serve different purposes. A completed local task does not certify its current branch tip on hardware. Changes after `1d51760` have no installation record in the handoff.
- The author's rule is one hardware scenario per fix. Separate reviewable PRs are our proposed delivery strategy. No explicit PR size limit was found. Keep the integration branch as the combined test source only.
- This plan authorizes no installation, service restart, session change, test on the device, push, PR, workflow or release.

## 1. Establish ownership and a reproducible baseline

1. Read [handoff](AGENT_HANDOFF.md), the full ledger including deferred work, AGENTS.md and CLAUDE.md. Check status, both diffs, recent commits, worktrees, branch tips and remote refs. Preserve unrelated work, the index and untracked .codegraph/. If upstream has moved, review its rules and fixes first. Drop superseded work from the candidate list without rewriting published branches.
2. Claim one follow-up at a time in the integration ledger before edits. Use the next available LAB ID, ISO timestamp with offset, session, scenario, approval, owned paths and next checkpoint. Reference existing IDs as evidence. Keep one current heading per ID. Read the integration ledger via git show when in a topic worktree. Recheck ownership and git state before each mutation.
3. Preserve upstream ledger and handoff sections verbatim. Keep local coordination, plans, hardware records and drafts on integration in English. Never import upstream approvals, access another agent's sessions, run the global handoff helper or publish coordination to master. At checkpoints update the ledger, history and handoff with remaining work, dirty files, running commands and actual permissions. Release ownership on stop.
4. For each topic record base, tip, touched paths, report, affected scenario, known working paths, prior tests and missing evidence. Read all available report sections. If the report cannot distinguish causes, propose scoped logging and keep the conclusion open. Reuse an existing upstream mechanism before adding a helper.
5. Compare the published topic with upstream and then with integration. Account for every integration-only runtime line, including merge conflict resolutions. Use a separate worktree per edit. Start independent candidates from the verified base. Preserve published tips and avoid force-pushing.

**Exit** — Each of the nine topics has an owner or an explicit hold, evidence and an isolated diff. The next agent can reconstruct the review from git and the ledger.

## 2. Review scope before changing behavior

For each changed hunk in a shared file, identify the exact upstream condition from CLAUDE.md section 1 and the unchanged fallback. Check the installed choice, track and recorded platform facts. An AMD PCI device alone cannot select the AMD/Intel installation. Keep AMD behavior in egpu-generic where possible. Explain each necessary installer, shared helper or session entry point.

- Compare the original commands, arguments, generated files and side effects outside the target scenario. Inspect unconditional initializers, new reads, logging, wrappers and cleanup as closely as the primary action. Move stray behavior inside its condition. A passing simulation alone cannot waive the author's source-level rule.
- Keep the default NVIDIA path on SteamOS and CachyOS, Bazzite NVIDIA, ROG Ally/XG Mobile, SteamOS AMD and the separate NV GPU Buddy track distinct. The Bazzite package hint is OS-specific. Its intended Bazzite scope includes NVIDIA users of the eGPU installer. It must not change their GPU routing. Do not silently extend an AMD hardware result to Intel.
- Trace install, upgrade, vendor switch, Selfheal and uninstall. Preserve user-owned files, permissions and symlinks. Require bounded waits and a safe exit for boot or shutdown changes. Never remove an in-use PCI device or reauthorize an occupied dock. Keep the upstream update source and the fork's update policy unchanged.
- Classify each topic as ready for local verification, needs changes, blocked on evidence or fork-only. Keep potential universal fixes scoped to the report until the maintainer agrees to widen them.

### Topic review order and acceptance criteria

All branch names below are relative to `fix/`. Tips identify the starting snapshot. The table lists checks to perform, not newly verified results.

| Topic and tip | Review work | Evidence required to advance |
|---|---|---|
| bazzite-modetest · 321a029 · LAB-002/023 | Compare install.sh, installer/steamos-egpu-buddy and docs/TECHNICAL.md. Distinguish the package label from the core-only warning. Check successful GUI completion, failure and cancellation. | Bazzite suggests drm-utils when missing. Arch-based paths retain libdrm. No automatic install or reboot. Terminal and Zenity scopes match the documentation. |
| bazzite-amd-recorder · 5bdd601 · LAB-016 | Review egpu-flight-recorder loop state, the unconditional bazzite_kde assignment and limiter wrapper. Verify what desktop-wayland actually detects before claiming KDE exclusivity. | A vanished reaper leaves no stale CPU sample. A live desktop game retains CPU data. No empty PID lookup on the target path. Card data, Gamescope limits and unrelated paths remain intact. |
| bazzite-amd-iommu · 021f711 · LAB-013 | Audit egpu-kernel-cmdline independently of profiles. Check running and staged deployments, pending state, token boundaries, timeout, empty and partial failure output. | Explicit translated DMA prevents adding iommu=pt on the relevant deployment. No silent removal of existing tokens. Failed reads prevent writes. No claim of game compatibility. |
| bazzite-amd-shutdown-guard · 1439385 · LAB-012 | Trace arming, sysctl restoration, marker lifetime, timestamps and pstore matching in egpu-shutdown-teardown. | A rapid normal boot cannot trigger repeat poweroff from a marker alone. Recovery requires matching newer evidence. Simulate panic only. |
| bazzite-kwin-env · 92bf19a · LAB-001/007 | Compare packaging/bazzite/egpu-kwin-env before and after inherited pins. Cover reordered DRM nodes and explicit overrides. | RX to APU to RX works without stale pins. Document the ambiguity of an override identical to the last generated value. |
| bazzite-amd-gamescope · 2eed183 · LAB-003 | Trace install.sh and egpu-amd-session-env for steam and ogui-steam, missing or ambiguous outputs, user scripts and switching vendors. | Only an eligible connected removable GPU is selected. Respect explicit preferences and Safe Detach. Restore the original NVIDIA hook on switch and remove managed files on uninstall. |
| bazzite-legion-panel · f94ff1a · LAB-004/005 | Review only the delta above 2eed183. Inspect egpu-generic, egpu-panel and egpu-crtc-off.py, including child checks, DRM ownership, retries and cleanup. | Require Bazzite AMD, 83N6, APU 1002:15bf, removable RX 1002:7590 and the actual Gamescope route. Release on session or monitor loss, touch picture and detach. Restore saved brightness. |
| bazzite-repeated-attach · 79fb229 · LAB-011 | Review the egpu-generic automatic attach decision independently from panel state. Check missing markers, stale sessions and actual output ownership. | Skip only a redundant automatic move on the verified Legion route. Preserve forced, manual and real reconnects. A surviving PID alone cannot prove the guard ran. |
| bazzite-legion-profiles · ff239b1 · LAB-014/015 | Keep experimental. Compare egpu-kernel-cmdline with the independent DMA fix and egpu-generic with panel and attach changes. Review [profile semantics](docs/LEGION-PROFILES.md). | Missing or malformed options preserve defaults. No implicit migration. Account for interactions in integration and exclude profile code and documentation from the eight candidates. |

**Dependency check** — The panel branch already contains the Gamescope commit. Compare `git diff 2eed183...f94ff1a` for the panel review. Wait for the prerequisite or prepare a clean dependent candidate on the accepted base. Do not submit the same installer changes twice. Compare modetest and Gamescope together in install.sh. Review all three egpu-generic topics together after the isolated reviews. Keep profile effects out of the reference build.

## 3. Correct and verify locally

Local checks are part of the author's pre-commit requirements. Physical testing stays paused.

1. For each confirmed gap, make the smallest scoped correction in its own worktree. Preserve the upstream fallback verbatim. Where possible reproduce the defect against the original using the same fixture before checking the candidate. Record the observed failure, expected change and controls.
2. Inspect fixtures for real host access. Use temporary files, fake sysfs, procfs, commands and services. Disable shell startup files. Never execute real installer, power or PCI operations as part of the suite.
3. Run the matching tests from the topic root. Use the complete list again for the combined branch, including profiles separately. Record commands, revision, exit status, counts and skipped coverage.

```sh
bash tests/test_modetest_hint.sh
python3 -B tests/test_bazzite_recorder.py
python3 -B tests/test_bazzite_iommu.py
python3 -B tests/test_bazzite_shutdown.py
python3 -B tests/test_bazzite_kwin.py
python3 -B tests/test_bazzite_gamescope.py
python3 -B tests/test_legion_panel.py
python3 -B tests/test_bazzite_attach.py
```

4. Before each commit inspect git diff, run git diff --check and bash -n on every changed shell script including extensionless helpers. Parse changed Python files with ast.parse. If the Decky plugin changes, run npm run build in decky-plugin/egpu-buddy. Verify non-target output against the baseline. Stage explicit owned paths only and inspect the staged patch. Name the affected scenario and unchanged platforms in commit messages and release-note drafts.
5. Integrate reviewed topics in dependency order. Compare a clean combination of the eight candidates with integration, documenting every intentional profile-only difference. Re-run affected tests after conflict resolution. Review generated files and rollback behavior for mixed installs. Keep local commit, push, install, hardware validation and release as separate evidence fields.
6. Refresh the English PR drafts against the final diffs. Keep each short with symptom, scope, change, test evidence, limitations and release note. Remove LAB IDs, private data, fork URLs, coordination files and local attachment placeholders from submission text. The captured Zenity image demonstrates a dialog only. Do not imply a full installer run.

**Stop before hardware** — Produce a per-topic decision and list of remaining uncertainties. Require a reviewed candidate SHA, clean scope checks, passing applicable simulations and a rollback plan. Hold any failing topic and its dependents. Do not let an unrelated experiment block an independent fix.

## 4. Resume device tests in a separate session

Obtain specific approval for each disruptive batch. Record what will close and how to recover. Verify the current OS, kernel, deployment, arguments, profile, installed vendor and track, dock and monitor, service state and actual GPU mapping. Compare installed scripts and Selfheal templates against the expected installer transformations. Back up originals and record hashes. Keep the old panel service disabled and avoid stacking other eGPU solutions. Freeze one candidate and configuration per run.

| Order | Procedure | Pass evidence and limits |
|---|---|---|
| 1. Recorder | With consent, install only the scoped recorder and Selfheal copy if needed. Observe a real Steam game on RX, exit and return to KDE with the same recorder process. Include a live KDE game if possible. | Time-correlate service PID, game exit, samples and journal. Require continued GPU samples, no stale game CPU data and no /proc//environ errors. An idle test after a restart is inconclusive. |
| 2. Desktop | Verify KWin renderer, outputs and monitor audio. Close GPU clients. Use Safe Detach, wait for **Safe to unplug**, disconnect, then reconnect once. | Confirm RX → APU → RX by PCI identity and active output. Check responsiveness, pins and audio. Never assume card or render node numbers. |
| 3. Game Mode | Reuse the initial session check for Gamescope and panel. Perform one approved Safe Detach cycle as above. | Confirm RX and DP active, eDP disabled and Off, visual darkness, internal display and brightness restored on detach, RX and DP restored on reconnect. Timestamp any distortion for LAB-018 without assuming HDR caused it. |
| 4. Sleep | Start with one docked short sleep and record the wake method. If stable, repeat with Horizon paused. Keep long sleep and touch as separate pending checks. | Correlate wake source, Gamescope and game PIDs, attach decision, eDP state and playability. Distinguish a manual wake from LAB-017. Require an explicit skip trace to credit the attach guard. |
| 5. Boot | Inspect live and staged DMA settings before changes. If approved, combine one normal shutdown and prompt docked cold start with the guard check when the deployment is unchanged. | No repeat poweroff. Verify selected deployment, actual DMA policy, display, audio and Selfheal. Test a changed deployment separately. Never induce a panic. |
| 6. Profiles | Reconcile existing C evidence first. Repeat load only for a defined gap. Decide on C before D. Keep EAC settings, cable and workload fixed. | C retains upstream AMD tuning. D changes only tuning relative to C. Use B only to investigate an interaction. Do not count the earlier 76-minute observation as uninterrupted beyond its verified window. |

Stop on lost output, failed detach, unexpected power action, GPU reset or an unexplained configuration change. Keep the cable connected if safe removal was not confirmed. Preserve timestamps and logs privately. Restore the matching backup and Selfheal copy under the agreed recovery plan before another attempt. Report hardware paths that remain untested, including physical NVIDIA and Intel systems.

## 5. Submission decision

Start with the independent modetest candidate if its review passes. Recheck the upstream base, current contribution guidance, open work and exact topic diff. Present the smallest reviewable change and its evidence to Labaman. Publish only under explicit instructions. If the maintainer requests a combined series, preserve scenario boundaries and dependencies. Keep profiles and fork coordination out of upstream. Never start a workflow or release as part of PR preparation.

## LAB-028 local review completed

The baseline is 4ae6d0d. Use review/eight at b95ad30 for the eight fixes and integration at ed39429 for the full runtime. The historical table above records original tips. Four local updates supersede them.

| Topic | Local tip | Regression reproduced with AMD metadata on the NV GPU Buddy track |
|---|---|---|
| KWin | ad84b77 | Lost inherited render pin |
| Gamescope | f029d01 | Unexpected adapter and connector selection |
| Repeated attach | b977a73 | Skipped the normal session switch |
| Panel | 2f9a100 | Entered the Legion wake path |

Each new case failed before the correction and passed afterwards. The installation choice and Bazzite conditions now work together with an explicit track exclusion at these entry points. Keep the initialized recorder, panel and DMA flags to override inherited environment values. The panel includes the Gamescope prerequisite. Review it against f029d01.

All nine topic archives passed their applicable suites. The eight-fix build passed 54 Python checks and the modetest shell suite. Full integration passed 59 Python checks and the same shell suite. Bash syntax, Python parsing and whitespace checks passed. The profile delta outside coordination consists of docs/LEGION-PROFILES.md, tests/test_legion_profiles.py, tuning in egpu-generic and boot policy in egpu-kernel-cmdline. The installer combines the Bazzite package hint and AMD session hook. The eight-fix build combines the attach and panel decisions and retains the independent IOMMU policy.

An isolated temporary home exercised real installer fragments for AMD, NVIDIA and AMD again, then the managed removal fragment. The personal client file survived. Selfheal delegates session installation to install.sh and selects the dedicated NV installer on its own track. This evidence covers extracted fragments and source inspection. Full system installation, physical vendor switching and hardware validation remain pending.

Next resume section 4 with the recorder after confirming the candidate and session permissions. Keep profiles experimental. Review current upstream and PR metadata before submission.

## LAB-029 local verification

The current candidates supersede the LAB-028 snapshots. The five updated topic tips are in the PR drafts. Use 6170121 for eight fixes and 51c711b for integration. Respectively 55 and 60 Python tests passed, plus 42 installer cases each. Bash syntax, AST parsing and whitespace checks passed. The profile delta still covers four files outside coordination.

Both recorded and requested NV modes skip the dialog. The Gamescope fixture runs the AMD, NVIDIA and AMD hook writers followed by removal in a temporary home. It also checks a personal helper, a symlink and a dangling link. The Bazzite AMD/Intel path refuses those entries. Move a conflicting helper outside the Buddy directory before retrying. Source checks replace inherited flags in the recorder, panel and DMA paths. These are isolated tests. Full installation, live Selfheal and physical hardware checks remain pending.
