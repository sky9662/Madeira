# Persistent Madeira CI lessons

## Run #19 installed and bounded policy checks — 2027-01-02

After the owner's separate authorization, iLoader completed the same-account
USB in-place upgrade on the iPhone 13 Pro Max. InstallationProxy independently
reported e7a281a/0.3.30. Before first launch, all 1,190 current-data backup records
(115,751,620 bytes) matched exactly; no older fixture or save was restored.

The game page and session Automatic selections removed the saved override.
In a visible Notepad white area, Automatic/Absolute with the existing touch
overlay visible left the cursor fixed; switching to On without relaunch made
the same drag move it. Off/Touch left it fixed; restoring On/Touch immediately
made that same drag move it. Settings were read from current data after each
confirmed selection. Earlier black-window probes and unconfirmed taps are
excluded: a disabled-input observation needs a working On positive control.
Screenshot capture can omit native overlay layers; use a fresh capture/alternate
capture route and verify actual saved values instead of guessing from a blank.

After testing, On/Touch and all global input values were restored; a controlled
restart of only the empty fixture's App confirmed persistence. Its expected
stopped-session notice was dismissed. Five other library entries, the named
layout store, and every backed-up Wine/save record match the fresh baseline.
1,188/1,190 files remain byte-identical: input JSON has equal decoded values;
library differences are the test game's lastPlayed and control UUIDs only.
All 20 actions/geometry/remaining control fields match. Source confirms that
loading a named layout intentionally creates fresh IDs. Do not roll back data
to erase these normal run records. The phone is at Library; no other game was
launched and no Cloud-conflict action occurred.

These were USB-HID generated touches on real hardware, not human finger checks.
Environment precedence on device, full-restart Automatic persistence, Relative,
held/queued cancellation, external hardware and raw-camera games remain untested
on this source. See [delivery](RUN19-DELIVERY.md); do not rebuild for these notes.

## Run #19 — Automatic-default App-only IPA independently verified

[Run #19](https://github.com/sky9662/Madeira/actions/runs/53090497869) succeeded
on attempt 5 at 2027-01-01 06:47:23 UTC, actual source
`e7a281a73edfe1cca2140611d7552cc83eb65212`. The first four attempts were the
reviewed zero-step hosted-runner admission failure. Actual Mac job 164426587529
passed full preflight, current SDK/native-input/historical-attempt provenance,
digest/CRC native restoration, current App compilation and all IPA checks.
Native jobs were skipped; no unchanged component was rescheduled. The App job
ran 06:11:30–06:47:23 UTC; current App build/package took 06:17:28–06:46:17 UTC.
Keep runner waiting distinct from actual compilation and earlier duration estimates.

Artifact 18386781948 expires 2027-01-31 06:46:21 UTC. Its outer archive has
291395438 bytes and SHA256
`6a492a440710bd3dd9df7b0e4be7cfd1b512e2016762a214aa06ada1bf59b2ee`.
One download process retained the original artifact and completed independent
verification at 07:19:22 UTC. Actual IPA: 291395302 bytes, SHA256
`b74427646578aadad1b76ea708f43d5b4afdd8ede33b92f6e11906fd4b4dea8f`.
Artifact/run/repository/source/digest/expiry, ZIP CRC, exact original bundle and
0.3.30 version/source stamp, ARM64 directly loaded Madeira.debug.dylib editor and
touch-mouse code, all native runtime manifests/SDK and licences passed.
Read [the delivery record](RUN19-DELIVERY.md) for retained files and separate gates.

This is an IPA-only artifact, not a fresh native donor. No phone installation,
App restart, game input, save change or Cloud-conflict action occurred during
download/verification. Automatic UI/behavior requires its own new-source device
test. Run #18 remains the phone checkpoint. Stop the completion heartbeat after
delivery; do not rebuild solely to record success or alter #763/#764 scopes.

## Castle Crashers startup and controller preparation — 2027-01-01

The owner wanted a real game for controller input testing after Notepad editor
tests. The installed iPhone 13 Pro Max remains exact Run #18 `24a03c3`, 0.3.30;
the pending Automatic-policy Run #19 was not installed. Game entry Steam 204360
pointed at its normal install directory with bits=0, which is not a broken exe
path for a Dock launch. castle.exe exists; appmanifest StateFlags=4 and zero
remaining download/staging bytes reported installation complete. Before setup,
the UI's actual blocker was missing Valve client components, not a game crash.
No Castle game-start had reached Wine in those captured logs.

A fresh read-only backup completed with 1155 records. The existing Settings >
Steam and Dock > Madeira Dock downloader installed its default January 2026
client components from Valve, completing its existing pinned verification. The
game then reached Press START without a new IPA, source change, reinstall,
direct-exe/DRM workaround or Cloud-conflict choice. A live log open returned AFC
UNKNOWN_ERROR; that failed read is not game-crash or successful-log evidence.
Use the observed screen and subsequent current-data reads for bounded claims.

Global touch controls had visible=true but zero controls. In the running game's
Session menu, select the existing built-in Xbox controller layout for this game.
All 18 virtual controller inputs appeared; one injected touch on virtual START
advanced the game to its Classic/Fresh art choice. Leave that preference to the
owner. This proves launch and bounded Start input, not movement/combat,
simultaneous controls or post-editor gameplay. No such broader pass is claimed.

The six-entry library comparison changed only Castle's last-played and normal
session profile fields (layout/controls/size/opacity/overlay/display/mouse/zones).
The five other entries are semantically identical. The named preset bank is
byte-identical, preserving the owner's Xbox controller copy. Existing Run #18
still persists its historical default-On mouse choice during profile saves;
the new Automatic correction is separate. Do not restore old backups over the
owner's next manual tests. Private backup, account, game and raw log data stay local.

Separately, the owner manually reproduced continued resizing after lifting one
finger during pinch, and reports accepting that behavior in practice. Describe
the behavior plainly and owner acceptance accurately. Do not imply it was fixed,
only an injection artifact, or that other controller/gameplay tests passed.

## PR #784 review — Automatic preserves existing behavior

On 2027-01-01 the owner requested the correction in the maintainer's
[review](https://github.com/willfaust/Madeira/pull/784#issuecomment-8267913637).
The previous missing-key default forced library games On before consulting
TouchMouseGate.mode, changing overlay suppression and ignoring configured policy.
Missing/nil now means Automatic; game and both session UIs expose Automatic/On/Off.
Explicit choices remain live and independent per game. Resetting Automatic stores
no override. Mode resolves current game, global and process configuration in order,
rather than retaining the first game's static value. No native input changed.

Seven focused production-backed host suites and Swift parsing pass on the clean
feature checkout. The updated suite exercises Automatic in all pointer/overlay
combinations, config precedence and switching, explicit overrides and old-file
round trips. Compiled negative controls reject forced-On defaults and ignored
game/global settings. The first broad invocation found tests that call swiftc
directly despite SWIFTC; adding the actual compiler directory to PATH reran the
skipped/failed checks successfully. This was a local invocation issue, not an App
compiler error. Keep the actual Mac preflight and UIKit/device gates separate.

Use completed Run #17 attempt 50 for a new App-only build only after fresh
provenance/full-set/input/SDK/digest/expiry validation. Never retry the exhausted
Run #17 or rebuild unchanged native components. Current owner preference is a
1200-second (twenty-minute) background runner check/retry interval with one watcher.
Existing Run #18 remains the installed integration for the owner's #763 manual
tests; do not replace it while those tests are in progress. No new-source IPA or
device pass is claimed by the source repair or local tests.

The canonical notes now include RUN18 delivery/device files outside the unchanged
reuse allowlist. Do not widen the guard to build those documentation commits.
The isolated `feature/touch-mouse-default-app-build` starts at actual successful
Run #18 source `24a03c3` and applies only the same four-file feature correction.
App and focused test bytes equal the canonical integrated repair. Keep this
build source separate from both clean PR source and later operational-note SHAs.

The clean #784 repair is `d4bc67e`; canonical integration is `ed99b1a`.
The actual isolated App build source is `e7a281a73edfe1cca2140611d7552cc83eb65212`.
Its actual-branch editor/preset/input/IPA/donor/archive preflight passed, App/test
bytes match canonical integration, and the unchanged guard accepted fresh Run #17
attempt-50 evidence and all ten nonexpired matching artifacts. Mac SDK recomputation,
payload restoration, current App compilation and final IPA checks are still required.
[Run #19](https://github.com/sky9662/Madeira/actions/runs/53090497869) is the one
accepted App-only dispatch. Its watcher checks every 1200 seconds, caps forty
admission-only retries and stops for other errors or the service rerun limit.
The documented Run #11 request `52145794901` remains queued with no jobs; preserve
it as an explicitly identified ghost request, not an active compiler/runner.
Do not dispatch a duplicate. New-source build/IPA/device results remain pending.

## Run #18 — successful App-only handoff and independently verified IPA

Run `52650175275` attempt 7, source `24a03c3818210fe5812484f92a73b142cb1a1c4b`,
succeeded at 2026-12-30 03:00:22 UTC. All ten completed Run #17 attempt-50 native
outputs were restored with the original SDK, input, provenance, digest and CRC
guards. Real macOS preflight, current App compilation and complete IPA gates
passed; native jobs were skipped. This validates explicit historical-attempt
reuse after the original run exhausted its rerun cap without rebuilding natives.

Independent local payload verification passed at 07:11 UTC. Its exact download,
outer/inner hashes, size, source, bundle/version, linked-code markers, complete
runtime/licence checks and expiry are in [Run #18 delivery](RUN18-DELIVERY.md).
After owner resolution of the detections below, the same-account USB iLoader
upgrade succeeded. InstallationProxy confirms source `24a03c3`/0.3.30, and the
App launches. Fresh pre/post backups have 1,143 records: 1,142 match exactly,
while the library JSON has one existing launcher-argument difference. Owner
confirmation remains pending for that historical argument change. The owner
later released the phone; bounded live-switch, virtual mouse-left and relaunch
observations are now recorded in [device results](RUN18-DEVICE-RESULTS.md). Preserve
their explicit raw-camera/held-contact/hardware limits. Fresh current-data backup
comparison supersedes the old snapshot for cleanup; never restore over another
task. The failure sequence below is historical; no new CI build was needed.

The fresh-backup iLoader attempt then failed locally while extracting
`i386-windows/clock.exe`, Windows antivirus/PUA error 225, confirmed by read-only
Defender detections at 07:17 UTC. The installed App remains Run #15/0.3.13.
This is a new file/detection, not the old resolved `dxdiag.exe` incident. Stop
retries pending owner protection-history review; do not disable protection,
restore quarantine, add exclusions, rename/repackage around detection or remove
required runtime files. Rebuilding a good IPA does not resolve a local security
block. At 17:17 UTC, after the owner reported the clock detection handled, one
fresh-backup retry (1,143 records, 107,764,046 bytes) passed that point and then
failed on a new `arm64ec-windows/cryptsp.dll` detection, also error 225. The
installed source still equals `e5a9e05`/0.3.13. Do not interpret prior manual
resolution as clearance for subsequent detections; each new event needs review.
After the owner reported cryptsp handled, a fresh-backup retry on the explicitly
selected USB iPhone failed reading `arm64ec-windows/d3d11.dll` during signing.
The owner's log and read-only Defender event at 17:36 UTC both show Windows
error 225. The outer "Failed to sign app" label alone must not trigger certificate,
provisioning or compiler changes: inspect the nested I/O error. Do not repeat
unchanged builds or attempt another blocked file until the owner reviews it.
Installation and device behavior remain separate gates; no new-source device
pass is claimed. Do not rebuild only to update notes.

Hosted-runner allocation caused most elapsed time; repeated zero-step failures
must not be mistaken for App compiler failures. Respect the per-run rerun cap
and stop on a different failure. User-requested passive monitoring is now every
ten minutes: one process, no short model wait loops, and no routine notifications.

## Run #17 — all native outputs complete; exhausted rerun startup

At 2026-12-30 00:48 UTC, fresh API and authenticated in-app browser checks found
Run #17 at source `65e0aabdfa9af52faabfd8684f47748e9501b115` completed with
startup_failure, run_attempt 50 and an empty latest jobs list. The run page's
actual error is "You've exceeded the maximum number of rerun attempts (50) for this workflow run."
GitHub documents this [per-run limit](https://docs.github.com/en/actions/how-tos/manage-workflow-runs/re-run-workflows-and-jobs).
Do not treat empty jobs as another admission failure or issue another rerun.

The completed attempt-50 job inventory proves plan, LLVM, FEX, i386 and all
seven runtime components succeeded. All ten matching-source native artifacts
remain available. Only App failed to acquire a hosted runner, executing zero
steps. There is no App compiler error, new IPA or new-source phone pass here.
The old capacity watcher stopped correctly for this different startup result.

Continue with the existing independent App-only build stage and the completed
native artifact handoff, preserving all native outputs. Historical evidence is
an explicit donor-attempt option, not a silent fallback from an empty job list:
require a completed attempt, matching run ID/source/branch/repository IDs and
every job's run/attempt/source, then enforce all existing native job success,
artifact provenance/digest/expiry, SDK and changed-input checks. Test invalid,
unfinished, wrong-source/repository/run/attempt and empty evidence as rejections.
Verifier-only's App-source restrictions remain unchanged. This CI work stays
fork-only; it does not alter either editor PR or the independent toggle branch.

The new App-only workflow will recheck the SDK, source/input eligibility and all
normal preflights before digest/CRC-verified restore and current App compilation.
The exhausted original run is retained as native evidence, never retried again.
Documentation edits alone do not require rebuilding any native component.

## Run #17 — native progress and reviewed runner retry budget

Run [#17](https://github.com/sky9662/Madeira/actions/runs/52457077030) continues at
immutable build source `65e0aabdfa9af52faabfd8684f47748e9501b115` (0.3.30).
At the 2026-12-29 19:43 UTC review, attempt 41 had successful plan, LLVM, FEX,
i386, MoltenVK, Zink, Mesa D3D12, KosmicKrisp and Vulkan PE results. Eight native
artifacts remain present, with matching source/digests and January 28 expiry.
Only Dock and Windows runtime jobs remain unsuccessful; App compilation and a
new IPA/device result have not happened. Preserve these completed jobs/artifacts.

The watcher stopped at its initial cumulative 40-retry review boundary, rather
than issuing unlimited requests. A fresh check of both remaining job annotations
confirmed the exact hosted-runner admission message, no runner and zero steps.
There is no compiler log to fix for these two failures. After this evidence-based
review, a bounded additional ten failed-job retries is appropriate at the same
source/run. Continue to stop for any different failure, conflicting active run
or exhausted review boundary. Do not rerun the whole workflow or change inputs,
runner labels, SDK, permissions or billing to address allocation failures.

The earlier tool-owned watcher disappeared during a session interruption. After
verifying that no watcher process remained, it was restored once as a hidden
detached process. A Windows Python venv launcher and its child are one process
pair, not duplicate polling. Count all successful retry-request events across
process restarts; do not take max(retry), since each process starts its counter
at zero. Preserve the cumulative reviewed limit and 300-second polling interval.
Subsequent documentation commits do not change the actual build source above.

## 0.3.30 touchscreen-mouse integration preflight

The independent feature branch `feature/per-game-touch-mouse-toggle` (`42d06af`)
adds a default-On, per-game, immediate touchscreen-mouse preference. The fork CI
branch merges official 0.3.30 and both reviewed editor features for combined tests.
The official editor PR heads remain unchanged; no new toggle PR/device pass yet.

Preserve both upstream VPN extension signing and source stamping when resolving
package-ipa.sh's merge. Update the strict IPA version and its tied regression
fixtures together to 0.3.30. Read actual new native pins: FEX `2c82c74`, Wine
`eac9934`, DXMT `759cc8d`. Old Run #12/15 artifacts cannot prove or supply this
new native build. Normal matching component caches remain valid when inputs match.
The canonical CI branch is now an explicitly trusted donor branch for future
complete runs, retaining all repository/SDK/job/digest/expiry/input guards.
The single existing UI string catalog is explicitly eligible for App-only reuse;
arbitrary App resources remain rejected. Verifier-only mode still rejects catalog
edits, and native-contract paths take precedence over every App allowlist entry.

The new regression and six existing focused suites pass locally. Broader tests
were compared with a fresh archive of untouched official `10e871f`: long-press
extraction fails identically on missing static extraAction, and catalog validation
fails identically on existing stale keys/interpolation. These are baseline test
issues, not passes or grounds to modify unrelated input behavior. Wine-specific
mouse-pointer-own is unavailable locally without the submodule. Keep full real
Mac preflight and device checks; host stubs and parser success do not replace them.
New test geometry imports CoreGraphics conditionally, applying Run #1's lesson.

The first combined local preflight passed 15 suites but failed the strict IPA
fixture's global MARKETING_VERSION assertion: the main App is 0.3.30, while the
new MadeiraTunnel target legitimately remains 0.3.12 upstream. Check the main
App's Debug/Release configurations selected by its exact Info.plist, rather than
forcing unrelated target versions to match. Wrong/missing main App configuration
negative controls must still fail. Do not change upstream extension versions to
satisfy an overbroad test, or remove the real IPA's strict version check.

Read [the runbook](IPA-BUILD-RUNBOOK.md) before changes/builds. Keep this file in
every future development branch and update it with evidence after new failures.

## BCD history and applicability to Madeira

Source: full BCD runbook/lessons/handoff on
`feature/bcd-0712-upstream-cloud-ipa`; successful reference
`2fa14a0b1fcdd983f51897ff425e5f2c2ecdf917`,
[Run #66](https://github.com/sky9662/bcd-games/actions/runs/45652561853).
Preserve independent lessons; do not merge unrelated BCD features into Madeira.

| BCD run(s) | Proven failure / permanent prevention | Current adaptation |
| --- | --- | --- |
| 47 | Visible branding and one-shot profile migration before fresh-prefix seed | Preserve Madeira identity; no Cloud/profile migration port in this task. |
| 48 | Raw workflow-command assertions misread identical-script fallbacks; floating LLVM 23 broke pinned translator | Preserve exact legacy commands; add separate steps. Keep component-specific compiler, currently upstream KK llvm@21, not global floating LLVM or blindly copied BCD llvm@22. |
| 49 | Production OTA signing contract applied to unsigned test builds | Retain upstream ad-hoc IPA for sideloading, no publication/signing secrets. Fatal missing artifact and payload verification. |
| 50 | Shared-runner wall clock oversleep failed Vulkan timing tests | Keep production unchanged. Controlled game clock, real worker waits and negative controls for timing tests. |
| 51 | Public export omitted pinned vendored licence/readme inputs | Verify exact source manifests; do not fabricate files or weaken hash checks. |
| 52 | Missing proprietary iOS Metal Shader Converter | Check exact tracked dylib/hash and header manifest early. It is present and correct in this newer tree; old recovery is unnecessary. |
| 53–54 | VideoToolbox simulated frames depended on wall sleeps; model ready too early | Deterministic event/clock boundaries, genuine worker queues, bounded lifecycle waits. No interpolation changes in this feature. |
| 55 | SDK ARM accessor macros collided with test stand-ins | Undefine before synthetic context macros; preserve native harnesses/sanitizers if this recurs. |
| 56 | Untracked Vulkan README absent, functional checks good | Only exact documented public-source documentation skips may be explicit; DLL/resources remain mandatory. |
| 57–58, 61 | Backpressure was sampled before the proposed copy/model gate; repeated busy=0 | Gate the actual serial queue before decision, assert genuine outstanding work, positive/negative controls. Never retry by only increasing sleeps. |
| 59 | Squashed FEX/DXMT mirrors lacked historical test SHAs | Restore exact canonical history without changing build HEADs when required. Current pins differ; do not copy old trees or modify FEX code. |
| 60 | DXC generated headers differed under ambient formatter; OpenGL guard rejected its own known overlay | For source DXC, pin upstream-required clang-format 17.0.1 with hash and keep exact-byte checks. Accept only exact known overlays. This current workflow has different graphics recipes; no obsolete DXC step added. |
| 62 | Early DXC made a partial DLL set look complete | Separate source-stage and final built-payload verification. Current runtime component manifests validate complete sets. |
| 63 | Multiline YAML rewrite violated exact single-line verifier contract | Add new verifier step instead of rewriting legacy command shape; run existing workflow assertions before build. |
| 64 | Read-only Turing guard was replayed as unknown FEX overlay | Classify exact guard separately; preserve real overlay ordering and unknown-command failures. No Turing overlay in this port. |
| 65 | Missing untracked STEAM_DESKTOP.md stopped otherwise passing functionality | Narrow documented fixture classification; missing fixture is not a passing regression. |
| 66 | Both actual 0.1.712 IPAs verified and uploaded | Reference only; artifact expired. No claim of current build/device validation. |

Keep exact cache keys/source pins, native Xcode/SDK identity checks and early
component artifact handoffs. New branches may miss caches despite another
branch's success. Do not restore mismatched architecture or unverified binaries.

## Turing Complete references and applicable lessons

Read-only references were reviewed from `sky9662/Turing-Complete-on-iOS`, main
`6e0070f65f63b79dd703bf83cb65afd238bbd9c3`: [AGENTS.md](https://github.com/sky9662/Turing-Complete-on-iOS/blob/6e0070f65f63b79dd703bf83cb65afd238bbd9c3/AGENTS.md),
[Build 4 device results](https://github.com/sky9662/Turing-Complete-on-iOS/blob/6e0070f65f63b79dd703bf83cb65afd238bbd9c3/docs/BUILD4-DEVICE-RESULTS.md),
[interpreter runtime status](https://github.com/sky9662/Turing-Complete-on-iOS/blob/6e0070f65f63b79dd703bf83cb65afd238bbd9c3/docs/INTERPRETER-RUNTIME.md),
and [linear texture status](https://github.com/sky9662/Turing-Complete-on-iOS/blob/6e0070f65f63b79dd703bf83cb65afd238bbd9c3/docs/LINEAR-TEXTURE.md).
Local read-only handoff/diagnostic records dated 2026-11-03/04 and the 2026-11-13
title-profile follow-up were also reviewed. Private records remain outside Git;
do not copy device identifiers, game files, saves or private paths into this repo.

| Observed lesson | Madeira application |
| --- | --- |
| The source-only framework/fixture pipeline passed native compilation, platform/import/export checks and synthetic oracles; this did not establish commercial game integration. | Keep build, archive verification, installation, editor/device behavior and gameplay/JIT as separate evidence. Check actual Mach-O linkage and platform, not marker strings or filenames alone. |
| Build 4 validated a fixed synthetic workload on a device; its notes avoid repeating unchanged passed stages or extrapolating that kernel's timings to a game. | Reuse matching native outputs and unaffected regression evidence. Retest changed slider/UIKit behavior and integration boundaries; old-source results cannot prove a new fix. |
| A November startup failed at graphics-context creation before secondary exceptions. Later owner-confirmed title-profile settings were a scoped workaround, not complete renderer support. | Diagnose the first actual failure and preserve chronology. Do not change memory, JIT, SDK or renderer settings for an unrelated controller/build symptom or port the title workaround into this task. |
| The texture path had portable and exported-symbol checks while physical GPU validation remained pending. | Host/CI passes cannot fill an untested device requirement. Preserve state-restoration and cancellation boundaries in production tests. |
| Public CI/releases contain source and synthetic fixtures with notices, not commercial assets or private signing/device material. | Keep phone backups and private records local; preserve licences/pins, official Madeira identity and the existing signing account during upgrade. |

These are applicability notes, not a claim that every historical private Turing
build log was recovered or its runtime/JIT work should be imported. BCD's Run #64
Turing-guard classification remains independently recorded above.

## Madeira controller editor evidence

2026-12-26, before initial CI: WSL Swift 6.4.2 compiled and executed the production
editor state, selection, common movement/clamp, BCD snap threshold/proximity,
locks, proportional size clamps, repeated/cancelled pinch and drag, and layout
encode/decode checks. Removing snapping is a compiled negative control that must
fail. Existing preset and game-finger cancellation regressions passed in WSL.
SwiftUI-only canvas hit tests are excluded by `canImport(SwiftUI)` on Linux and
must execute on macOS; WSL success is not UIKit or iPhone validation.

Local tool discovery: `/usr/local/bin/swift` exists in PlayportBuild WSL but
`swiftc` is not on PATH. Set `SWIFTC=/usr/lib/swift/usr/bin/swiftc`; do not label a
FileNotFoundError as a code failure or skip the compiled tests.

New CI failures, corrective commits and actual artifact results belong below.

### Local preflight environment fixes (2026-12-26)

Windows Git's CRLF checkout made Bash report `do\r` / unexpected EOF and made
vendored header hashes differ. Restore the Git text bytes as LF for WSL, preserving
the few upstream files intentionally stored with CRLF. Stage only actual changes;
verify the index diff, never commit a tree-wide newline conversion. The tracked
converter dylib matches its pinned SHA and `deps.sh` then passes unchanged.

The bootstrap test mocks Darwin, xcodebuild and build scripts but omitted xcrun;
on Linux this stopped at tool presence before the fixture could exercise pairing.
Add xcrun to that same mock command set. This is a host fixture fix, not a substitute
for real Xcode or a claim that WSL can build an IPA.

### Run #1 — Darwin CoreGraphics imports (2026-12-26)

[Run #1](https://github.com/sky9662/Madeira/actions/runs/51898194845), source
`75ddb8a7f5f204b626358d40452f70d9bd301ad1`, ran on macOS 27.0.1,
`xcode-27-arm64` image `20261216.0451.1`. Existing build/cache/native-link preflights,
all layout/preset checks including SwiftUI canvas hit shapes, and the new compiled
editor behavior plus missing-snap negative control passed. The next command,
`check-hunt-game-fingers.py`, failed compiling its generated Swift harness:
`CGPoint has no member zero`, missing CGRect intersects/standardized and CGPoint
Equatable, and an Int-to-Double coordinate error. Foundation alone exposes different
geometry overlays on Darwin versus Linux. Import CoreGraphics conditionally in the
harness and the production editor file, and explicitly convert the fixture's Int
coordinate to CGFloat. Preserve all assertions. Native components were skipped by
the dependency gate; no IPA. Require a subsequent macOS pass, not just Linux proof.

The same real log showed `GIT_CONFIG_COUNT: 0` although this fork has no Actions
variables (confirmed through the repository variables API). FEX still pins rpmalloc
`f7f3e0bd735c565f3a3e3ad0e47b42ea99c61798`, so losing the global rewrite would expose
the already-known nested checkout failure before build-fex-ios.sh can set it up.
Use the variable's explicit value with a default of string `1`
(`vars.MADEIRA_RPMALLOC_MIRROR || '1'`) instead of the inherited equality ternary.
Keep explicit string `0` as the documented opt-out and preserve both rewrite URLs
and every source pin. Verify the effective value in the next runner's checkout log.

### Run #2 attempt 1 — hosted runner admission failure

[Run #2](https://github.com/sky9662/Madeira/actions/runs/51899649251), source
`839e9fdae2c6ef4f6cf6e0e58551bf9d1e691f47`, ended before executing any step.
The plan check annotation says `The job was not acquired by Runner of type hosted
even after multiple attempts`. The job-log endpoint returns BlobNotFound; all
dependent native jobs were skipped. This is runner admission, not evidence of a
compiler/test regression. After confirming no active run, retry the cancelled plan
job and its dependents at the same SHA; do not change source pins or relax tests.
A documentation-only `[skip ci]` commit may record this while preserving that exact
build source. No IPA or device validation yet.

Attempt 2 ended 2026-12-26 05:27:53 UTC with the identical runner-admission
annotation (plan job 160465463430). Still no executed steps or logs. A further
same-source retry was requested; neither this infrastructure retry nor the earlier
Linux results establish that the Darwin fix or full IPA has passed.

Attempt 3 ended 2026-12-26 05:44:25 UTC with the same exact annotation (plan job
160471007202), again without executing a step. The same source is being retried;
do not infer a source failure from these three runner-admission failures.

Attempt 4 also ended with the identical runner-admission annotation (plan job
160476488033), without executing a step. All four attempts are the same source
SHA, not four code changes. There is no IPA artifact. Current delivery is blocked
by hosted runner allocation; the CoreGraphics repair, effective rpmalloc default,
native builds, actual IPA verifier and physical device behavior remain unverified
on the repaired source. Do not report completion or keep making speculative source
changes for this infrastructure error. Resume by inspecting current runs and retrying
the existing failed plan job after runner availability returns. Later `[skip ci]`
documentation commits do not change the build source `839e9fdae2c6ef4f6cf6e0e58551bf9d1e691f47`.

### Run #3 — repaired macOS preflight confirmed; preserve successful plan

[Run #3](https://github.com/sky9662/Madeira/actions/runs/51909114102), source
`f1b71a47f7c86e505fdb8b053f5fe98b11d6ba27`, obtained a runner on attempt 9.
Plan job 160531009667 passed every step at 2026-12-26 08:31 UTC: build/cache/native
link checks, layout and SwiftUI canvas tests, compiled editor and real drag callbacks,
missing-snap negative control, the repaired game-finger harness, IPA verifier fixtures,
converter hashes, shell ordering and Steam recovery. The real checkout log confirms
`GIT_CONFIG_COUNT: 1`. This confirms the Darwin import and mirror-default fixes.
These are preflight results, not a real IPA build or device test.

LLVM/FEX/i386 then hit the same zero-step runner admission error. Retrying only the
FEX job created synthetic carried-forward i386/LLVM jobs with no annotations and
completed_at earlier than started_at. Inspect their original attempt-9 checks
(160531970820 and 160531970895), which contain the exact admission failure; do not
misclassify synthetic copies as new compiler failures or blindly retry real failures.
Use rerun-failed-jobs for the verified failed set, preserving the successful plan,
instead of retrying only one independent prerequisite or restarting the whole run.
Attempt 11 was requested this way. Monitoring continues; native build and actual
IPA packaging remain pending until real logs/artifacts prove them.

### Run #3 attempt 38 — Debug loader is not the app code

All native jobs eventually passed at the unchanged source `f1b71a47f7c86e505fdb8b053f5fe98b11d6ba27`:
LLVM, FEX, i386 and all seven runtime components. App job 160739489215 on attempt 38
reported `BUILD SUCCEEDED`, passed the original runtime/ZIP IPA verifier and TLS
index check, then failed the new verifier at `compiled controller editor is missing
from application` (2026-12-26 18:51:30 UTC). This is a verifier error, not a compile
failure or proof of a missing Xcode source: its own log compiles TouchControlEditing.swift
and links Madeira.debug.dylib with `ENABLE_DEBUG_DYLIB=YES`.

Xcode's Debug executable is a loader; the compiled app code is in its directly loaded
debug dylib. The repaired verifier parses the arm64 Mach-O load commands and accepts
the editor marker only in the actual executable or its directly referenced, valid
MH_DYLIB debug payload. It does not search arbitrary bundled files. Positive Debug
loader and negative missing/unlinked/malformed/wrong-kind/marker-free cases retain
the original identity, source, CRC, resources and attribution gates.

Use the opt-in `native_run_id` workflow input for this verifier-only repair, not
another full native build. The recovery job checks the immutable donor SHA, same
repository/branch, successful component jobs, all ten unexpired artifacts with
the current exact SDK fingerprint, and a narrow allowlist of repair-only changed
files. App/native sources, pins and build recipes must be byte-identical to the
donor. It restores the same app dependency cache keys and uses the original build
and runtime verification scripts. Native artifacts are never accepted solely by
name or from another repository. A failed payload may be retained as explicitly
`diagnostic-unverified-ipa`; only a verified payload is uploaded as `Madeira-ipa`.
Recovery CI and real repaired IPA verification remain pending until recorded below.

### Run #4 — actual 0.3.6 IPA verified and retained

[Run #4](https://github.com/sky9662/Madeira/actions/runs/51997919249), source
`41816c7390c2a2dccca8a04e5004825700f24e99`, attempt 5, app job 160794323219,
completed successfully at 2026-12-26 21:04 UTC after four zero-step hosted-runner
admission failures. The recovery guard confirmed all unchanged app/native inputs,
donor jobs/artifacts and SDK `f4d1acaa8ca6770ebfa7`. Verifier/recovery regressions,
real Xcode build, original runtime-component/ZIP verification, ntdll TLS index sync,
JIT entitlement and repaired editor provenance verification passed. The loaded
editor code was correctly found in `Madeira.debug.dylib`.

[Madeira-ipa artifact 17935181906](https://github.com/sky9662/Madeira/actions/runs/51997919249/artifacts/17935181906)
expires 2027-01-25 21:03:29 UTC. Its ZIP SHA256 is
`1ba199fdb21d18f53d72eefd0e8d8beb8af250de2745461f78047a9719770635`.
The actual IPA is 284390961 bytes, bundle `com.willfaust.madeora`, version 0.3.6,
SHA256 `0604d08a234e031dfeecba7dc0ef6247a894f2adab6cc0453d966e9513c4a79d`.
An independent download checked the outer artifact digest, ZIP CRC and the same
IPA verifier/source/hash locally. This is actual payload evidence, not synthetic
fixtures or iPhone validation.

### Upstream 0.3.13 integration — separate validation required

Final upstream comparison discovered official main had advanced to
`8d10ecd9ecd9d4fcb03d9385f0b26bae61625e2d` (0.3.13). Fork main was fast-forwarded
to that exact upstream commit. Merge the official changes into the feature branch,
preserving the editor and upstream's new touch-cursor cancellation harness changes.
The Layout storage schema remains upstream's. Update the verifier/fixture version
with a regression tying it to Xcode MARKETING_VERSION, so an old hard-coded 0.3.6
cannot reject an otherwise correct new IPA. FEX/Wine/DXMT pins and build inputs
changed; Run #3 donor artifacts are ineligible. Use the normal pipeline, not the
verifier-only recovery mode. The verified 0.3.6 IPA remains available while the
0.3.13 integration is tested and built. Do not conflate their source/hash evidence.

Local 0.3.13 merge preflight passed: compiled editor plus missing-snap negative
control, layout round trips/built-in presets, updated touch-cursor/game-finger
cancellation callbacks, Debug IPA verifier positive/negative controls, native donor
guard, cache/build-input checks and all 4120 component invalidation cases. The
tracked converter hash/header manifest and packaging shell syntax also passed.
The Darwin SwiftUI canvas and real upgraded native/IPA build still require CI.

### Run #6 — actual 0.3.13 integration delivery

[Run #6](https://github.com/sky9662/Madeira/actions/runs/52008818460), source
`7637811d89ace9783070ac263047138d3ed88b91`, completed successfully on attempt 27
at 2026-12-27 05:50 UTC. Plan job 160828880706 on attempt 5 passed all macOS
preflights, including actual SwiftUI canvas hit tests, compiled controller editing,
missing-snap negative control, upgraded touch-cursor cancellation and IPA fixtures.
The checkout log confirms `GIT_CONFIG_COUNT: 1`. LLVM, FEX, i386 and all seven
runtime component jobs passed for this run's own upgraded source. Existing matching
caches were used by the normal build; no 0.3.6 donor override was used.

The remaining failures were hosted-runner admission with zero executed steps,
not compiler errors. A background watcher retried only after checking the exact
admission annotation and no competing feature run. It preserved successful jobs.
App first obtained a runner on attempt 27 (job 160975618068); it reported
`BUILD SUCCEEDED` at 05:47:56 UTC, passed runtime component/ZIP/TLS/JIT checks,
then both actual editor IPA verifications. No upstream source/pins/SDK downgrade
or test relaxation was needed for runner allocation.

[Madeira-ipa artifact 17957763843](https://github.com/sky9662/Madeira/actions/runs/52008818460/artifacts/17957763843)
is retained until 2027-01-26 05:49:17 UTC. Outer artifact ZIP SHA256:
`746a819315756c03b9ada15bd6f7679760cae6ae9865ae45c1a7eff90dd138db`.
Actual IPA: 288352295 bytes, bundle `com.willfaust.madeora`, version 0.3.13,
build source `7637811d89ace9783070ac263047138d3ed88b91`, editor code in the
directly loaded ARM64 `Madeira.debug.dylib`. IPA SHA256:
`37cef02ae966979411f182bd7dcf49bbfb7394821e810d9ae3cf455a71096e49`.
An independent download confirmed the outer ZIP digest and the IPA's exact
bytes/source/identity/version/CRC/loaded editor code/hash locally before delivery.
Later documentation-only commits are not the IPA source and do
not require another build. iPhone validation remains pending; no official PR.

### iPhone gesture follow-up (2026-12-27)

The user authorized iLoader installation and USB device testing. The verified Run #6
IPA was installed on an iPhone 13 Pro Max running iOS 27.2.1. A copied Xbox layout,
not the built-in or an existing user's layout, was used for editor tests. Single
movement, marquee selection, common group movement, group pinch and group slider
changes were observed. Single-selection pinch from empty canvas changed 224% to
300%; two contacts starting on the button instead moved it without scaling.
The zero-distance child drag winning recognition is the working diagnosis. Replace
the overlay's exclusive gesture modifier with simultaneousGesture so its pinch can
coexist with button drags. Existing compiled hand-off/cancellation tests remain;
host structural wiring assertions cannot establish UIKit gesture recognition.
Require a new IPA and direct-on-button single/group pinch tests before calling the
device regression fixed. Small injected taps also need further investigation;
do not report ignored synthetic taps as a passing device test or assume an app bug.

The first panel-placement Run #7 (52070309261, b374f87) was deliberately cancelled
while its plan job was queued, before this gesture fix was integrated. It is an
obsolete source checkpoint, not a compiler/test failure. Do not retry it or reuse
verifier-only recovery for changed app code. Build the combined source normally.

Panel follow-up preflight: the slider placement fixture initially chose the same
corner before and after enlargement, so it did not establish that freezing geometry
was necessary. Before a runner was allocated, Run #8 (52070645600, 9bcc9fa) was
cancelled to correct that fixture. Extract the actual GroupMappingPanel.frame
function outside the SwiftUI-only test section: its Foundation geometry now executes
on Linux as well as macOS, including a fixture that genuinely changes corner without
the resize snapshot. Keep actual SwiftUI canvas hit testing on macOS. Neither
deliberately cancelled queued run is a compiler failure or a passing build.

### Run #9 attempt 2 — stale single-panel placement call

[Run #9](https://github.com/sky9662/Madeira/actions/runs/52071059088), source
`8d5ddb733f6a83ff609a480c73ced35a68942ae6`, first hit zero-step runner admission;
attempt 2 obtained macOS 27.0.1 / xcode-27-arm64 20261216.0451.1. Job 161010730946
passed build/cache/native-link checks and all 4120 component invalidation cases,
then check-control-presets.py failed at 07:06:09 UTC: `extra argument 'radius' in call`.
MappingPanel.frame still called placement with the removed radius parameter.
This was a real production call-site error, not runner capacity. All native jobs
were skipped and there is no IPA from this run. The Node.js action deprecation
annotation is unrelated to this compiler error.

Remove the stale argument from the actual ContentView.swift call. Compile both
production MappingPanel.frame/placement and GroupMappingPanel.frame in the common
host harness; only real SwiftUI Path hit tests belong under canImport(SwiftUI).
The old Linux guard had hidden the single-panel call site. Keep the macOS canvas
tests and all existing assertions. A subsequent full normal build must prove this
repair before device testing the new panel; do not rerun the failed source as-is.

### Run #10 — verified panel/gesture payload; local installation blocked

[Run #10](https://github.com/sky9662/Madeira/actions/runs/52073139550), source
`a0196718de93c73672338dc385526d3394f8db66`, succeeded on attempt 27 on
2026-12-27 at 16:16 UTC. The macOS plan passed the production single/group panel
functions, real SwiftUI canvas, gesture callbacks and missing-snap negative control.
LLVM, FEX, i386 and all seven runtime components passed, followed by app job
161198377438. The intervening retries were zero-step hosted-runner admission;
no SDK/pin changes, donor override or weakened checks were used.

[Artifact 17986905656](https://github.com/sky9662/Madeira/actions/runs/52073139550/artifacts/17986905656)
expires 2027-01-26 16:15:28 UTC. Its outer ZIP SHA256 is
`986dee6b36a88ec2ceb1ff33002c602583505f518518b7b169844f4dadcf9a91`.
Independent local verification passed ZIP CRC, exact source, official identity,
0.3.13 version, runtime payload, licences and actual ARM64 linked editor code in
Madeira.debug.dylib, including ControlEditorPanelLayout. IPA: 288354348 bytes,
SHA256 `119453f53edf6a226c23c4e6730af9282b3edda80917629fbaae490eba81852c`.
Documentation-only follow-ups do not require rebuilding these unchanged inputs.

After a fresh read-only device-data backup, the user-authorized iLoader 2.4.5
import of this exact IPA failed during extraction. The actual UI error was:
`i386-windows/dxdiag.exe: Operation did not complete successfully because the file
contains a virus or potentially unwanted software. (os error 225)`.
This is a local Windows security block, not a GitHub compiler or IPA-verifier
failure. No new-source device pass can be claimed. Do not retry blindly, disable
security, restore quarantined files, remove required Wine executables, change the
App ID or substitute the old IPA. The user must review the detection and resolve
the block before another iLoader attempt; retain the exact error and known-good
artifact. Read-only post-attempt checks should establish the installed source and
preservation of the test layout before resuming.

Read-only follow-up identified Defender ThreatID 2147726362, named
`Trojan:Win32/Cloxer`; its records reported DidThreatExecute=false and IsActive=false.
The detected new-IPA member SHA256 is
`524fa99afc76d561a52beee3935477f4a75fe01184e16cfe53f9738ab1bbe442` (94208 bytes).
An in-memory PE comparison with Run #6 found only four changed bytes, entirely in
the COFF and debug-directory TimeDateStamp fields (offsets 128 and 30556); every
other byte is identical. No executable was extracted, modified or run during the
comparison. This is useful false-positive review evidence, not a malware clearance.
Do not infer that the warning is harmless or bypass it from this result alone.

### Physical follow-up — group slider release left stale placement

The user reported resolving the Windows block. A fresh backup preceded an
iLoader reinstall; at 2026-12-27 17:21 UTC, InstallationProxy confirmed source
a019671 on the USB iPhone 13 Pro Max, iOS 27.2.1. Four root JSON hashes were
unchanged after upgrade. Direct-on-button single pinch changed 149% to 224%;
group pinch changed approximately 225% to 169%. Continuous single dragging across
the midpoint switched panel sides while retaining selection, size and Mouse tab.
Cross-half group dragging placed the panel opposite the active right member in
the clear lower-left corner; release returned to an unoccluded upper corner.

A real device regression appeared during group slider resizing: placement stayed
fixed during 169% to 263% tracking, as intended, but remained at the old upper-right
corner after release and a settled screenshot. Clearing/reselecting the same two
unchanged controls chose the clear lower-right corner. The placement snapshot had
not been released; a missing Slider ending callback is the working diagnosis.
Do not mark the release/reposition requirement passed based on the pure geometry
test or the successful build.

Add a simultaneous zero-distance drag GestureState to the group Slider and invoke
the same tracking callback when that state resets, including cancellation. Retain
the Slider callback for normal tracking. Compile the actual production callback
in the host harness, simulate an absent Slider ending callback, assert snapshot
release without losing selection and exercise repeated release. A negative control
that omits release must fail the actual corner-change fixture. The added recognizer
still requires real-device proof that it preserves Slider input and updates the
corner on release. Keep this repair on the separate panel branch. Native/app
source changed: use the normal workflow and matching caches, not donor recovery.

### Run #11 attempt 24 — repository invocation blocked before app execution

[Run #11](https://github.com/sky9662/Madeira/actions/runs/52145794901), source
`503899890d2f5364af2cfe9d7a2f851654c03683`, passed the actual macOS production
panel callback and SwiftUI canvas preflight, including the missing-slider-release
negative control. LLVM, FEX, i386 and all seven runtime components succeeded.
Earlier failed jobs had the exact zero-step hosted-runner admission annotation;
failed-job retries retained the successful components without changing inputs.

At 2026-12-28 00:15:33 UTC the run was cancelled on attempt 24. App job
[161394133087](https://github.com/sky9662/Madeira/actions/runs/52145794901/job/161394133087)
has no runner name and no steps. Its sole failure annotation is
`repository invocation blocked`, with no raw details, output summary or text.
Read-only API checks show the repository is neither disabled nor archived,
Actions are enabled with all actions allowed, and Build IPA remains active.
Those checks do not establish the provider's underlying reason. Do not infer a
billing limit or classify this as another compiler/capacity failure.

The watcher stopped on this different annotation and the artifact-retention
process stopped with it. No new app or repaired IPA exists; a019671 remains the
installed checkpoint with the known slider-release defect. Preserve its verified
artifact, the successful Run #11 components and the clean repair commit. Inspect
the repository/account Actions notice or obtain provider clarification before
retrying failed jobs. Do not start a duplicate workflow, weaken checks or use
verifier-only recovery for changed SwiftUI source. The repaired IPA still needs
iLoader upgrade, source/data checks and the physical slider release/cancellation
test before this issue can be marked resolved.

### Invocation-block resolution — fork-level Actions gate, then normal Run #12

On 2026-12-28 the user authorized direct GitHub diagnosis and restoration. The
authenticated built-in browser worked after native Firefox automation had been
stopped by the tool's URL-policy support limitation. Settings still allowed all
actions, the workflow API still reported active, and no custom Actions policy or
account restriction notice explained the failure. These checks alone missed the
separate fork-level Actions gate; do not treat them as conclusive enablement.

A single manually reviewed failed-job retry at 04:36:22 UTC showed attempt 25 in
the UI, while the API retained attempt 24, Queued and an empty latest jobs list.
Normal and force cancellation returned HTTP 409: the workflow rerun had not yet
queued. At the user's request, a fresh normal dispatch was attempted; HTTP 422
finally reported that Actions had been disabled for this repository. No new run
was created by either rejected dispatch request.

The repository Actions landing page exposed the actual fork disable notice. Its
explanation concerned avoiding unnecessary inherited fork workflows. Using its
normal re-enable button produced Actions Enabled. No budget, payment method,
workflow permissions, runner label, SDK, source pin or verification check was
changed. No support ticket was submitted. This is a restored GitHub feature,
not evidence of a compiler repair or an exhausted free allowance.

The fresh normal dispatch at 04:58:16 UTC was accepted as
[Run #12](https://github.com/sky9662/Madeira/actions/runs/52227973515), source
`fdb7f358d6c7bbc1c34b2551641166da8ac5d6cf`. Actual plan job 161508951905 was
created. That source differs from the slider repair 5038998 only in documentation.
Keep the actual build SHA independent of later note commits. The original stalled
request and artifacts are preserved; cancel that request if it becomes cancellable
to avoid duplicate execution. Run #12 compilation, IPA verification and repaired
slider physical validation are still pending at this entry.

### Run #13 — runner admission, followed by legacy donor expiry

The single-job App-only [Run #13](https://github.com/sky9662/Madeira/actions/runs/52248858656),
source `f89f7607e1f6509e8465bce1bc2c971918d7d047`, never acquired a Mac.
Job 161575168815 executed no steps and was cancelled with the exact hosted-runner
admission annotation. The App-only path therefore has no real Mac build/IPA proof
from this run; its local guard/archive tests are separate evidence.

By the 2026-12-28 10:18 UTC check, the old Run #10 i386 and LLVM donor artifacts
were absent from the API inventory after their 08:10:46 and 09:42:17 UTC expiry.
Do not rely only on filtering `expired=true`: deleted expired artifacts may no
longer be returned at all. Requiring all ten artifacts correctly makes that donor
ineligible. Never bypass the complete-set/expiry/SDK check to retry App-only mode.

The zero-step runner failure preceded expiry; expiry is the later reason that the
same donor can no longer be retried. The user was notified, and normal Run #12 at
unchanged source `fdb7f358d6c7bbc1c34b2551641166da8ac5d6cf` was resumed as attempt 9.
Only i386, dock, zink and kosmickrisp needed another runner; successful plan, LLVM,
FEX and four runtime jobs were retained. All four failed-job annotations were
individually checked for the exact capacity failure before rerunning the set.

The new CI branch retains future native artifacts for 30 days. This does not
extend old artifacts or alter Run #12's already-selected older workflow. Record
the actual new artifact expiry rather than assuming a retention change applied
retroactively. Continue five-minute background checks without model sleep loops.

### Reuse unchanged outputs instead of repeating native scheduling

The user requested that future App-only edits reuse already verified native
outputs. Run #12 demonstrated the remaining overhead: even a cache hit needs a
separate hosted Mac job to restore, verify and upload each split component. This
can repeat runner admission waits despite unchanged native source and recipes.

Reuse must establish the completed donor's immutable same-repository provenance,
successful components, matching native input set and SDK, and nonexpired intact
artifacts. Build the current App, execute its full macOS preflight and preserve
all original runtime/licence/IPA checks. Keep the verifier-only guard unchanged;
implement a separate tested App-only reuse contract. The CI change belongs on
its own branch, preserving the two controller-feature PR scopes. Implementation
is on the fork-only CI branch with local guard/archive tests. Real single-job
Mac/App build evidence is still pending; normal-build success does not prove that path.

Implementation follow-up on the isolated CI branch adds an explicit `app-only`
contract instead of relaxing the default verifier-only allowlist. The real Run #10
donor (52073139550, a019671) has all ten native artifacts with SDK
`f4d1acaa8ca6770ebfa7`; comparison against the current slider repair changes only
App Swift, listed host tests and CI/notes. Local validation confirms eligibility;
the Mac must independently recompute SDK and repeat the guard before download.

Archive restoration checks the API digest and CRC before extraction. Positive
fixtures cover LLVM/FEX/i386 and runtime folder placement; negative fixtures cover
bad digest/CRC, traversal, Windows separators/drive paths, duplicates and symlinks.
Windows ZipInfo normalizes backslashes on construction, so malformed fixtures must
preserve their raw ZIP member spelling and the restore guard must inspect
orig_filename. CRC rejection can return either BadZipFile or the explicit
ValueError; both mean rejection and must occur before writing payload files.

The existing build-input regression intentionally asserted one-day producer
retention. Update that assertion to require 30 days with overwrite still required,
matching the new reuse lifecycle; do not remove the producer assertion. All 4120
component invalidation cases remain unchanged. The App-only workflow coverage
test requires every normal plan Python preflight plus the real native C cache
test and converter hash check. Actual single-job build/IPA/device proof remains
pending until its real run is recorded.

Local App-only guard, archive, build-input, LLVM-cache and component-key tests
passed; all 4120 component invalidation cases are retained. The Linux App-link
harness could not execute because `plutil` is absent. This is an unavailable
macOS tool, not a passing check; the single-job Mac preflight must run the unchanged
App-link harness with the real tool. Do not replace it with a mock or remove it.
### Run #12 — repaired-source IPA succeeded without rebuilding successful jobs

The normal run completed on attempt 31 on 2026-12-28. The actual App job
161858497927 executed `Build IPA`; all normal plan/native/runtime/App gates passed.
Only jobs with the exact zero-step hosted-runner admission annotation were retried;
completed components were retained. Native completion eventually left only the
App job waiting, so repeated runner waits must not be described as repeated full
native compilation. Do not dispatch another build for subsequent documentation edits.

Build source remains `fdb7f358d6c7bbc1c34b2551641166da8ac5d6cf`, containing the
5038998 slider-release cleanup. Artifact 18066248868 is retained until
2027-01-27 16:23:20 UTC. Its outer ZIP SHA256 is
`e2813a5afd67a1cb756379c96f928870bdde665422d4de0174bba4f6d25ca9cf`.
The independently downloaded IPA is 288356945 bytes, SHA256
`1d01c7716bbd0329682a922f2e1c667c8379954c4e2e8abf89a670a1e4d17b15`.
ZIP integrity, exact source, original `com.willfaust.madeora` bundle ID, version
0.3.13, actual ARM64 editor/panel code in Madeira.debug.dylib, runtime contents and
licence checks passed. This is packaging/build evidence; repaired-source phone
testing was still pending when this entry was recorded.

The older Run #11 i386 artifact 17997129913 also remained available until
2026-12-28 20:02:08 UTC and was locally retained with API SHA256/ZIP CRC verification.
Expiry of Run #10 artifacts did not mean every earlier successful artifact was
gone. Run #11's latest ghost attempt was still queued with no jobs, so retaining
its archive did not satisfy the current completed-donor contract or authorize
silently mixing sources. Run #12 eventually succeeded with its own complete set.

### Device-upgrade backup — Windows extended-length paths

A fresh read-only backup before upgrading the IPA encountered Windows' legacy
path-length limit in nested Wine user documents. Use absolute extended-length
paths for the local backup on Windows; preserve the original names and contents.
Do not change OS policy, omit files, or restore an older test layout over the
user's current settings to work around this error. The corrected backup completed
with 837 files, including six root JSON configuration files. Compare the fresh
pre/post-upgrade data, since the user may have changed it during long CI waits.

### Run #12 physical follow-up — early group-slider placement release

At 2026-12-28 20:31 UTC iLoader completed the same-account upgrade to the exact
Run #12 source `fdb7f358d6c7bbc1c34b2551641166da8ac5d6cf`. InstallationProxy
confirmed the source. All 837 backed-up files and six root configuration files
were byte-identical after upgrade, before opening the App. These checks establish
installation/data preservation, not the slider's behavior.

On the iPhone 13 Pro Max, iOS 27.2.1, the two-member cross-half selection exposed
another failure. During enlargement from about 168% to 268%, the panel switched
from upper-right to lower-right before the contact ended. Shrinking in reverse
also switched corners while the contact was still down. Native HID captures
were taken before releasing the touch, so these are tracking failures rather
than expected release-time repositioning. The earlier GestureState workaround
is not a verified fix. Keep its successful compilation distinct from this failure.

Replace the competing SwiftUI drag with a small native UISlider representable for
the group size row. Freeze before super.beginTracking can emit a value change;
release after super.endTracking, on cancelTracking, on rejected tracking and on
representable teardown. Keep selection, locks, scale limits, panel geometry and
layout persistence unchanged. Do not feed the model's rounded/clamped group
average back into the thumb while UISlider is tracking.

The earlier compiled callback fixture could detect a missing release but could
not exercise the recognizer that released too early. Extend it by compiling the
production native subclass against a lifecycle test double: assert initial-value
ordering, continuous updates, final-value ordering, cancellation, rejection,
teardown and repeated ending. Negative controls must reject missing freeze,
early release, missing end and missing cancel. WSL passed these focused tests,
the existing selection/alignment/pinch suite and IPA-verifier regressions. The
test double is not UIKit evidence: require a real Mac App build and physical
grow/shrink/held-contact/cancellation tests on the new source before delivery.

This repair changes App Swift and its focused host test only. Prefer the explicit
App-only pipeline with completed Run #12 native outputs, after fresh full-set,
source/input, SDK, digest and expiry checks. The old one-day native retention
still applies to that donor; never retry it after a required artifact expires.

### Run #14 attempt 6 — stale global retention assertion in the CI branch

[Run #14](https://github.com/sky9662/Madeira/actions/runs/52384903526), source
`0826c4e0fea7e9e1973be91e54679ac98c14d58d`, acquired a real Mac on attempt 6.
Job 162078021664 passed checkout, actual SDK fingerprinting and App-only donor
validation at 2026-12-28 22:26:34 UTC. Run #12's complete component set, provenance,
unchanged native inputs and SDK `f4d1acaa8ca6770ebfa7` passed on that runner.
This is real Mac guard evidence, not a current App build or restored-payload pass.

The next step failed in `tests/host/check-controller-editor-ipa.py:92`:
`assert workflow.count('retention-days: 30') == 2`. Native producers had correctly
changed from one-day to 30-day retention, increasing the global count from two to
six. The test counted unrelated native settings instead of checking the two IPA
uploads it intended to protect. All synthetic IPA payload rejection cases passed
before this assertion. No archive restoration, App preflight or Xcode build ran;
there is no Run #14 IPA. The Node.js action deprecation annotation was not fatal.

Inspect each of the two actual `Madeira-ipa` upload steps instead: require its
artifact path, 30-day retention, missing-file error and overwrite protection.
Keep the native-producer retention tests separately. Positive coverage adds an
unrelated 30-day native upload; negative cases remove retention or safeguards
from either IPA upload and must be rejected. Do not simply delete the assertion
or revert native retention. Run the verifier/recovery/archive and editor tests
from the actual CI reuse checkout, whose workflow differs from the panel branch;
a passing panel-branch preflight did not cover this integration failure.

Preserve Run #12 as the donor after fresh full-set/SDK/provenance/expiry checks.
This host-test repair does not change native inputs or justify rebuilding native
components. Start one new App-only run at the repaired CI source; do not blindly
retry the failing immutable Run #14 source. Physical slider results remain pending.

Local repair validation passed the actual CI checkout's IPA positive/negative
cases, native donor/archive tests, build/cache/component tests (all 4120 component
invalidation cases), compiled editor/preset/gesture suites, converter manifest,
119 native DXIL cache cases and all 106 tracked shell-order checks. Invoke Git-based
checks from the checkout root; Windows-linked worktree paths are not Linux Git paths.
The unchanged App-link harness still needs macOS plutil. The unchanged Steam CM
harness also has Linux Foundation URLSession/URLError API compilation differences;
that Linux result is not a Darwin failure or a pass. Retain both real Mac preflight
checks without mocks or skips rather than changing unrelated Steam production code.

### Run #15 — first completed App-only Mac build

[Run #15](https://github.com/sky9662/Madeira/actions/runs/52400232373), source
`e5a9e0595adc2c5db1e0fb67406b4fd33d2b56a5`, succeeded on attempt 2. Actual Mac
job 162094702098 passed the corrected verifier/recovery/archive tests, the full
App-only preflight (including the real macOS-only checks), current SDK/donor
validation, digest/CRC-verified native restoration, current App compilation and
the runtime/licence/exact-source IPA gates. The ordinary native jobs were skipped;
their complete Run #12 outputs were reused in the one Mac job. Attempt 1 had
only the already-classified zero-step runner-admission failure.

[Artifact 18096846664](https://github.com/sky9662/Madeira/actions/runs/52400232373/artifacts/18096846664)
is retained until 2027-01-27 23:22:04 UTC. Its API outer ZIP SHA256 is
`7a0d1a2c2350f75d8455e49f0fc95b93f2dd51cdc8e01be6bb40ff8beb795cf5`.
At this entry the independent local download was still in progress; its inner IPA
hash, local verification and new-source iLoader/device result are not yet claimed.
Later documentation commits do not change this actual build source or require a
rebuild. Run #12's old native expiry is unchanged; Run #15 contains only an IPA
artifact and must not be treated as a new complete native-artifact donor.

Independent download completed at 2026-12-28 23:39:59 UTC. The outer ZIP digest
matches the API value and ZIP CRC passed. The actual IPA is 288366323 bytes,
SHA256 `4ac2307a7809c109363e7eb0663058011b2b248ead48edd02ef0da39771646e2`.
Exact build source, original `com.willfaust.madeora` identity, version 0.3.13,
actual ARM64 editor/panel/native TrackingSlider code in Madeira.debug.dylib,
runtime payload and licences passed independent verification. A fresh 837-file
backup preceded iLoader import; new-source installation and physical behavior
are separate pending gates at this entry.

### Run #15 — installation, physical slider proof and unresolved HID handoff

The [installed-source result](RUN15-DEVICE-RESULTS.md) records the exact IPA hash,
837-file unchanged upgrade, new-source held slider grow/shrink/release observations,
Home interruption/resume, saved group geometry and nine real PR evidence frames.
The repair is now physically observed; old Run #12 remains failed. A one-finger
pinch continuation probe changes size under USB HID despite the reported lift.
Its cause is unconfirmed; human-touch confirmation is pending. Host positional
handoff tests and CI success cannot prove that UIKit touch lifecycle passed.
Do not fix a presumed App fault or rebuild solely to hide uncertain test-tool input.

Saved edge-clamp verification must allow BCD's legal inward 7 pt snap, rather than
requiring an exact normalized 0.03. All other member offsets/scale ratios and the
unchanged controls still need assertions. Use explicit UTF-8 when reading backups
on Windows, and exclude upstream's regenerated UUIDs only where appropriate.

Two clean stacked review branches exclude recovery/reuse/packaging and operational
notes; the selection PR retains just its needed test invocation in the existing
preflight. Verify three-dot scope and App/test byte equivalence after cleanup.
Documentation/branch cleanup does not require a new App build.

Official main advanced to 0.3.30 during the task. Fork main was fast-forwarded to
10e871f, and its incidental push-triggered Run #16 was cancelled rather than treated
as a feature build. Keep the tested 0.3.13 cutoff explicit. Revisit upstream/native
input changes before integration; do not claim newer-version compatibility from
an old IPA, and do not relax donor provenance/SDK/digest/expiry guards.

### Owner acceptance and 0.3.30 feature PR preparation

The [PR preparation record](PR-PREPARATION.md) distinguishes the user's accepted
0.3.13 manual recontact behavior from the different, unexplained HID continuation
probe. The clean branches now merge official 0.3.30 while preserving both editor
cleanup and upstream slide cancellation. Compiled actual-lifetime callbacks and
missing-cleanup negative controls, all three feature host suites, official slide
batches and workflow lint pass. A negative fixture must replace removed Swift
statements with a valid no-op, avoiding `; ;` compiler errors masquerading as a
behavioral failure. Current-head macOS App/IPA/device checks remain unperformed.
Update strict IPA versions when adapting the fork-only 0.3.13 tooling; changed
upstream native pins invalidate the old whole-donor path. Do not rebuild notes.

### Upstream PR CI approval is distinct from fork build failures

Authorized editor submissions #763 and dependent draft #764 trigger upstream
Runs 52452583151 and 52452588844, both action_required. The built-in browser
confirmed #763 awaits an upstream maintainer's approval. Do not conflate this
with the old fork-level disable gate, source compilation or hosted runner
admission; no steps have run. Preserve approval requirements and avoid retries.
The GitHub connector's mutation returned integration-specific HTTP 403; the
existing authorized Git identity successfully submitted the PRs. No permission
or security setting was changed. Exact submission/image/scope evidence is in
[PR-PREPARATION.md](PR-PREPARATION.md). Documentation edits require no rebuild.
