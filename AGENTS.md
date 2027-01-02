# Madeira controller editor development

## Latest verified IPA — Run #19

Run #19 (`53090497869`, attempt 5) succeeded at immutable source
`e7a281a73edfe1cca2140611d7552cc83eb65212`, version 0.3.30. It applies the #784
Automatic-default correction to the proven Run #18 integration and reuses the
ten Run #17 attempt-50 native outputs. Real Mac preflight, SDK/input/provenance,
verified restoration, current App compilation and all IPA gates passed.
Independent download/digest/ZIP/source/bundle/ARM64/runtime/licence verification
completed at 2027-01-01 07:19 UTC. See [Run #19 delivery](docs/local-build/RUN19-DELIVERY.md).
This IPA is retained locally and is not a new native donor. The owner subsequently
authorized the same-account USB in-place upgrade. Installed source is independently
verified as e7a281a/0.3.30; all 1,190 pre/post upgrade files matched before launch.
Bounded new-source Automatic/On/Off live comparisons passed using USB HID on the
real iPhone 13 Pro Max. Read the delivery record for evidence and explicit limits.
The test fixture is stopped; On/Touch is restored and the phone is at Library.
Do not reinstall, retry a successful run or rebuild for these notes.

## PR #784 review follow-up — preserve existing defaults

The owner requested the maintainer's compatibility correction: missing
`touchMouse` means Automatic, preserving the old overlay/environment policy.
The game page and both session menus offer Automatic/On/Off; only explicit On/Off
override that policy. Returning to Automatic removes the persisted override.
The current game/global/process configuration is resolved in that order without
caching the first game's policy across sessions. Preserve held/queued cancellation.
Current Mac/IPA and bounded new-source device evidence are recorded above.
The owner's earlier human editor/gameplay report remains separate from these
USB-HID mouse-policy checks. Untested environment, hardware and held-contact
cases must not be reported as device passes. See the current ledger entry.

## Previous installed checkpoint — Run #18

Run #18 (`52650175275`, attempt 7) succeeded at immutable source
`24a03c3818210fe5812484f92a73b142cb1a1c4b`, version 0.3.30. The App-only stage
reused all ten eligible Run #17 attempt-50 native artifacts. Real macOS preflight,
SDK/provenance/restore, App compilation and all IPA gates passed. The retained IPA
also passed independent local digest, ZIP, source, bundle, linked-code, runtime and
licence verification. Do not rerun or rebuild this successful source for notes.
See [Run #18 delivery evidence](docs/local-build/RUN18-DELIVERY.md) for its download,
hash, expiry and separate installation/device status. After the owner handled
the Windows detections, iLoader completed the same-account USB upgrade. The phone
now independently reports source `24a03c3`, version 0.3.30; the App launches.
Of 1,143 pre/post backup records, 1,142 match exactly. The only library semantic
difference is an existing launcher argument becoming empty; owner confirmation
is pending. Do not restore current user data or claim full equality. The owner
later released the phone; live Touch/Absolute behavior, Off probes in all modes,
virtual mouse-left while Off and saved game-state relaunch passed bounded device
observation. Read [the device results](docs/local-build/RUN18-DEVICE-RESULTS.md)
for screenshots, current-data comparison and untested raw-camera/held-contact/
hardware cases. The Run #15 checkpoint below is historical.

When merely waiting, check every twenty minutes, reuse one existing download/watch
process and stay quiet unless an actionable change occurs. Do not consume model
turns on short polling loops or repeat unaffected native work.

## Current App stage after completed Run #17 native outputs

Run #17 at `65e0aab` completed all ten native artifacts. App never obtained a
runner; a further rerun ended startup_failure with no latest jobs. The authenticated
run page explicitly reports the 50-rerun limit. Do not rerun that exhausted run.
Use the existing separate App-only build stage with the complete native handoff;
do not schedule native components again. The explicit `native_run_attempt=50`
option pins completed native job evidence to its run/source/repository/attempt.
No automatic fallback from empty latest jobs is allowed. Full source/input/SDK,
component success, artifact provenance/digest/expiry/CRC and IPA gates remain.
Read the [latest ledger entry](docs/local-build/CI-LESSONS.md). Current-source
App compilation and independent IPA verification are now proven by Run #18;
installation/device behavior remain separate gates in its delivery record.

## Current separate feature — per-game touchscreen mouse

The user requested a live per-game touchscreen-mouse switch after submitting the
two editor PRs. Keep it independent on
[`feature/per-game-touch-mouse-toggle`](https://github.com/sky9662/Madeira/tree/feature/per-game-touch-mouse-toggle),
commit `42d06af`. It defaults On for old/new games, saves each game's choice, and
updates the running game without relaunch. The game page and both session-menu
styles use the same setter. Cancelling screen gestures must discard queued
presses, release only screen-owned holds, and swallow old contacts until lift.
Virtual controls and hardware input keep their existing routes.

This fork-only build branch now integrates official 0.3.30, both editor features
and this new switch. Its IPA verifier/fixtures expect 0.3.30. Preserve the new
upstream VPN extension signing as well as our source stamp. The old 0.3.13 donor
is incompatible with the changed native pins; a normal matching-input build is
required before this branch can supply a new complete donor. App-only reuse
remains strictly guarded, including SDK/provenance/digest/expiry checks.

Seven focused host suites passed. Two broader checks fail identically on untouched
official 10e871f (long-press fixture extraction and existing catalog problems);
Wine-specific checks lack the local submodule. None is a passing device or Mac
build. See [the toggle record](docs/local-build/TOUCH-MOUSE-TOGGLE.md). After the
user authorized submission, the independent [PR #784](https://github.com/willfaust/Madeira/pull/784)
was opened at unchanged source `42d06af`, with two original screenshots under
headings. One commit/five necessary files; no editor, build-tooling or operational
notes mixed in. Latest upstream CI is `action_required`, not a passing build.
Do not create a duplicate or infer new device coverage. CI/build notes remain fork-only.

## Submitted upstream PRs

The user explicitly authorized submission after accepting the device-tested
version. Both PRs are now open, with the owner's original image first under
each title:

- [#763 — selection/group editing/alignment](https://github.com/willfaust/Madeira/pull/763), ready for review.
- [#764 — panel placement](https://github.com/willfaust/Madeira/pull/764), draft depending on #763.

Both upstream CI runs currently report action_required. The authenticated built-in
browser confirmed #763 is awaiting approval from an upstream maintainer. This is
not a compiler failure or our fork's Actions-disable gate; do not retry, alter
security settings or call pending CI a pass. #764's main-based diff includes #763
until it merges; its panel-only comparison remains six files. No fork build/CI
tooling is included. See [the submission record](docs/local-build/PR-PREPARATION.md).

## Current PR preparation after owner acceptance

See [the current PR preparation record](docs/local-build/PR-PREPARATION.md).
The owner accepted the installed 0.3.13 editor in manual use and requested PR
preparation. Both clean feature branches are now integrated with official 0.3.30
and pass host regressions; current-head Mac CI and device checks are still pending.
The installed IPA/build-tooling checkpoint below remains 0.3.13. Keep these sources
and evidence separate. The new live per-game UI supersedes the old advanced
`env.MADEIRA_TOUCH_MOUSE` setting for library games; sessions outside the library
retain the existing environment behavior. Official editor submissions are #763 and #764.

## Latest delivery checkpoint — Run #15

Read [the installed-source device results](docs/local-build/RUN15-DEVICE-RESULTS.md)
alongside the runbook and ledger. Run #15's exact 0.3.13 IPA is independently
verified and installed via iLoader with all 837 backed-up files preserved. The
native slider tracking/release repair passed physical observation. A one-finger
pinch-continuation HID probe remains unresolved and needs human-touch confirmation;
do not report all gestures passed. Clean feature-only review branches are pushed.
Fork main and the review branches now use official 0.3.30, while the installed IPA
remains the tested 0.3.13 source. New-source Mac/IPA/device checks are separate.
Do not rebuild for notes alone.

## Build documentation entry point for every agent

Start at this repository-root file before any IPA task. Read the following tracked
documents in full; conversation memory and temporary `work/` logs are not substitutes.

| Document | Purpose |
| --- | --- |
| [IPA build runbook](docs/local-build/IPA-BUILD-RUNBOOK.md) | Build/reuse procedure, source and SDK checks, packaging, installation and device gates |
| [Persistent CI lessons](docs/local-build/CI-LESSONS.md) | Actual failures and fixes, BCD/Turing applicability, evidence and expiry constraints |
| [Contribution rules](CONTRIBUTING.md) | Sign-off, licensing and upstream contribution requirements |

The latest fork-only build tooling and its matching notes are maintained on
[`feature/controller-editor-native-reuse`](https://github.com/sky9662/Madeira/tree/feature/controller-editor-native-reuse).
Check that branch's tracked documentation when working from an older feature
checkout. Keep new failure lessons in the runbook/ledger and keep this entry point
linked; do not leave essential build instructions only in a chat or local scratch file.
Other repositories do not inherit these instructions automatically. When handing
off, identify this fork, the target branch and this `AGENTS.md` explicitly. `main`
remains the official upstream tree and therefore does not carry our fork-only notes.

The user chose exactly two editor PRs: controller selection,
movement/resizing and alignment together; panel placement separately. Build/CI
tooling and our operational build notes stay in this fork and are not a third
upstream PR. The later touchscreen-mouse request is an independent feature.
Before preparing feature PRs, exclude fork-only CI and build
notes from their final diffs while preserving required feature tests and licensing.
The two editor PRs and the later independent touchscreen-mouse PR #784 were
authorized and submitted. Keep their scopes and validation evidence separate.

Before building an IPA or changing CI, read [the IPA runbook](docs/local-build/IPA-BUILD-RUNBOOK.md)
and [persistent CI lessons](docs/local-build/CI-LESSONS.md) in full. These carry forward the
applicable lessons from sky9662/bcd-games Run #66, source
`2fa14a0b1fcdd983f51897ff425e5f2c2ecdf917`. Read those documents again when upgrading
upstream. Update the failure ledger after each new failure or confirmed fix.

The CI lessons also distinguish Turing Complete's public source/fixture and
device evidence from its older title-specific compatibility records. Review
their linked applicability section; do not import game assets, private records,
renderer/JIT features or unrelated compatibility work into this editor task.

The selection/gesture port lives on `feature/controller-editor-enhancements`.
Keep opposite-side panel placement on `feature/controller-editor-panel-placement`
as a separate, stacked PR until the first feature is merged. Keep `main` identical to official
willfaust/Madeira; never add feature or CI commits to it. The old BCD repository is
read-only reference. Do not mix touch acceleration, Turing, Cloud changes or other
features into this port. Do not open an upstream PR before the user's device test.

The current integration baseline is official 0.3.13, `8d10ecd9ecd9d4fcb03d9385f0b26bae61625e2d`.
The earlier verified 0.3.6 IPA is a separate checkpoint, not evidence that 0.3.13
builds. After an upstream upgrade, update the IPA version assertion and run the full
normal pipeline for changed native inputs; never use the verifier-only donor mode.
0.3.13 is now verified by Run #6 (52008818460), build source
`7637811d89ace9783070ac263047138d3ed88b91`, artifact 17957763843. Exact hashes,
expiry and evidence are in the runbook/lessons. Preserve the successful payload;
documentation updates alone must not trigger another build.
The combined panel/gesture build is now verified by Run #10 (52073139550), source
`a0196718de93c73672338dc385526d3394f8db66`, artifact 17986905656. Its IPA retains
the official bundle ID. Its first iLoader extraction was blocked when
Windows reported error 225 for Wine's `i386-windows/dxdiag.exe`. Record the actual
security detection and ask the user to review it; do not disable protection,
restore quarantined files, strip runtime files or silently use the older IPA.
The user resolved the block and iLoader successfully installed a019671; installed
source and unchanged layout hashes were verified. Direct-on-button single/group
pinch and continuous single-panel midpoint crossing passed device observation.
Device testing exposed a stale group-panel resize snapshot after slider release.
Run #12 built the GestureState cleanup, but its physical test exposed premature
release while a finger was still on the slider. The subsequent native UISlider
tracking repair requires its own App build and physical held-contact validation.
Old-source device results do not validate later repairs; see the latest ledger entry.

Run #11, source `503899890d2f5364af2cfe9d7a2f851654c03683`, passed macOS
preflight and all native components, but its app job was blocked before executing
any steps: `repository invocation blocked` (attempt 24, 2026-12-28 00:15 UTC).
Actions remain enabled and the workflow active. This is distinct from the earlier
zero-step runner-admission annotation. Stop automatic retries on this error;
preserve completed components and diagnose the provider restriction before retrying.
There is no repaired IPA or physical pass from this run yet.

Resolved diagnosis: Actions' repository settings and workflow API can report
enabled/active while the fork-level Actions gate is disabled. Visit the repository's
Actions landing page in the authenticated built-in browser; it exposes the fork
disable notice and normal re-enable button. The user authorized restoration, and
the page confirmed Actions Enabled. A fresh normal Run #12 (52227973515), source
`fdb7f358d6c7bbc1c34b2551641166da8ac5d6cf`, was accepted and created real jobs.
Its app source matches 5038998; the intervening commit changed documentation only.
Do not infer quota exhaustion from a zero paid budget alone or change billing.
Run #12 later succeeded and its exact-source IPA was installed with current data
preserved. That build success did not establish the slider repair: physical testing
failed during continuous tracking. Preserve that distinction in all handoffs.

Follow [CONTRIBUTING.md](CONTRIBUTING.md): sign off commits (`git commit -s`), preserve
all copyright/licence notices and Madeira's Converter Exception. Reused BCD Material
retains its GPL-3.0-only and LICENSE-BCD.md terms; do not relabel it GPL-3.0-or-later.
Do not modify FEX source: its contribution policy prohibits AI-generated code.

Keep the existing TouchControl/ControlPreset schemas and native Madeira controller
architecture. Selection and gesture state are transient. Preserve locks, normalised
positions, real control shapes and layout/session scale. Alignment uses BCD's 7 pt
nearest edge/centre algorithm and 80 pt cross-axis proximity, always enabled.

Prefer reusing verified native outputs when a task changes only App code. Check
immutable donor provenance, successful component jobs, matching native inputs and
SDK, and intact/unexpired artifacts; rebuild the current App and keep all runtime,
licence and IPA checks. Do not schedule every unchanged component merely to copy
it between runs. Rebuild affected components when their actual inputs change.
The existing verifier-only mode still rejects App changes; App-only reuse needs
its own tested contract and full App preflight, not a relaxed verifier-only guard.

The explicit App-only path is `native_run_id=<completed donor>` together with
`native_reuse_mode=app-only`. It accepts current App Swift edits and narrowly
listed host/CI notes only; changed native pins, recipes, prebuilts or SDK still
fail. Both the donor's component success and each artifact's run/source/repository
identity are mandatory. Downloaded archives must match API SHA256 and ZIP CRC
before safe extraction. All normal App preflight and final runtime/IPA gates stay.
Native artifact producers now retain outputs 30 days; older one-day artifacts do
not gain a new expiry. The default verifier-only mode keeps rejecting App edits.
Keep this CI work on `feature/controller-editor-native-reuse`, separate from the
two feature PRs. Local guard success is not proof of the new path's Mac/App build.
Run #15 (52400232373, source e5a9e05) subsequently proved the full single-job
App-only path on a real Mac and produced an independently verified IPA. Refer to
the ledger for exact source/hash/expiry; physical tests are still a separate gate.
Run preflight on this actual CI checkout before dispatching, not only the panel
branch: Run #14's first real Mac passed donor/SDK validation but exposed an obsolete
global retention-count assertion before App compilation. The ledger records its
targeted test repair; keep both IPA and native retention checks.

Before pushing a workflow change, inspect active/queued runs and existing artifacts.
Follow the push-triggered run; do not dispatch a duplicate or cancel another run.
Documentation-only commits do not require rebuilding identical inputs. Report the
actual build source SHA separately from later documentation commits.

Run focused Swift editor/layout/interruption regressions and IPA-verifier negative
controls before the expensive macOS jobs. Preserve existing assertions; unavailable
macOS/UIKit/fixture checks are not passes. Diagnose full first-fatal-step logs before
retrying; retain verified caches and only change proven affected inputs.

Success requires the actual IPA artifact, ZIP integrity, bundle ID/version/source SHA,
compiled editor marker, existing runtime-component verification and retained licence
notices. CI success is not iPhone validation. Do not touch device saves or automatically
resolve Cloud conflicts. Retain downloadable artifacts and record their SHA256/expiry.
