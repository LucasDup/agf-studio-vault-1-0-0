# Report 08-close-wave (wave 2)

Brief 08-close-wave, analyst / UX designer under the product owner's delegation. Vault `main`, base `f705b18`.

## Outcome
sty-137 to sty-141 are `done` (all five files show `status: done`), each with a proof decision; design#d34 is written. `agf-method check --paths product-delivery product-knowledge/DESIGN.md`: 0 errors, 36 warnings, 36 infos. Saved at `6637e36`; `git status --short` then shows only the untracked `inbox/coordination-2026-11-06-w2/`, so no second save.

## Per story
Order: sty-140, sty-139, sty-141, sty-137, sty-138. Each decision was written before its transition. Each `--check-only` returned no findings and an empty `script_failed`; every `to_confirm` line was confirmed verbatim with `--confirm -` (`by` = analyst (délégation du product owner, 2026-11-06)); each returned `written: true`.

Confirmed lines (same two for all five):
- "Every cited criterion and every story-only check has been verified, or an accepted exception is recorded as a decision."
- "The story is never reshaped to a newer template once `done`."

| id | status | proof decision | proof quoted |
|---|---|---|---|
| sty-140 | done | sty-140#d2 | front merge `21c22d1`, 1579/0, wide 13, lint clean, 1.04 MB, R5 |
| sty-139 | done | sty-139#d2 | front merge `571c619`, 1585/0, 13, lint clean, 1.04 MB, R4 fix first |
| sty-141 | done | sty-141#d2 | back merge `9cb5211`, 1937 / Failures 1 = bug-007, build 0, R6 |
| sty-137 | done | sty-137#d2 | back merge `79a8d43`, `Tests run: 1970, Failures: 1` = bug-007, `ci/build` 0, 73 targeted tests, R2 |
| sty-138 | done | sty-138#d2 | front merge `00d47ae`, 1594/0, 13, lint clean, 1.05 MB, R3 fix first |

Each decision carries its `[hypothèse]` follow-ups as given in the brief. design#d34 (`by` ux designer, `[hypothèse]`) carries the four wave-2 follow-ups for the product owner. The decision numbers were the ones `entries next` gave (d2 for each story, d34 for design).

## Correction of sty-140's reference
Not done: sty-140 still cites `sty-136#d4` in its Références where `sty-136#d5` is meant. `entries correct` only changes decision and question text, owner, review; `tickets` is read-only; no command edits a story's Références once it is `done`. Left as is; the proof decision sty-140#d2 does not repeat the wrong id.

## Warnings left (36)
glossary-avoid 18, ticket-cites-replaced-adr 11, criterion-text-changed 5, criterion-unparsed 1, size 1 (DESIGN.md). Infos: template-outdated 32, feature-no-kpi 3, interface-operation-unchecked 1. Same warning count as report 01; none from this brief.

## Feedback
- The `done` check for sty-140 and sty-141 returned the follow-up `req-023` to `active` ("every acceptance criterion is cited by a done ticket"). Not applied: as in wave 1, req-023#ac8 (rights) is not delivered by these slices; for the coordinator / product owner to decide.
- A wrong reference in a done story's Références cannot be corrected by any agf-method command; either fix it before `done` or accept it.

Outcome: answered
