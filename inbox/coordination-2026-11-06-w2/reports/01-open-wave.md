# Report 01-open-wave (wave 2)

Brief 01-open-wave, analyst / UX designer under the product owner's delegation. Vault `main`, base `0bc6a0e`.

## Outcome
sty-137 to sty-141 exist in `product-delivery/backlog/`, all `in-progress` (via `ready`). ftr-004#d36, ftr-009#d3, design#d33 and sty-136#d5 are written. `agf-method check --paths product-delivery product-knowledge/DESIGN.md`: 0 errors, 36 warnings, 36 info. Saved at commit `f705b18`; `git status --short` then shows only the untracked `inbox/coordination-2026-11-06-w2/`, so no second save.

## Ids
The reserved ids were used as given (the files were written directly; `ids next` only previews, and it now answers sty-142 because of the reservation). Slugs are the ones `ids next` gives for each title. No mapping difference.

## Per story (paths under `~/dev/work/agentic-factory/sandbox/agf-studio-vault/product-delivery/backlog/`)
| id | file | repositories | transitions |
|---|---|---|---|
| sty-137 | `sty-137-le-guide-de-premier-usage-se-calcule-sur-les-faits.md` | agf-studio-back | ready (written), in-progress (written) |
| sty-138 | `sty-138-le-guide-de-premier-usage-s-affiche-se-saute-et-se.md` | agf-studio-front | ready, in-progress |
| sty-139 | `sty-139-les-connaissances-reliees-listent-les-repositories.md` | agf-studio-front | ready, in-progress |
| sty-140 | `sty-140-finitions-du-front-apres-la-vague-maquette.md` | agf-studio-front | ready, in-progress |
| sty-141 | `sty-141-finitions-du-back-apres-la-vague-maquette.md` | agf-studio-back | ready, in-progress |

For each, `set ready --check-only` returned no findings and an empty `script_failed`; I confirmed the six `to_confirm` lines verbatim with `--confirm -`, `by: analyst, sous délégation du product owner, 2026-11-06`; `in-progress` then wrote. No story stayed `draft`.
Criteria are copied from the brief in the template's numbered form (`sty-nnn#cN`); sty-137 has c1 to c8.

## Requirement for sty-139
req-027 (`active`, ac1 « Chaque repository lié est listé »): its criteria cover listing the declared repositories, so I cited it (`requirements: [req-027]`, `req-027#ac1` noted as the existing list, unchanged). req-066 was not needed. Other `requirements`: sty-137 and sty-138 req-046; sty-140 req-053 and req-023; sty-141 req-023.

## Decisions
- ftr-004#d36, ftr-009#d3, design#d33 (UX designer, `by` « ux designer, sous délégation du product owner, 2026-11-06 »), all `[hypothèse]`. ftr-004 q17 and q18 untouched.
- **sty-136#d5, not #d4**: sty-136 already has d4 (the `done` confirmation), so the next free id is d5. The brief said sty-136#d4. sty-140 Références cite `sty-136#d4` by mistake (see correction below).
- sty-136 is `done`; I only appended a decision, as wave 1 did.

## Wording choices to know
- sty-139: the maquette's Neurones text is copied verbatim (with the typographic apostrophe) in c2. I did not cite `inbox/maquette/index.html` in the story: the check warns `evidence-in-inbox` for an inbox citation, and the text is in the criterion anyway.
- sty-139: the existing rail link and route are stated as a paragraph under the criteria, not as a criterion.
- sty-140 Références cite design#d31, d32, d33 and sty-136#d4.
- design#d33 point 4 writes ⌘\ literally.

## Correction to flag
I wrote `sty-136#d4` in the Références of sty-140 while the answering decision is `sty-136#d5` (d4 is the done confirmation). The check passed, but the reference points at the wrong decision. Coordinator: fix with `agf-method entries`/a vault edit if you want it exact; I did not re-save.

## Warnings left (36)
glossary-avoid 18, ticket-cites-replaced-adr 11, criterion-text-changed 5, criterion-unparsed 1, size 1 (DESIGN.md, now longer). None concerns sty-137 to sty-141 or the four new decisions.

## Feedback
- `entries next <id> d` is the safe way to know the free decision id; the brief's `sty-136#d4` was stale.
- A done story's closing decision uses the next number, so any brief naming "d4" on a done story should ask for the next free id.

Outcome: answered
