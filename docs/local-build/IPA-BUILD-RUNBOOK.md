# Madeira IPA build runbook

Read this and [CI-LESSONS.md](CI-LESSONS.md) before every IPA build or upstream upgrade.
The user requires these lessons to persist across future development tasks.

## Latest verified build — Run #19

Run #19, attempt 5, built source `e7a281a73edfe1cca2140611d7552cc83eb65212`
using the unchanged App-only native-reuse contract and Run #17 attempt 50.
Actual Mac build and independent local IPA verification passed. Full source,
hashes, expiry, timings, authorized installation and bounded device results are in
[Run #19 delivery](RUN19-DELIVERY.md). Installed source is now e7a281a/0.3.30;
all 1,190 pre/post upgrade files matched. Preserve the current installation/data.
The successful IPA-only run does not refresh native artifacts or become a donor.

## Previous installed build — Run #18

The 0.3.30 App-only stage succeeded at source `24a03c3`, reusing the ten complete
Run #17 attempt-50 native outputs. Its real Mac build and independent exact-source,
bundle/version, linked-code, runtime/licence, ZIP and digest checks passed.
Read [Run #18 delivery evidence](RUN18-DELIVERY.md) for the retained IPA, hashes,
expiry and separate installation/device status. Never rebuild a successful source
only for notes. Passive waiting checks are every twenty minutes with one existing
process; no short polling loops or duplicate downloads.

## Sources read for this port

All four documents were read in full from `sky9662/bcd-games`, branch
`feature/bcd-0712-upstream-cloud-ipa`: `AGENTS.md`,
`docs/local-build/IPA-BUILD-RUNBOOK.md`, `docs/local-build/CI-LESSONS.md`, and
`docs/UPSTREAM-CLOUD-CODEX-HANDOFF.md`. Historical checkpoints in them are superseded
by their verified Run #66 entry, not evidence that a previously failed run succeeded.

[BCD Run #66](https://github.com/sky9662/bcd-games/actions/runs/45652561853) built
source `2fa14a0b1fcdd983f51897ff425e5f2c2ecdf917`. Its two 0.1.712 unsigned IPAs
were payload-verified; physical-device validation remained pending. Its artifact
15049313063 expired 2026-12-09. It is historical build evidence, not a new download
or proof that Madeira 0.3.6 builds.

## Turing reference scope

Turing references were also reviewed read-only: public AGENTS and three status
documents at `sky9662/Turing-Complete-on-iOS` commit
`6e0070f65f63b79dd703bf83cb65afd238bbd9c3`, plus local November handoff/startup
diagnostics and the later title-profile follow-up. Their sourced applicability
table is in CI-LESSONS.md. Public synthetic/native passes are not commercial-game
or repaired-Madeira device evidence. Keep private notes/assets outside this repo.

## Current source baseline and adaptation

Current official baseline: `10e871fc0c24883b57fa4607d3e74d281c38d4d3` (0.3.30).
The installed Run #15 checkpoint remains 0.3.13 at `e5a9e05`; do not relabel it.
The initial 0.3.6 baseline was `d7b30a32968c794f43ca5c8e3c249404b272703e`;
its verified IPA checkpoint is recorded in CI-LESSONS.md. Fork main is fast-forwarded
to the official baseline without feature commits. Native pins changed again in 0.3.30:
Use its current build scripts and architecture, not the entire BCD workflow or app.
The official source pins are:

| Component | Git commit |
| --- | --- |
| FEX | `2c82c74e2aa7f773ef5177b7a227ad0e747c7138` |
| Wine | `eac99344da95521c13725df65e558a39ace41fa6` |
| DXMT | `759cc8db271a9096ae66b326b66ce7fdab9ee01d` |
| Madeira Dock | `ea4cbe744e04f1ab67f8c96ea0ccf309799b03a2` |

The current workflow splits LLVM/FEX/i386/runtime/app stages and fingerprints each
component's source, scripts and SDK. Preserve that design and exact caches. BCD's
older pins, LLVM 22 component setting, two bundle identities and feature-specific
DLL markers are not automatically appropriate to this newer tree.

`xcode-27` is a GitHub-hosted runner label, not a required private runner. Confirmed
by [GitHub's GA announcement](https://blog.github.com/changelog/2026-10-15-xcode-27-runner-image-generally-available/).
The current ntdll code needs iOS 27 SDK fields. Keep this runner and Debug build;
do not silently downgrade Xcode/SDK to make scheduling easier.

## Before a push or dispatch

1. Fetch the target branch, inspect its SHA, dirty files and active/queued runs.
   Push triggers this feature branch's build. Do not also manually dispatch it.
   Keep main as upstream-only and never change the old BCD project.
2. Read CONTRIBUTING.md, review licence attribution and sign off commits.
3. Run `git diff --check`, Python syntax and `bash -n tools/build/package-ipa.sh`.
   Run preflight from the actual branch being dispatched. In particular the CI
   reuse branch has different artifact retention from the panel branch: check
   each IPA upload's retention/safeguards rather than a global occurrence count.
   Run `python3 tests/host/check-controller-editor.py`,
   `python3 tests/host/check-control-presets.py`,
   `python3 tests/host/check-hunt-game-fingers.py`, and
   `python3 tests/host/check-controller-editor-ipa.py`, and
   `python3 tests/host/check-per-game-touch-mouse.py`.
   Set SWIFTC to the installed Swift compiler where necessary. Windows alone has
   no Xcode; WSL Swift tests exercise the actual pure/editor code, not UIKit.
4. The macOS plan stage also runs existing build/cache/link/runtime preflights,
   SwiftUI canvas tests and converter hash verification before native builds.
   Missing fixture or unavailable native execution must be reported explicitly.
5. Verify converter iOS SHA256
   `073f903be98e973ff38f4d79f2c48d61ef938754a77b1caedda79c9f05a068c2` and its header
   manifests via `bash build/madeira-d3d12/deps.sh`. Unlike BCD's exported tree,
   this upstream checkout tracks the correct dylib. Do not fetch a substitute.
6. Preserve the current rpmalloc mirror in workflow environment and
   `tools/build/rpmalloc-mirror.sh`: FEX's exact nested pin is absent from the old
   willfaust/rpmalloc branches. Do not alter the FEX pin to evade this.

## Failure handling

Respect GitHub's [50-rerun limit per workflow run](https://docs.github.com/en/actions/how-tos/manage-workflow-runs/re-run-workflows-and-jobs).
A startup_failure with no latest jobs can occur at that boundary; inspect the
actual run-page error, not just the previous job's capacity annotation. Stop
rerunning the exhausted run. When native stages are all completed, preserve
their full handoff for the separate App-only stage and its unchanged safeguards.

Read the complete first fatal step, surrounding logs and annotations. Record run
URL/number/source, exact command/assertion, observed cause versus hypothesis,
changed files/fix commit, local checks and subsequent CI proof in CI-LESSONS.md.
Fix the actual cause before another run. A repeated assertion requires control-flow
analysis and a real positive/negative regression, not longer sleeps or looser tests.
Keep successful caches; never bypass compiler, runtime-DLL or IPA verification.

Retry a zero-step hosted-runner admission failure only after checking its exact
annotation. `repository invocation blocked` is a different failure and requires
diagnosis rather than continued automatic retries. Run #11 attempt 24 encountered
this restriction with Actions enabled and the workflow active; the app never ran.
The API supplied no underlying cause, so do not label it a billing, capacity or
source failure without further evidence. Preserve the existing successful jobs
and exact-source artifacts. Resume failed jobs only after the restriction is
resolved; do not substitute an older IPA for the changed app source.

Check the authenticated repository Actions landing page as well as Settings and
the run page. A fork-level disable gate can coexist with permissions.enabled=true
and an active workflow. A new dispatch then returns HTTP 422 saying Actions has
been disabled for the repository. The landing page provides the supported re-enable
button; use it within the user's authorization and verify the enabled confirmation
before dispatching. This resolved Run #11's invocation block. The built-in browser
works for this check; a Windows Firefox automation limitation is not a reason to
abandon the available built-in browser. Keep account/billing observations private.

A stalled rerun can show Queued while its latest jobs list is empty, and both cancel
and force-cancel return HTTP 409 saying it has not yet queued. Preserve the original
run/artifacts rather than deleting it. After restoring the fork, the user authorized
one fresh normal dispatch (Run #12). Track any stale original request separately
and cancel it when it becomes cancellable; do not create repeated duplicate runs.

## Packaging and delivery gate

The current identity is `com.willfaust.madeora` (the spelling is upstream's), version
`0.3.30`. The verifier's default and regression fixtures must match the Xcode
MARKETING_VERSION after an upgrade. Do not reuse BCD's identity/version or package unrelated variants.
`tools/build/package-ipa.sh` builds Debug, stamps `MadeiraCommit` and
`MadeiraControllerEditor` before ad-hoc signing, retains JIT entitlements and checks
the existing runtime payload. `tools/verify-controller-editor-ipa.py` additionally
checks ZIP CRC, one app, exact bundle ID/version/source, ARM64 Mach-O, compiled
TouchControlEditState and bundled BCD attribution. Run it on both fresh/cached IPA
paths, before upload; the synthetic verifier fixtures are not a real IPA build.
Keep upstream's nested MadeiraTunnel.appex entitlement/signing checks before the
outer App signature. Source stamping must not replace extension signing during merges.

The current per-game touchscreen-mouse feature also needs live On/Off tests in all
three modes, game A/B persistence/relaunch checks, and cancellation of held and
pending touches. Preserve the original controls and hardware mouse paths. Read
[the toggle record](TOUCH-MOUSE-TOGGLE.md) for bounded host evidence and pending gates.

The `Madeira-ipa` Actions artifact retains `dist/Madeira.ipa` for 30 days. Record
the real run/artifact URL, source SHA, artifact expiry, IPA SHA256 and actual pass/skip
evidence. Keep a downloaded verified copy when possible. A green workflow without
the actual payload is insufficient. Documentation-only updates do not invalidate
an active build; record its actual SHA instead of dispatching another run.

Sign with the user's existing sideloading method and enable JIT as needed. Do not
install automatically. Before device use, back up existing layouts and saves,
including both `wine/drive_c/users/mythic` and `mobile` where present. Do not
automatically resolve Cloud conflicts. Device tests must cover marquee in both
directions, single/group movement, edge clamping, alignment, pinch/slider sizes,
locks, rotation, interruption and save/reload. CI success is not device success.

### Verified current delivery

Official base: 0.3.13 `8d10ecd9ecd9d4fcb03d9385f0b26bae61625e2d`.
Build source: `7637811d89ace9783070ac263047138d3ed88b91`.
[Successful Run #6](https://github.com/sky9662/Madeira/actions/runs/52008818460),
[download artifact 17957763843](https://github.com/sky9662/Madeira/actions/runs/52008818460/artifacts/17957763843).
Expires 2027-01-26 05:49:17 UTC. IPA SHA256:
`37cef02ae966979411f182bd7dcf49bbfb7394821e810d9ae3cf455a71096e49`.
Both original runtime verification and actual editor verification passed. This
supersedes the 0.3.6 checkpoint for delivery; it does not certify physical use.

### Verified panel follow-up

The combined panel-placement and direct-on-button gesture source is
`a0196718de93c73672338dc385526d3394f8db66`, verified by
[Run #10](https://github.com/sky9662/Madeira/actions/runs/52073139550), attempt 27.
[Download artifact 17986905656](https://github.com/sky9662/Madeira/actions/runs/52073139550/artifacts/17986905656)
before 2027-01-26 16:15:28 UTC. The IPA remains `com.willfaust.madeora`, 0.3.13,
288354348 bytes, SHA256
`119453f53edf6a226c23c4e6730af9282b3edda80917629fbaae490eba81852c`.
Both runtime verification and independently downloaded editor/panel verification
passed. Later documentation commits are not the build source.

The first iLoader import was blocked by Windows error 225 for the bundled Wine
`i386-windows/dxdiag.exe`. Preserve this payload and ask the user to review the
security detection; do not disable protection or alter runtime contents to get
past extraction. The user subsequently resolved the block; iLoader installed
a019671 and read-only checks confirmed the exact source and unchanged layouts.
Single/group direct-button pinch and single-panel crossing were observed on that
source. Group-slider release exposed stale placement and requires a repaired IPA;
see CI-LESSONS.md. Existing Run #6 phone tests cannot prove later repairs. iLoader's
same-account signing appends the existing team suffix; do not invent a fork ID.

## Verifier-only repair using completed native components

The repaired-source normal checkpoint is now [Run #12](https://github.com/sky9662/Madeira/actions/runs/52227973515),
attempt 31, source `fdb7f358d6c7bbc1c34b2551641166da8ac5d6cf`. Download
[artifact 18066248868](https://github.com/sky9662/Madeira/actions/runs/52227973515/artifacts/18066248868)
before 2027-01-27 16:23:20 UTC. Independently verified IPA: 288356945 bytes,
SHA256 `1d01c7716bbd0329682a922f2e1c667c8379954c4e2e8abf89a670a1e4d17b15`,
`com.willfaust.madeora`, version 0.3.13. See CI-LESSONS.md for the outer archive
digest and completed build gates. Later note commits are not the build source.
Do not equate this successful packaging with repaired-source device validation.

Before an in-place iLoader upgrade, take a fresh backup of current configuration
and relevant Wine user documents. On Windows, nested game-document names may
need an absolute extended-length backup path. Preserve the names, verify backup
completion, and compare all current root configuration hashes before opening the
upgraded App. Do not assume the older testing fixture is still the user's current data.

Run #12's exact-source iLoader upgrade preserved all 837 current files, but the
physical group-slider tracking test failed: the panel changed corners before
finger release in both grow and shrink directions. The native UISlider follow-up
must have its own App-only build and held-contact/cancellation device evidence.
See the latest ledger entry; a host callback pass does not prove gesture lifetime.

User policy for future work: reuse existing native outputs whose actual inputs,
source provenance and SDK match. An App-only change should rebuild the current
App, not rerun every unchanged native stage just to transfer artifacts. Preserve
successful component evidence, unexpired/integrity-checked artifacts, full App
preflight, runtime checks, licences and exact-source IPA verification. Native input
changes require rebuilding their affected components. Never reuse an older IPA
as evidence that a changed App was built or tested.

The verifier-only mode below has a narrower existing contract and must continue
rejecting App changes. A separate explicit App-only artifact reuse mode is being
implemented and tested on `feature/controller-editor-native-reuse`; use that mode
only after its positive/negative guards and real build have been verified.

### Explicit App-only build

The first complete real Mac validation of this path is Run #15 (52400232373),
source `e5a9e0595adc2c5db1e0fb67406b4fd33d2b56a5`, attempt 2. It reused Run #12
and passed full preflight, verified restoration, actual current App compilation
and all IPA gates. The independent payload hash/expiry are in CI-LESSONS.md.
This proves the build path, not physical slider behavior. Run #15 uploads only
an IPA, so future native reuse still needs a complete eligible native donor.

Dispatch Build IPA on the CI reuse branch with `native_run_id` set to a completed
same-repository native donor and `native_reuse_mode=app-only`. The default remains
`verifier-only`; an empty donor still uses the normal split pipeline. The App-only
mode needs one Mac job instead of scheduling each unchanged native component.

If selecting a completed historical attempt, explicitly provide
`native_run_attempt` (Run #17's native evidence is attempt 50). The guard validates
the attempt's immutable identity and every job's run/attempt/source in addition
to native success and the existing artifact/SDK/input checks. Without this input,
only latest jobs are accepted; an empty latest list fails rather than silently
choosing different evidence. The selected attempt is recorded in the restore manifest.

The guard permits App Swift edits, the existing Localizable.xcstrings UI catalog,
and a narrow host/CI/documentation allowlist,
and rejects all other changed files, including pins, native recipes, prebuilt
binaries and project/build settings. It requires the donor's successful plan,
LLVM/FEX/i386 and all seven runtime jobs, exact current SDK names and ten nonempty,
unexpired artifacts. Each artifact must carry the donor's run, source SHA and
repository IDs and a SHA256 digest. Restore verifies the downloaded archive's
digest and CRC, rejects traversal/symlinks/duplicates and restricts runtime
artifacts to their own component folder. No download error is ignored.

The job executes the normal macOS preflight (including SwiftUI, actual editor
callbacks and negative controls), then builds current App sources and runs every
existing runtime, licence and exact-source IPA check. It never uses the donor IPA.
Native outputs from future normal runs are kept 30 days rather than one day.
An old donor may still expire sooner; never override expiry or alter SDK to use it.
If native inputs or SDK changed, use the normal component pipeline. Keep the
original verifier-only negative controls and the new App-only provenance/archive
regressions. Actual Mac build and device evidence must be recorded separately.

If the app compiled and only packaging verification needs repair, dispatch Build IPA
on the feature branch with `native_run_id` set to the existing completed run (for
this checkpoint, `51909114102`). This selects one recovery Mac job; the ordinary
native jobs are skipped. Do not use this mode for changed app/native source or
recipes. `tools/validate-native-run.py` refuses any change outside its explicit
verification/CI/documentation allowlist and requires successful native jobs, same
repository/source provenance, matching SDK and all ten non-expired donor artifacts.
Run `tests/host/check-native-run-recovery.py` and the repaired IPA verifier tests
before dispatch. Preserve exact app dependency cache keys and the original Debug
build/runtime verifiers. The normal mode remains available with an empty input.

Xcode Debug builds may put app code in a directly loaded Madeira.debug.dylib.
Verify actual Mach-O linkage and that dylib's code, rather than expecting every
Swift type name inside the small main loader or accepting arbitrary bundle strings.

## Run #15 installed-source checkpoint

The [device result and clean-branch record](RUN15-DEVICE-RESULTS.md) is the current
entry for the independently verified and iLoader-installed 0.3.13 IPA. Read its
bounded passes and unresolved one-finger HID probe before resuming device work.
All 837 fresh pre/post upgrade files matched; later editing changed only the two
dedicated test buttons' geometry, with the other 18 controls and other backed-up
documents preserved. Never restore an old fixture over current user data.

Nine original real-device PR frames and their captions/hashes are retained locally.
These are evidence for the recorded 0.3.13 source, not a general gesture, gameplay
or newest-upstream pass. Fork main is now official 0.3.30; integration/build/device
validation of the feature branches on that newer baseline is still pending.
Avoid moving an installed-source label merely because main or documentation moved.
No new binary is needed for notes or the minimal clean-PR regression hook.
