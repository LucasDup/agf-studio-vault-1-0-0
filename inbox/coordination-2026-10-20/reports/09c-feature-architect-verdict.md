# Report 09c · Architect's verdict applied to ftr-005 (agf-feature, headless, Update)

Run on 2026-10-20. No commit, no `agf-git`. Session log `2026-10-20-ftr-005-verdict-architecte` closed with `captured`; outcome event logged. Files touched: `feature.md` of `ftr-005` and its history file only.

## Headless result

Not run through a validator.

```json
{"status": "partial", "intent": "update",
 "artefacts": [{"id": "ftr-005", "action": "updated"}],
 "decisions": ["ftr-005#d4 : le contrat des routes est le fichier OpenAPI de adr-026"],
 "assumptions": ["[hypothèse] bmad-ihm:contracts/openapi.yaml, à écrire avant les controllers, n'existe pas", "[hypothèse] aucun requirement ne décrit la validation des clés ni l'écoute locale (ftr-005#q6)"],
 "open_questions": ["ftr-005#q1", "ftr-005#q5", "ftr-005#q6"],
 "manual_gates": ["3 to 6 'done when' checks are written, each observable without opening a story.", "Scope has at least one entry under 'out'.", "The feature checklist passes.", "Every requirement that names this feature in its `features` passes the requirement checklist.", "The `edge-case-hunter` lens of `agf-review` has run on the feature and its requirements and its verdict is recorded in the decisions; the architect has also reviewed it if it touches the architecture.", "No open question blocks the breakdown into stories."],
 "blockers": ["check.py : 5 erreurs contract-file (openapi.yaml n'est pas dans contracts/ de la feature)"]}
```

## Items

1. Constraints: done. `adr-014` replaced by `adr-027` (local folder, cache re-checked at each open); `adr-034` added where the decision log is out of scope; `adr-032` and `adr-033` added as constraints; « local ou d'une seule équipe » became « local » (`adr-024`, `adr-033`).
2. Hypothèses: done. « dossier local ou en clone complet » is now « dossier local », the persistent clone being deferred (`adr-027`).
3. Hors périmètre: done. The cache sentence is now « L'action « actualiser » … le vault est relu à chaque ouverture d'une page et sur « actualiser », qui ne fait que forcer le recalcul » citing `adr-027`, `adr-023` and `architecture#q22`.
4. Évolutions de contrat: done as asked, with a known error. « Aucune » replaced by five rows (`vaults`, `artifact-list`, `artifact`, `artifact-links`, `artifact-history`, all `compatible`) whose Fichier is `openapi.yaml`, with a sentence naming `bmad-ihm:contracts/openapi.yaml` of `adr-026` as `[hypothèse]`. `ftr-005#q2` answered by `ftr-005#d4`. `check.py` reads the Fichier column as a file of the feature's own `contracts/` folder, so it reports five `contract-file` errors. The names match the architecture's `## Contrats` (no `contract-unknown`). I did not create a file under `contracts/`: the brief allows only the feature file.
5. Validation of `{vault}`/`{key}` and the local binding: not a check. No criterion of the grouped requirements covers it, so I recorded it as a constraint (« aucun requirement ne le décrit ») and as an open question for the business analyst (`ftr-005#q6`, a requirement is missing, review 2026-11-15). The checks stay at six.
6. Provisional reads: done, one constraint sentence (list of all artefacts, outgoing links, history git, `adr-018`).
7. `--check-only`: pasted below; not confirmed.

## Entries written

- `ftr-005#q6` (business analyst, non blocking, review 2026-11-15).
- `ftr-005#d4` (decision on the contract), then `ftr-005#q2` answered with it (now in `product-delivery/history/ftr-005.md`).

## `transition.py set ftr-005 validated --check-only`

```json
{"id": "ftr-005", "type": "feature", "from": "draft", "to": "validated", "written": false, "findings": [],
 "script_passed": ["At least one requirement names this feature in its `features`."], "script_failed": [],
 "to_confirm": ["3 to 6 'done when' checks are written, each observable without opening a story.", "Scope has at least one entry under 'out'.", "The feature checklist passes.", "Every requirement that names this feature in its `features` passes the requirement checklist.", "The `edge-case-hunter` lens of `agf-review` has run on the feature and its requirements and its verdict is recorded in the decisions; the architect has also reviewed it if it touches the architecture.", "No open question blocks the breakdown into stories."],
 "validator_review": [], "follow_ups": []}
```
The architect's review is recorded (`ftr-005#d3`); the feature is not confirmed and stays `draft`.

## `check.py --paths` on the feature

Exit 1: `{"counts": {"error": 5, "warning": 0, "info": 0}, "checked": 1}`, the five errors being `contract-file`, lines 64 to 68, « le fichier `openapi.yaml` du contrat « <name> » n'est pas dans `contracts/` ». Fix, to decide: have `agf-architecture` write `contracts/openapi.yaml` in the feature's folder (a pointer or the first version of the contract), or accept the errors until the file exists.

## Feedback

- 2026-10-20 · - · method — The « Évolutions de contrat » table needs a file inside the feature's `contracts/` folder, while `adr-026` makes one OpenAPI file in the code repository the contract, so a row can only be error-free by duplicating the contract into the vault — `uv run agf-method/scripts/check.py --paths product-delivery/features/ftr-005-*/feature.md` (rule `contract-file`) — let `Fichier` be `<repo>:<path>` of the code repository's contract.
- 2026-10-20 · ? · method — A constraint of the architecture that no requirement describes (key validation, local binding) has no place in the feature but a constraint and a question — `ftr-005#q6` — add a requirement type or a way to carry architecture-only checks in « Terminé quand ».
- 2026-10-20 · + · method — `check.py` caught the contract mismatch at once and named the fix — same command — keep.
