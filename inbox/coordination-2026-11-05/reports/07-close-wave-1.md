# Report 07-close-wave-1

- Brief: 07-close-wave-1
- Outcome: answered (all seven steps done; one residual warning, see below)
- Save hash: `ff9fdc4` on vault `main` ("Clôt sty-123, sty-124, sty-125, sty-129 et sty-132 et consigne les preuves (agf-ticket)"), paths `product-delivery`.

## Stories

All five: one decision "Preuves et exceptions pour le passage à done", by "analyst (délégation du product owner, 2026-11-05)", then `transition set <id> done` with the two `to_confirm` lines passed back through `--confirm -`; each returned `written: true`, `in-progress` -> `done`, no findings.

| Story | Decision | Transition |
|---|---|---|
| sty-123 | sty-123#d3 | done |
| sty-124 | sty-124#d3 | done |
| sty-125 | sty-125#d3 | done |
| sty-129 | sty-129#d2 (initial bundle budget raised to 1.5 MB, 00e466b), #d3 (req-106#ac3 applies to the invitation's own id), #d4 (proofs, merge 9d2f70f) | done |
| sty-132 | sty-132#d2 | done |

Decision numbers were read with `agf-method entries next` before writing.

## Feature

ftr-028 was `ready`; set `in-progress` (rule: a story is `in-progress` or `done`; the `--check-only` output had no `to_confirm`). Not set `done` (five stories remain `ready`: sty-126, 127, 128, 130, 131).

## Other artefacts

- bug-005: decision bug-005#d7 (wide-profile fix 67554b0, merged db2a665).
- New bug: bug-007 at `product-delivery/backlog/bug-007-le-test-du-canal-askpass-de-localevolutiongittest-echoue.md`, `draft`, severity P3 (my proposal: only the suite signal is degraded), `role: builder`, `repositories: [agf-studio-back]`, `[observé]` facts only, "Hypothèse de cause" says explicitly that none is established. Written with the Write tool from the bug template after `ids next` (no write command exists for a ticket body).
- sty-126: **not changed.** Line 22 already reads `req-102#ac2 « L'activation n'est pas terminée : la cause change, et « Actualiser » est proposé »`, which is the criterion's current title (checked in req-102 line 37; no diff vs HEAD). The `criterion-text-changed` warning persists because the check cuts the cited title at the first `»`, i.e. at the nested guillemets of « Actualiser ». It is a limitation of the check on a title containing guillemets, not a stale citation. Nothing more can be fixed in the story by wording; fixing it needs the check to handle nested guillemets or the criterion's title to avoid them (both out of scope).

## Verification

- `agf-method check --paths product-delivery`: 0 errors, 35 warnings, 36 info. Warnings touching my files: that sty-126 warning and an existing `glossary-avoid` ("workspace") on sty-132 line 41, in the decision text (quoting `workspace.component.spec.ts`, kept verbatim).
- `grep '^status:'` on ftr-028 stories: `5 status: done`, `5 status: ready`.
- `git -C <vault> status --short`: only `?? inbox/coordination-2026-11-05/`; nothing under `product-delivery/`.

## Limitations and follow-ups

- Follow-ups returned by the transitions: sty-129 -> req-106 to become `active`; sty-132 -> req-108 to become `active` ("every acceptance criterion is cited by a done ticket"). Not applied (other artefacts, `agf-capability`); the coordinator should ask for it.
- I used the Write tool for bug-007 (no command writes a ticket body); no other file was written with an editor.

## Feedback

- `criterion-text-changed` mis-parses criterion titles containing nested guillemets; worth a gap in agf-method.
- `entries decision` accepts a JSON array (batch), which was handy for sty-129.
