# Run #18 — observed touchscreen-mouse device results

On 2026-12-31 the owner released the USB iPhone 13 Pro Max for testing. The
installed source is `24a03c3818210fe5812484f92a73b142cb1a1c4b`, version 0.3.30,
installed through iLoader. The clean feature branch is unchanged at `42d06af`.
Testing used the existing empty Wine Notepad fixture, via USB HID and native
screen capture. No commercial game was launched and no account or save edited.

## Observed behavior

- The old fixture with no saved mouse key defaults On.
- In Touch mode, Off leaves the cursor fixed under a fresh drag; On immediately
  restores screen positioning without restarting the running session.
- In Relative mode, Off leaves the actual Help menu and cursor unchanged under
  a screen drag. The virtual mouse-left button still closes that menu while Off.
- In Absolute mode, the Off probe has no visible effect; re-enabling immediately
  restores visible cursor movement in that same session.
- Session Off is visible in the game Controls page and saved as false. Quitting
  the empty fixture and relaunching Madeira preserves Off in both JSON and UI.
- The other four library entries remain semantically identical, including their
  independent mouse flags. No commercial game B was launched to prove B gameplay.
- The fixture is finally restored On, with virtual controls visible and Touch
  mode restored. Madeira is left in the Library.

## Evidence limits

Relative On was exercised, but Notepad does not expose raw 3D camera motion, so
there is no physical raw-camera pass. Held/queued cancellation, rapid re-enable,
Pencil and hardware-route ownership pass production host tests; these were not
physically reproduced. No real hardware mouse/gamepad was available. Only the
classic Session menu and the game Controls page were exercised, not the modern
menu style. Keep these limits in any feature PR validation statement.

Some composited captures omitted SwiftUI text layers. Use only the clear unedited
originals retained locally: `outputs/pr-evidence/touchscreen-mouse-on.png`,
`touchscreen-mouse-off.png`, and `touchscreen-mouse-game-controls-off.png`.
The last image shows the persisted game switch after relaunch. Hashes and source
are in the sibling screenshot manifest. The owner subsequently authorized
submission: [PR #784](https://github.com/willfaust/Madeira/pull/784) contains the
session-On and game-Controls-Off originals immediately under its headings.
Assets are published on a separate fork-only branch, outside the feature diff.

## Current-data comparison

Use the fresh owner-released 1,155-record baseline, not the older upgrade backup.
The post-test backup also has 1,155 records: 1,153 byte-identical, none added or
removed. Input JSON differs only in key ordering and is semantically identical.
Only the test fixture's library entry changes: last-played time, explicit On,
and its active control snapshot. Existing custom-layout loading follows the
current named preset and generates fresh touch IDs (`LibraryModel.begin` and
`ControlPresetStore.layout`). No preset bank, other game entry or backed-up user
document changed. Do not claim all library control snapshots stayed byte-equal
or restore old data over another task's work. The earlier upgrade-era launcher
argument discrepancy is a separate historical record and was not overwritten.

This is a notes-only checkpoint. The successful build source and IPA hash remain
unchanged. PR #784 was authorized and submitted using that bounded evidence.
No reinstall, native build, CI rerun or security-policy change was needed.
