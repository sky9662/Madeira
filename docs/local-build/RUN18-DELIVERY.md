# Run #18 — 0.3.30 touchscreen-mouse delivery

[Run #18](https://github.com/sky9662/Madeira/actions/runs/52650175275), attempt 7,
completed successfully on 2026-12-30 at 03:00:22 UTC (11:00 Asia/Taipei).
Immutable source: `24a03c3818210fe5812484f92a73b142cb1a1c4b`.
The separate clean toggle branch remains `feature/per-game-touch-mouse-toggle`,
source `42d06af48fe7d27243f594ce3822b34140a72557`; editor PRs #763/#764 are unchanged.

## Build and independent payload verification

The real Mac App-only stage passed preflight, exact SDK/input and historical
donor-attempt checks, digest/CRC restore, compilation and all packaging gates.
It reused Run #17/source `65e0aab` attempt 50's ten native artifacts. Ordinary
native jobs were skipped. SDK fingerprint: `f4d1acaa8ca6770ebfa7`.

[Download Madeira-ipa](https://github.com/sky9662/Madeira/actions/runs/52650175275/artifacts/18206750444).
GitHub artifact expiry: **2027-01-29 02:59:54 UTC**. Keep the verified local IPA
after expiry; expired downloads are not reusable artifacts.

| Item | Verified value |
| --- | --- |
| Outer artifact bytes | 291379686 |
| Outer SHA256 | `8ab7a8b387d62c578ed302842d0c637ad8d809ee010993611ee831c28cad89a0` |
| Inner IPA bytes | 291379550 |
| Inner SHA256 | `9a3bd185bea4b59a51f9c73b1cd8b466c0261c0c78d0007fdbe0cf3f92648660` |
| Original bundle ID | `com.willfaust.madeora` |
| Version | `0.3.30` |
| Compiled App source | `24a03c3818210fe5812484f92a73b142cb1a1c4b` |

Independent verification completed at 07:11 UTC. It checked fresh artifact/run
identity and API digest, outer SHA256 and CRC, the exact single IPA member, inner
ZIP, source stamp, version, original bundle ID, directly linked
`Madeira.debug.dylib` editor code, all runtime components/SDK manifests and licences.
The loaded code contains the new `setTouchMouseEnabled` method and touchscreen
mouse label. Main App 0.3.30 and upstream VPN extension signing are both preserved.

## Installation and device gates

**Current checkpoint:** after the owner reported the blocked files restored,
iLoader completed the same-account in-place upgrade on the explicitly selected
USB iPhone 13 Pro Max. InstallationProxy independently confirms immutable source
`24a03c3818210fe5812484f92a73b142cb1a1c4b` and version 0.3.30 under the same
installed bundle identifier. The App launches. No security setting was changed
by the agent and no runtime file was removed or repackaged.

The fresh pre/post backup has 1,143 records each, with 1,142 exactly identical.
The only changed file is the library JSON; its only semantic difference is an
existing launcher's arguments becoming empty. Owner confirmation is pending
whether another task intentionally made that change. Preserve the current value;
do not overwrite it from an old backup or call every record unchanged. Possible
concurrent control was confirmed; the owner later released the phone. Bounded
functional results and the fresh current-data comparison are in
[Run #18 device results](RUN18-DEVICE-RESULTS.md).

The following extraction/signing failures are historical, before that successful
installation. Subsequent new-source device observations are recorded separately
in the linked results; installation and launch alone are not a functional pass.

The same-account iLoader installation was attempted after a fresh complete backup
of 1,122 current configuration/user-document records (107,678,901 bytes).
It failed during Windows extraction of `Madeira.app/i386-windows/clock.exe`:
the OS reported a virus or potentially unwanted software, error 225. Read-only
Defender records confirm new detections at 07:17 UTC. This is a different file
from the historical `dxdiag.exe` block; prior user resolution is not evidence
that this new detection is resolved or a false positive.

At that failed-attempt checkpoint, the phone still reported Run #15/source
`e5a9e05`, version 0.3.13. On December 30 at 17:17 UTC, the owner reported the `clock.exe` block
handled and the phone unlocked. A new complete backup retained 1,143 records
(107,764,046 bytes). One same-account iLoader retry passed the old extraction
point but then failed on a **new** Windows detection for
`arm64ec-windows/cryptsp.dll`, again error 225. Read-only Defender evidence dates
that new detection to 17:19 UTC; the installed source remains `e5a9e05`/0.3.13.
Prior resolution applies only to the reported detection, not every bundled file.
At 17:33 UTC the owner reported `cryptsp.dll` handled. After another fresh full
backup (1,143 records, 107,764,046 bytes), iLoader's target was explicitly checked
as the USB iPhone 13 Pro Max, not the other network-connected phone. The owner
then stopped Computer Use with Escape. The subsequently supplied iLoader log
reports a new signing-read failure on `arm64ec-windows/d3d11.dll`, error 225;
read-only Defender records confirm detection at 17:36 UTC. Installation and new
device tests remain incomplete. This is a Windows file-access block during the
signing stage, not evidence of a certificate, provisioning or CI compilation error.
Stop installation retries and require the owner's review of the new
Windows protection-history entry. Do not automate security UI, disable protection,
restore quarantined files, add exclusions, rename/repackage to avoid detection,
or strip required runtime files. A new CI build does not address this local block.
After the owner resolves it, take another current full backup, use the same
iLoader account, and verify source/version and data retention before launching.
Keep private backups, account/team identifiers and game data outside this repo.

The linked device record now covers live Touch/Absolute resumption, Off probes
in all three modes, virtual mouse-left while Off, and saved game state after
App relaunch with other entries unchanged. Raw 3D relative motion, held/queued
cancellation, game B gameplay and hardware checks remain unproven on this device.
CI and host stubs are not physical-device proof.
Old Run #15's accepted editor tests do not prove the new mouse toggle.

## Waiting and retention

Use one existing download/monitor process. During passive waiting, check once per
ten minutes without short model polling loops or routine notifications. Native
outputs were reused; do not restart them for this small App change. Run #17's
50-rerun exhaustion is final; Run #18 is successful and needs no retry. Further
documentation edits require no build. The workflow source above remains immutable
even when the fork's notes advance.
