# Per-game touchscreen mouse

## Current review correction

The maintainer requested preservation of the existing default and
`MADEIRA_TOUCH_MOUSE` configuration. The repaired feature uses Automatic/On/Off
on the game page and both session menus. Missing/null means Automatic, retaining
the old overlay rules and game/global/process config precedence. Explicit On/Off
override that policy live; returning to Automatic removes the saved override.
Previously saved booleans remain explicit choices; do not guess which were
intentional or migrate the owner's current data. The corrected source's actual
Mac build and independent IPA verification passed in [Run #19](RUN19-DELIVERY.md).
The authorized in-place installation now independently reports e7a281a/0.3.30.
Bounded USB-HID real-device checks passed: Automatic removes the override and
suppresses Absolute mouse movement with the touch overlay visible; On immediately
enables that same input; Off suppresses Touch input; restored On immediately
reenables it. Original On/Touch persists after App restart. See the delivery record
for data comparisons and untested cases. This is not a human-finger or hardware
input pass. The older default-On build and screenshots below remain historical.

Feature-only branch: `feature/per-game-touch-mouse-toggle`, source `42d06af`,
based on official 0.3.30 `10e871f`. It is independent of editor PRs #763/#764.
The fork's `feature/controller-editor-native-reuse` integrates all three for testing.
The owner authorized submission after the bounded device tests.
[PR #784](https://github.com/willfaust/Madeira/pull/784) is open, ready for review,
with one signed-off commit and five necessary files. Both original screenshots
appear under headings; their immutable public URLs are on the fork-only
`docs/touchscreen-mouse-pr-assets` branch. No screenshot binaries or operational
build notes are in the feature diff. The workflow change only invokes its new
regression test. Existing editor PRs #763/#764 remain separate and unchanged.

Fresh verification found the unchanged head `42d06af` mergeable against official
`81dce29`. Upstream Build IPA run `52908440522` reports `action_required`; it is
not a compiler or device pass. No redundant fork build or native rebuild was
started. The prior combined integration IPA and device evidence retain their
exact source stamps and explicit coverage limits.

Game page > Controls and the in-game Mouse & pointer / Mouse & keyboard sections
have a Touchscreen mouse switch. On permits screen mouse input in all pointer
modes; Off disables it immediately. The optional `LibraryEntry.touchMouse` key
preserves old library decoding with an On default. Each game stores its own value.
The runtime gate reads the active session value on each gesture. Hardware input
and virtual controls remain on their original paths. Outside library sessions,
the existing environment policy remains in effect.

Policy changes cancel screen-only held/pending gestures, invalidate delayed
callbacks and swallow existing contacts until they lift. Re-enabling requires a
fresh touch, preventing an old drag from resuming or a queued click from firing.

## Host evidence

The production-code regression `tests/host/check-per-game-touch-mouse.py` compiles
actual persistence/setter, gate, touch filtering and cancellation methods against
small UIKit/input stubs in Swift 6. It covers old-file decoding, independent game
values and JSON round trips, live gating across mode/overlay combinations, legacy
environment behavior, queued presses, held left/right/middle buttons, idempotent
cancellation, rapid re-enable, Pencil contacts and press-transport ownership.
Conditional CoreGraphics imports preserve Darwin geometry overlays.

That suite, hunt-game-fingers, hunt-touch-feel, touch-cursor, touch-gamepad,
touch-rapid and hunt-library-save pass under WSL. Swift parser and diff checks pass.
The broader long-press fixture fails on a missing extracted static extraAction
method; the translations check reports pre-existing stale keys/interpolation
problems. Both fail identically on untouched official `10e871f`. New strings cover
all six existing translation languages and are checked separately. The
mouse-pointer-own test cannot run locally without its Wine submodule. Preserve
these limits instead of changing unrelated production code or calling them passes.

## Remaining delivery gates

The real current-source Xcode App build and independent retained-IPA verification
passed in [Run #18](RUN18-DELIVERY.md). The fresh-backup same-account iLoader
upgrade is complete, and the phone reports the exact source/version and launches.
One existing launcher-argument difference in the library needs owner confirmation;
all other 1,142 backup records match at that historical upgrade checkpoint.
After owner release, [bounded device results](RUN18-DEVICE-RESULTS.md) now establish
live Touch/Absolute behavior, Off probes in all modes, virtual mouse-left while
Off and persisted game state after App relaunch with other entries unchanged.
Raw-camera motion, held/queued cancellation and hardware are still not physical
passes. The new record includes clear original PR screenshots and a fresh
current-data comparison. Do not infer device behavior from host stubs.
Run #15's historical 0.3.13 IPA does not contain this toggle.

Changed 0.3.30 native pins invalidate the old 0.3.13 whole-donor path. Use matching
component caches in a normal build; retain its outputs for later App-only reuse.
Keep this build tooling and operational record out of all feature PR diffs.
