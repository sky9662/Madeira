# PR preparation after owner acceptance — 2026-12-29

The owner reports that lifting one finger and putting it back does not resume
resizing, that the installed version has no major issue in their testing, and
requests PR preparation. Record this as **owner-reported acceptance of Run #15
0.3.13**, not an assistant-observed finger test. The separate USB HID probe moved
the remaining finger after a reported lift; its cause is still unconfirmed. The
owner's recontact sequence does not identify the injected touch lifecycle.

## Clean feature sources integrated with current official main

Official baseline: 0.3.30 `10e871fc0c24883b57fa4607d3e74d281c38d4d3`; fork main remains identical.

- Selection/group editing/alignment: `feature/controller-editor-selection-pr`,
  `691b4f338f26e76b8c4dd0316e827e6bd49347e7`, ten changed files against official main.
- Panel placement/native slider: `feature/controller-editor-panel-pr`,
  `9fdae1681e6eaac18ea23b62c5e3c31166be247c`, six changed files against the selection branch.

The merge conflict was limited to ContentView.swift's background/disappearance
callbacks. Both editor/pinch/marquee cleanup and official TouchControlsHost slide
cancellation are preserved. The existing editor/preset/game-finger suites pass on
both merged branches. A compiled regression executes the actual overlay lifetime
bodies; removing either editor cleanup or official slide cancellation must fail.
The negative fixture initially removed a semicolon-separated expression entirely,
creating `; ;`; replacing it with a valid `_ = 0` no-op proves runtime rejection
instead of counting a compiler error as the negative result. Production cleanup
was not changed to accommodate that fixture. Official touch-slide tests pass
100000 multitouch batches and 500 layouts. Workflow actionlint and Swift source
parsing passed. None of these is a full Xcode App build or 0.3.30 device proof.

All new commits are signed off and pushed without force. The original tested
0.3.13 branches and IPA remain preserved. The screenshots still show the tested
0.3.13 predecessor and must be captioned accordingly. The PRs have since been submitted; see the submission entry below.
PR 2 is stacked: its six-file comparison is against PR 1; opening it against
official main before PR 1 merges would also show PR 1's dependency changes.

Before compiling the 0.3.30 feature heads, adapt fork build tooling to that source,
including the verifier's strict version assertion and regression fixtures. The
canonical CI reference branch still contains the tested 0.3.13 build tooling;
do not dispatch it and call that a 0.3.30 feature build. Native pins changed,
so old Run #12 whole-donor reuse is ineligible even before its expiry. Preserve
component input/SDK/digest/provenance checks and use matching caches where valid.
There is no new build triggered by this documentation or PR preparation.

## The existing way to disable blank-area touchscreen mouse input

Both the installed source and official 0.3.30 contain TouchMouseGate:
`env.MADEIRA_TOUCH_MOUSE = 0` suppresses direct screen touches before all three
pointer-mode handlers. Hardware mouse/trackpad input uses its separate path.
No new lower-level mouse gate is required to answer the user's question.

- Global UI: Settings -> Advanced -> All settings; search MADEIRA_TOUCH_MOUSE,
  set `env.MADEIRA_TOUCH_MOUSE` to `0`, then completely quit/reopen Madeira.
- Per-game UI: game page -> Advanced -> This game's config; retain all existing
  lines and add/replace `env.MADEIRA_TOUCH_MOUSE = 0`, then quit/reopen Madeira
  and start that game. Per-game lines take precedence over global settings.
- TouchMouseGate.mode is a static first-read value. On this version, switching
  between games with different desired settings also requires restarting the
  App; do not promise live per-game updates. The general Pointer and touch page
  only chooses Absolute/Relative/Touch and does not expose an Off selection.

The code default automatically suppresses some controller-overlay touches, but
keeps desktop/Touch-mode exceptions and permits explicit game overrides. These
are possible explanations, not a diagnosis of the user's specific game's state.
No phone configuration or game data was changed during this investigation.

If the user later requests an accessible per-game switch, keep that as a separate
feature PR, with correct game switching and gesture cleanup; do not mix it into
the two existing editor PRs. The current request was conditional on no existing
off mechanism, and the existing advanced setting has now been found.

## Authorized upstream submission

The owner explicitly requested submission and images immediately below both
titles. Created [#763](https://github.com/willfaust/Madeira/pull/763) and dependent
draft [#764](https://github.com/willfaust/Madeira/pull/764), with original owner
images first in each body. Their exact public bytes match the uploaded originals.
The images live only on fork asset branch `docs/controller-editor-pr-assets`,
commit `c3c9301c187f4336fe86ee7b39b3296c78ad6eca`; they do not enter either feature
branch or main. Feature heads remain 691b4f3 and 9fdae16, with 10 and 11 files
against official main respectively. The second PR's explicit panel-only comparison
against the first head contains six files. It stays draft until #763 merges.

The connected GitHub integration returned HTTP 403, Resource not accessible by
integration, on PR creation. The already configured Git credential authenticated
as sky9662 and successfully created both PRs without changing access scopes or
repository settings. Read-back verified open state, draft flags, exact heads,
mergeability, file lists and image-first bodies; both PRs were attached to chat.

Upstream CI Run 52452583151 (#763) and 52452588844 (#764) report action_required.
The authenticated built-in browser explicitly displayed, for #763, that the
workflow is awaiting approval from a maintainer. No build or native job has run
for this approval-gated attempt. Do not diagnose source, billing, runner capacity
or fork disablement from this status. Do not retry or attempt to bypass approval.
Current-head macOS/IPA/device evidence is still pending; earlier 0.3.13 evidence
and the owner's acceptance remain separate. Main and old BCD are unchanged.
