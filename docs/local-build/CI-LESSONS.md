# Persistent Madeira CI lessons

Read [the runbook](IPA-BUILD-RUNBOOK.md) before changes/builds. Keep this file in
every future development branch and update it with evidence after new failures.

## BCD history and applicability to Madeira 0.3.6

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
