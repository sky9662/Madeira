# Run #19 — Automatic touchscreen-mouse policy delivery

[Run #19](https://github.com/sky9662/Madeira/actions/runs/53090497869), attempt 5,
succeeded on 2027-01-01 at 06:47:23 UTC (14:47 Asia/Taipei).
Immutable build source: `e7a281a73edfe1cca2140611d7552cc83eb65212` on
`feature/touch-mouse-default-app-build`. The feature-only #784 source is
`d4bc67e3a366bb7b6f6a19d88805b94dff977ef6`; canonical integration is `ed99b1a`.
App and focused test bytes were compared equal before dispatch. Build tooling
and operational notes remain fork-only, outside the clean feature PRs.

## Build evidence

The one real Mac App job `164426587529` ran 06:11:30–06:47:23 UTC. Four earlier
attempts executed no steps and had the verified hosted-runner admission failure.
Full App-only preflight passed at 06:16:44 UTC. Donor/source/input/SDK checks and
digest/CRC-verified restoration of all ten Run #17 attempt-50 native outputs
passed. Ordinary native jobs were skipped. Current App build/package ran
06:17:28–06:46:17 UTC, followed by successful actual IPA verification and upload.
SDK fingerprint remains `f4d1acaa8ca6770ebfa7`. No native input or guard was relaxed.

The isolated build starts at the successful Run #18 source and adds the four-file
policy correction. Later delivery notes outside the strict reuse allowlist are
kept out of this immutable build source. Do not widen the guard for documentation.

## Download and independent verification

[Download artifact 18386781948](https://github.com/sky9662/Madeira/actions/runs/53090497869/artifacts/18386781948).
API expiry: **2027-01-31 06:46:21 UTC**. The verified local IPA is retained beyond
that download's expiry; expiration does not authorize a rebuild of unchanged code.

| Item | Verified value |
| --- | --- |
| Outer archive bytes | 291395438 |
| Outer SHA256 | `6a492a440710bd3dd9df7b0e4be7cfd1b512e2016762a214aa06ada1bf59b2ee` |
| Actual IPA bytes | 291395302 |
| IPA SHA256 | `b74427646578aadad1b76ea708f43d5b4afdd8ede33b92f6e11906fd4b4dea8f` |
| Original bundle ID | `com.willfaust.madeora` |
| Version | `0.3.30` |
| Exact App source | `e7a281a73edfe1cca2140611d7552cc83eb65212` |

The single download process completed at 07:19:22 UTC. Independent checks covered
run/repository/artifact/source provenance, API digest and expiry, outer bytes and
CRC, one exact IPA member, inner ZIP CRC, original bundle/version/exact source,
ARM64 executable and directly loaded Madeira.debug.dylib editor/touch-mouse code,
all native runtime contents and SDK manifests, and retained licences. A later
read of the delivered file independently recomputed the same IPA SHA256.

Retained delivery-workspace files are
`outputs/Madeira-touch-mouse-automatic-0.3.30-run19.ipa` and
`outputs/run19-ipa-verification.json`. The original outer archive and actual CI
step evidence are retained in local work files. Do not overwrite previous IPAs
or download the same artifact concurrently. No game/private account data is in
these public notes.

## Installation and device boundary

**Not installed.** The phone remains on Run #18 source `24a03c3`/0.3.30 with the
owner's current Castle Crashers/game state. Download and verification did not
interact with the phone. Before any separately authorized in-place upgrade, take
a fresh current-data backup and use the same established sideloading identity.
Do not restore an old test fixture or resolve Cloud conflicts automatically.

Automatic/On/Off, preservation of environment and overlay defaults, live changes,
return to Automatic, per-game persistence, cancellation and other input routes
still need this new source's physical checks. Old-source owner editor/gameplay
reports and current CI success do not establish those new-source device results.
Run #19 uploads only an IPA and is not a complete native-artifact donor. Keep
Run #17's native identity and real expiry unchanged. No further build is needed
for this successful source or its delivery notes.
