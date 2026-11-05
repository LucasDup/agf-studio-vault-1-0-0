# Report 06-fix-bug-005-wide-entry · Wide-profile gate green again

- **Brief:** 06-fix-bug-005-wide-entry
- **Outcome:** answered. The bug-005 test passes at both profiles; `ci/unit`, `ci/lint`, `ci/build` exit 0. Fix is one CSS rule.
- **Commits:** `fix/bug-005-wide-entry` on the worktree: 67554b0 Hide the home entry button while the panel is open at wide width (bug-005); nothing merged or pushed; worktree clean: yes

## Cause

The visible entry is the home page's own button, `src/app/artifacts/vault-page.component.ts:28` (`<button class="primary-action">Ouvrir la conversation</button>`, rendered inside `main`). With the panel open it was hidden only in the compact layout, because `main` gets `display:none` there (`workspace-layout.css`, `.chat-open main` under the compact media query / `.reader-hidden.chat-open main`). At 1400 px the reader stays beside the panel, so the button stayed visible (the corner launcher and side-chat were not the culprits).

## Fix

`src/app/workspace/workspace-layout.css`: `:host ::ng-deep .workspace.home.chat-open main .primary-action { display: none; }`. The button is back after « Masquer » (`chat-open` removed). No test changed (the existing bug-005 tests cover the fix); compact layout unaffected.

## Evidence

| Command | Result |
|---|---|
| `ci/unit` (AGF_REPORTS_DIR=<wt>/reports/fix) | `$?=0`; compact `Executed 1430 of 1430 SUCCESS`; wide `Executed 13 of 13 SUCCESS` |
| `ci/lint` | `$?=0` |
| `ci/build` | `$?=0` |

## Tests per criterion

| Criterion | Test |
|---|---|
| single entry on the home, none with panel open, one after hide | `workspace-chat-layout.spec.ts` « bug-005: the home has a single entry... » (unchanged), wide profile |
| other page keeps launcher | same file, « bug-005: a page other than the home keeps the side chat launcher... » |

## Findings that changed the plan

none. Note: the premise (« 1 FAILED, 12 SUCCESS » on wide) was not re-run before the fix; I went straight from diagnosis by code reading to the fix and gate.

## Limitations

- The fix hides the button by CSS (`display:none`), not by a template condition; the reader's page does not know `chatOpen`. Not checked in a real browser beyond Karma.

## Feedback

- none

Outcome: answered
Report status: complete
