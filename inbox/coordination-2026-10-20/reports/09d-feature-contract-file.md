# Report 09d · Contract files of ftr-005 (agf-architecture, headless)

Run on 2026-10-20. No commit, no `agf-git`. Session log `2026-10-20-contrats-ftr-005` closed with `captured`; outcome event logged. Files touched: five files in `ftr-005`'s `contracts/` folder, the feature file (table, step 2), `ARCHITECTURE.md` with adr-036 (step 3) and its history is unchanged.

## Headless result

Not run through a validator.

```json
{"status": "complete", "intent": "update",
 "artefacts": [{"id": "architecture", "path": "product-knowledge/ARCHITECTURE.md", "action": "updated"}, {"id": "ftr-005", "action": "updated"}],
 "decisions": ["adr-036 : le contrat d'une feature s'écrit d'abord dans son contracts/, la première story le copie dans bmad-ihm:contracts/openapi.yaml (remplace adr-026)"],
 "assumptions": ["[hypothèse] bmad-ihm:contracts/openapi.yaml, créé par la première story", "[hypothèse] enveloppe { data } et champs code/reference de l'erreur d'après ck:2-architecture#2-3-conception-d-api-rest@a02aa42", "[hypothèse] délai de 10 secondes", "[hypothèse] suivi des renommages par JGit"],
 "open_questions": ["ftr-005#q1", "ftr-005#q5", "ftr-005#q6", "architecture#q15", "architecture#q23"],
 "manual_gates": [], "blockers": []}
```

## Files written

The skill (« Contract changes of a feature », step 2) says **one file per contract**, `contracts/<contract-slug>.<ext>`. I followed it, so no shared `openapi.yaml` was written and step 2 of the brief applied: the feature's table now names `<contract>.yaml` per row. All five parse as OpenAPI 3.1.0 (checked with PyYAML).

| File | Route | Bytes |
|---|---|---|
| `contracts/vaults.yaml` | `GET /api/v1/vaults` | 1194 |
| `contracts/artifact-list.yaml` | `GET /api/v1/vaults/{vault}/artifacts?type=&status=` | 4423 |
| `contracts/artifact.yaml` | `GET /api/v1/vaults/{vault}/artifacts/{key}` | 4524 |
| `contracts/artifact-links.yaml` | `GET …/artifacts/{key}/links` | 4373 |
| `contracts/artifact-history.yaml` | `GET …/artifacts/{key}/history` | 4173 |

Shape choices, all from the requirements or the architecture:
- Envelope `{ data }` and `application/problem+json` with `code` and `reference` (`[hypothèse]`, ck 2.3). Each file repeats the small `Problem` schema because a shared file would be listed by no row (`contract-unlisted`).
- `artifact`: the body is **raw markdown**; the front renders and sanitises it (`adr-018`, `EXPERIENCE.md`, `req-018#ac4`). `fields` are typed (`text | list | link`); `frontmatterReadable` false gives empty fields and the body anyway (`req-017#ac6`); `family` is nullable (`adr-035`).
- `artifact-links`: outgoing and incoming each carry `state: available | unavailable` so the page keeps its body and names the part (`req-020#ac4`, `req-021#ac4`); a missing target has `missing: true` and null title and status (`req-020#ac3`).
- `artifact-history`: `state: available | no-modification | no-git-repository` (`req-024#ac3`, `ac4`), commits with `id`, `date` (date-time, git's zone), `author` as git records it, `subject`.
- Errors: `400 invalid-key` (`ftr-005#q6`), `404 vault-not-found | artifact-not-found` (`req-028#ac3`, `req-016#ac2`), `422 not-a-vault` (`req-028#ac4`), `503 artifact-list-unavailable` (`req-028#ac5`).
- `key` pattern `^([a-z]{3}-[0-9]{3,}|prd|architecture|design|experience|product-glossary)$` from `adr-033`.

## Open points left as « à préciser »

- Format of a vault name and how a vault is designated (`cap-administration#q4`).
- The values of `family` (`design#q10`) and the order of types after « feature avant requirement » (`ftr-005#d1`).
- Which fields render as tags (`cap-consultation#q4`); the order of links.
- The exact message of `invalid-key` (`ftr-005#q6`).
- Truncated or late history, and pagination of a long history (`ftr-005#q5`, `ftr-005#d1`); the display of the author (`architecture#q15`) and of the date (`experience#q20`).

## Entry written in the architecture

`adr-036` · « Le contrat d'une feature s'écrit d'abord dans son dossier contracts/, puis est copié dans bmad-ihm:contracts/openapi.yaml par la première story ; chaque feature qui change des routes écrit son propre fichier », replaces `adr-026`, tagged « Proposition du coordinateur (brief 09d) [déclaré] ; à confirmer par le product owner ». I chose an adr rather than a question because the rule changes where the contract is written (the feature folder, one file per contract) and keeps the code file as the reference after the first story, which is what the skill says. The `Décisions` list and the `Contrats` paragraph of `ARCHITECTURE.md` were updated to name adr-036. `lint_architecture.py`: `ok: true`, 0 findings. `ARCHITECTURE.md` is 641 lines.

## `check.py`

`check.py --paths` on the feature folder and `ARCHITECTURE.md`: `{"counts": {"error": 0, "warning": 1, "info": 0}, "checked": 2}`, the warning being the architecture's size. The five `contract-file` errors of report 09c are gone.

## Feedback

- 2026-10-20 · + · method — The skill's one-file-per-contract rule and `check.py`'s `contract-file` rule agree, and the check cleared the five errors as soon as the files existed — `uv run agf-method/scripts/check.py --paths product-delivery/features/ftr-005-*` — keep.
- 2026-10-20 · - · method — Several contracts of one OpenAPI family cannot share a schema file: each file repeats `Problem`, because a shared file would be flagged `contract-unlisted` — `contracts/*.yaml`, rule `contract-unlisted` — let a row list several files, or ignore a file that a contract file references.
- 2026-10-20 · ? · method — The brief asked for one `openapi.yaml` while the skill says one file per contract, and adr-026 had chosen one shared code file; I had to supersede an adr to reconcile them — `.github/skills/agf-architecture/SKILL.md` (« Contract changes of a feature »), `ARCHITECTURE.md` adr-036 — say in the skill whether an OpenAPI product keeps one file per route or one for the product.
