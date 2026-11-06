# Report 08-close-wave (wave 3)

Analyst / architect / UX designer under the product owner's delegation. Vault `main`, base `8d07a48`.

## Outcome
sty-142 to sty-146 are `done` (all five files show `status: done`), each with a proof decision written before its transition. req-066 is `active`. The three ARCHITECTURE.md rows are corrected. design#d36 is written. `agf-method check` on the four paths: 0 errors, 45 warnings, 36 infos. Saved at `bb24208`; `git status --short` then shows only the untracked `inbox/coordination-2026-11-06-w3/`, so no second save.

## Per story
Order: sty-146, 144, 142, 143, 145. Each `--check-only` returned no findings and an empty `script_failed`; the two `to_confirm` lines were confirmed verbatim with `--confirm -` (`by` = analyst (délégation du product owner, 2026-11-06)); each returned `written: true`:
- "Every cited criterion and every story-only check has been verified, or an accepted exception is recorded as a decision."
- "The story is never reshaped to a newer template once `done`."

| id | status | decision | proof quoted |
|---|---|---|---|
| sty-146 | done | sty-146#d2 | front `1c2838e`, 1613/0, wide 13, lint clean, 1.06 MB, R6 |
| sty-144 | done | sty-144#d2 | front `f9ac921`, 1608/0, wide 13, lint clean, 1.06 MB, R3 |
| sty-142 | done | sty-142#d2 | back `5609951`, 1990 / Failures 1 = bug-007, build 0, R2 after one fix round, the coordinator's end-to-end proof |
| sty-143 | done | sty-143#d2 | back `d0067c5`, 1999 / bug-007 only, build 0, R4 fix first (P1) then merge |
| sty-145 | done | sty-145#d2 | back `d95529e`, `Tests run: 2004, Failures: 1, Errors: 0, Skipped: 23` = bug-007 `LocalEvolutionGitTest.theTokenReachesGitOnlyThroughTheAskpassChannelAndNowhereElse`, `ci/build` 0, R5; c4 unchanged, reasons quoted as the criterion's own « ou le rapport dit pourquoi c'est impossible » |

Each decision carries its `[hypothèse]` follow-ups as given. No inbox path is cited. The `--check-only` for sty-143 and sty-145 returned the follow-ups `req-066` to `active` and `req-023` to `active` ("every acceptance criterion is cited by a done ticket").

## req-066
`transition set req-066 active --check-only`: no findings, script_passed "Every acceptance criterion ... is cited by a `done` ticket". `to_confirm`: "If `replaces` is set, the replaced requirement becomes `retired` in the same change." and "If `provenance.verified` is false, the requirement stays flagged as unverified until confirmed." Both confirmed (the file has `replaces: null`, `provenance: null`, so neither applies). req-066 is now `active` (file shows `status: active`).

## design
design#d36 (`by` ux designer, `[hypothèse]`) at `product-knowledge/DESIGN.md` line 395, as the brief gives.

## ARCHITECTURE.md rows (edited in place; `git diff --stat`: 3 insertions, 3 deletions, no other line touched)
- Contracts table (space-code-repositories): `| \`space-code-repositories\` | fournie | API HTTP : quatre opérations, livrées par \`sty-142\` \`[observé]\` | back end | \`agf-studio-back:contracts/openapi.yaml\` ; \`SpaceCodeRepositoriesController\` | — | — | — |`. The version, auth and tests columns stay `—`: I did not read the back repository, so I did not invent the contract version, the auth model, or the controller's package path or the operation ids.
- Écarts `adr-023`: `| \`adr-023\` | Le clone de lecture et sa relecture existent (\`ManagedReadClones\`), mais aucune route \`refresh\` ; le back clone les repositories de code liés en lecture seule sous \`code/{trigramme}/{name}/\` de son dossier de données (\`sty-142\`) et les relit (\`sty-143\`). | La feature qui porte \`refresh\`. |` (the second cell lost « , \`req-066\` pour les clones de code » since that gap is closed).
- Écarts `adr-004`: `| \`adr-004\` | \`conversation-attachments\` n'a ni contrôleur ni opération (\`grep\` des mappings) ; \`runs\`, \`refresh\`, \`vault-graph\` non plus. | ... |` (both `space-setup` and `space-code-repositories` removed; « n'ont » became « n'a » for the single name).

## Warnings left (45)
glossary-avoid 23, ticket-cites-replaced-adr 11, criterion-text-changed 7, size 2, criterion-unparsed 1, evidence-in-inbox 1. Infos: template-outdated 32, feature-no-kpi 3, interface-operation-unchecked 1. Versus wave 3's opening (38 on four paths): this run's path list adds ARCHITECTURE.md, which carries pre-existing glossary-avoid 5 (« fonctionnel », lines 239, 381, 384, 387, 390), size (650 lines) and evidence-in-inbox (line 626, cites `inbox/revue-architecture-logicielle-2026-11-04.md` four times); DESIGN.md size is now 398 lines. None come from my edits.

## Feedback
- ARCHITECTURE.md l.113 (`space-setup` row of the contracts table) still reads « à écrire » though the brief says sty-137 delivered it; outside the three rows named, so left. Needs an architect pass.
- req-023 is now suggested `active` by sty-145's check (all criteria cited by `done` tickets, unlike waves 1 and 2); not applied, as the brief did not ask: for the product owner / coordinator.
- ARCHITECTURE.md: the two cells I could not verify without opening the back repository (contract version 0.1.0, auth) stay `—`; fill from `contracts/openapi.yaml` at the next architect pass.

Outcome: answered
