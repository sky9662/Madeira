# Run #15 — installed native slider repair and bounded device results

Build source: `e5a9e0595adc2c5db1e0fb67406b4fd33d2b56a5`. Version: **0.3.13**. Run:
[52400232373](https://github.com/sky9662/Madeira/actions/runs/52400232373), attempt 2.
[Downloadable IPA artifact](https://github.com/sky9662/Madeira/actions/runs/52400232373/artifacts/18096846664), expiry **2027-01-27 23:22:04 UTC**.
Inner IPA: 288366323 bytes; SHA256
`4ac2307a7809c109363e7eb0663058011b2b248ead48edd02ef0da39771646e2`.
Outer archive SHA256:
`7a0d1a2c2350f75d8455e49f0fc95b93f2dd51cdc8e01be6bb40ff8beb795cf5`.

The independent download passed digest/CRC, exact source/version/original bundle
ID `com.willfaust.madeora`, actual linked ARM64 editor/panel/TrackingSlider code,
runtime and licence checks. iLoader completed a same-account in-place upgrade on
the USB iPhone 13 Pro Max. InstallationProxy confirmed the exact source. The fresh
pre/post upgrade backup matched all 837 files (79,771,062 bytes), including all six
root JSON files. The signing-account suffix on the installed bundle is expected;
the source IPA's original identifier was not replaced with a custom fork ID.

## Observed physical editor checks

The native slider repair passed both directions with a meaningful placement
change: grow held at about 248% in the original upper corner, release at 283%
to the clear lower corner; shrink held at about 170% in that lower corner,
release at 125% to the upper corner. A later complete-frame capture also shows
207% fixed under the held contact, then immediate lower-corner placement on
release with both controls still selected. These are new-source observations;
Run #12's premature relocation failure remains a historical failure.

Home interruption was injected while slider contact was still down. Returning
retained two selections and size; another shrink worked normally. An accepted
landscape rotation retained edits and allowed later resizing, but that observation
does not identify which UIKit cancellation callback executed. An unsupported
portrait-upside-down request is not evidence of App rotation/cancellation.

Marquee in both directions selected exactly two controls. Direct-on-button single
and group pinch, common movement, actual single/group alignment guides, legal
edge clamp, lock/unlock, and continuous single-panel crossing in both directions
were observed. Mouse tab, selection and 147% size survived single-panel relocation.
Group placement follows the active member's opposite side while moving across
the midpoint; idle cross-half placement selects a clear fixed corner.

Saved group data confirmed one common normalized translation
(-0.2232537838885789, -0.0005362136472377155) and one common scale multiplier
1.5367938696748382. The minimum member nx 0.033311918055265705 is legal:
the 0.03 centre clamp can snap inward by up to 7 pt. Requiring exactly 0.03 would
misclassify correct snapping. All other 18 controls matched, ignoring Madeira's
normal UUID regeneration. A later saved/reopened checkpoint still had 20 controls,
only the two test buttons' geometry changed, both unlocked, and the other 835
backed-up records unchanged. Do not overwrite the user's current layout with an
old fixture merely to reproduce screenshot coordinates.

## Unresolved pinch continuation probe — no all-gesture pass

With USB HID injection, a reported one-finger lift after a pinch leaves positions
stable but subsequent remaining-finger movement changes size. The result repeats
with contact identities 0/1, repeated explicit released slots, and identities 2/3.
For example, a 271% held/lifted group shrank to 158% during the remaining-finger
path. The App-versus-injection cause is **unconfirmed**. Human physical-touch
confirmation was requested; do not label this probe passed or silently count an
old-source result. Do not replace the gesture implementation, weaken its tests,
or rebuild on speculation alone. The pure state tests cover positional handoff,
not UIKit's actual touch count or magnification after an injected lift.

There is no gameplay, JIT, hardware-gamepad or human-usability claim here.

## Review branches and upstream cutoff

Two additive clean review branches are pushed, with signed commits:

- `feature/controller-editor-selection-pr`: `0483c4c427154c35b21b5d1de64536274a85f2cf` — 10 files,
  including only a four-line feature-test hook in the existing workflow.
- `feature/controller-editor-panel-pr`: `2eff2e8b292b88d184d7172e62e61768275984d6` — stacked on selection;
  its three-dot diff contains only six panel/code/test files.

The original build branches are preserved. Both clean branches passed compiled
editor, preset and game-finger regressions; actionlint passed the minimal test
hook. Combined App and feature-test bytes equal the actual Run #15 source. The
different Git commit IDs and smaller workflow are not a claim of a separately
compiled IPA. No official PR, force push or BCD modification was made.

At 2026-12-29 00:18 UTC, official main had advanced to 0.3.30,
`10e871fc0c24883b57fa4607d3e74d281c38d4d3`. Fork main was fast-forwarded to
that exact official commit, without custom edits. Incidental main-push Run #16
52415779899 was cancelled; it is not a feature build or a replacement for Run #15.
The verified feature baseline and IPA remain 0.3.13 (`8d10ecd`). Integration,
conflict review, build and device proof against 0.3.30 remain pending before any
official submission. Do not describe the current IPA as a 0.3.30 build. Changed
upstream native pins/recipes require fresh input analysis; an old Run #12 donor
must not be reused across that upgrade without the strict compatibility checks.

## Retained local deliverables

`outputs/pr-evidence/README.md` contains nine original, inspected 2778x1284 PNGs
with English captions and a SHA256 manifest: marquee, group 147%/207%, actual
single/group guides, opposite-side single panels, active-member group avoidance,
and slider held/released placement. No cropping, compositing or fabricated UI.
Raw Home/private frames, account identifiers, UDID and user file manifests stay
in private local work files. Local aggregate records include:
`native-slider-ipa-verification.json`, `run15-upgrade-data-verification.json`,
`run15-group-layout-verification.json`, `run15-saved-layout-verification.json`,
`run15-device-tests.json`, `clean-feature-branches.json`, `main-sync-verification.json`.
These local outputs are not assumed to exist on another agent's machine; this
tracked document preserves the material results and limitations.

Documentation and branch/test-hook cleanup do not change App/native inputs and
must not start another build. Run #15 is IPA-only; it does not refresh Run #12's
native expiry or become a complete native-artifact donor.

## Later owner report and PR preparation

The owner has now accepted 0.3.13 manual behavior and requested PR preparation.
The precise recontact observation and later 0.3.30 source integration are recorded
in [PR-PREPARATION.md](PR-PREPARATION.md). Earlier pending-status paragraphs above
are historical; the unexplained HID probe is retained rather than relabelled.
