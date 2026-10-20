# Report 08c · Architecture corrections (run A) and validation of ftr-005 (run B)

Run on 2026-10-20. No commit, no `agf-git`. Session log `architecture` got a constraint entry and `captured`; outcome and validation events logged. Files touched: `product-knowledge/ARCHITECTURE.md`, `product-delivery/history/architecture.md`, `cap-navigation/capability.md` and `product-delivery/history/cap-navigation.md`, `ftr-005`'s `feature.md`.

## Headless results

Not run through a validator.

Run A (agf-architecture, Update):
```json
{"status": "partial", "intent": "update",
 "artefacts": [{"id": "architecture", "path": "product-knowledge/ARCHITECTURE.md", "action": "updated"}, {"id": "cap-navigation", "action": "updated"}],
 "decisions": ["adr-026 contrat OpenAPI", "adr-027 cache HEAD + dossier de travail (remplace adr-014)", "adr-028 (remplace adr-005)", "adr-029 (remplace adr-008)", "adr-030 (remplace adr-006)", "adr-031 liens (remplace adr-022)", "adr-032 exception de pile (review_by 2026-11-15)", "adr-033 limites des scripts et exposition", "adr-034 journal des décisions (remplace adr-020)", "adr-035 statuts (remplace adr-021)", "cap-navigation#d1 une mention d'ID n'est pas un lien"],
 "assumptions": ["[hypothèse] chemin bmad-ihm:contracts/openapi.yaml, inexistant", "[hypothèse] Python 3.12 et uv 0.13 dans l'image", "[hypothèse] délai de 10 secondes", "[hypothèse] java-diff-utils, version à vérifier", "[hypothèse] adr du journal étendus aux adr de l'architecture"],
 "open_questions": ["architecture#q1, q15, q16, q17, q19, q20, q21, q22, q23"],
 "manual_gates": ["The paradigm is named and its layers are mapped to code locations (`<repo>:<path>`).", "There is at least one `adr-<nnn>` decision, and every one has Binds, Prevents, Rule, Why and Since (an exception also has Scope, Risk, Review by).", "Every structural dimension the architecture owns is decided, deferred or an open question, including the operational envelope (deployment and environments, infrastructure or provider strategy, operations).", "Every named technology has a version verified at authoring time.", "The reviewer gate has run: the mechanical lint, the good-architecture rubric, the verification lens (versions and fit checked, not asserted) and the adversarial lens (two units obeying every decision that still build incompatibly), with the verdict given inline."],
 "blockers": ["adr-018 and adr-021 still contain `<x>` and `<type>`, which the placeholder rule of `transition.py` reads as unresolved (not re-run in this pass; reported in report 08)"]}
```

Run B (agf-architecture, Validate on ftr-005):
```json
{"status": "complete", "intent": "validate",
 "artefacts": [{"id": "ftr-005", "action": "updated"}],
 "decisions": ["ftr-005#d3 verdict passable"], "assumptions": ["élevée : ftr-005 cite adr-014/adr-023 et contredit adr-027", "élevée : adr-026 sans lignes de contrat dans ftr-005"],
 "open_questions": [], "manual_gates": [], "blockers": []}
```

## ADRs written

All `by: exécution headless`, « à confirmer par le product owner », `why` citing cadrage decision 3 for withdrawals, never decision 5 for them, and « revue 08r constat N ».

| ID | Title (short) | Replaces | Finding |
|---|---|---|---|
| adr-026 | HTTP contract = OpenAPI file in bmad-ihm, written before controllers and client | aucune | F1, F10 |
| adr-027 | Cache keyed by HEAD + working-tree digest (mtime digest without git), re-checked at each open, local folder only, no database | adr-014 | F2, F6, F13 |
| adr-028 | The product approves and rejects nothing, no governance review | adr-005 | F3 |
| adr-029 | No change request held by the product | adr-008 | F3 |
| adr-030 | The product never writes to a repository, asks no write permission | adr-006 | F3 |
| adr-031 | Links are typed link fields only; body mentions are not links; N `incoming` calls in bounded parallel | adr-022 | F4, F8 |
| adr-032 | `exception`: Java 21, Spring Boot 3.5.3, Angular 20.3 against `ck:3-…@636d758` and `ck:6-…@7599d1c`; review by 2026-11-15; owner product owner | aucune | F5 |
| adr-033 | Script calls bounded and validated before any process; `server.address=127.0.0.1`; 10 s limit and bounded pool; Python 3.12 and uv 0.13 pinned | aucune (adds to adr-018, adr-024) | F7, F12 |
| adr-034 | Decision log: entries + `history/`, sorted by the entry's own date, commit date as extra column | adr-020 | F9 |
| adr-035 | Statuses, types, link fields from `resolve.py --artefact`; family computed by the back end from `design#cp1` | adr-021 | F14, F19 |

Pins checked with `--no-text` (`changed: false`): `ck:3-developpement-backend-java#3-1-stack-technique@636d758`, `ck:6-developpement-frontend-angular@7599d1c`; the others cited come from today's earlier reads (`ck:2-architecture#2-3-conception-d-api-rest@a02aa42`, `ck:7-securite#7-5-securite-frontend-typescript@43cd2ce` verified in report 09b).

## Questions

- Written: q21 graph library (Architect, 2026-11-15); q22 « actualiser » in the experience or drop the route (UX Designer, 2026-11-15); q23 adrs awaiting the product owner (product owner, 2026-11-15).
- Dropped: q18 (decided by adr-028/029/030); q14 (replaced by the exception adr-032); q12 (dropped in favour of the exception, since `correct` cannot change its date: adr-032 holds the support dates in its risk with a review on 2026-11-15, before Angular 20's date).
- Answered: `cap-navigation#q1`, by `cap-navigation#d1` (« une mention d'ID dans le corps n'est pas un lien »), citing adr-031.
- Corrected: none in this run (q1 was corrected in report 08).

## Corrections: done or not

1. Contract: done (adr-026; one `Contrats` row per route with the short names; shapes fixed in adr-026 and the list under the table). The Emplacement `bmad-ihm:contracts/openapi.yaml` does not exist; `check.py` raised nothing, `[hypothèse]` is written.
2. Cache: done (adr-027; persistent clone moved to « Reporté »).
3. Inherited decisions: done (adr-028, 029, 030, q18 dropped). `entries.py adr` does not send a replaced adr to the history (`add_adr` writes the block and nothing else); the superseded blocks stayed in the file, so the template has no marker and the list under « Décisions » was rewritten to cover every replacement, including the ones of this run.
4. Links: done (adr-031, `cap-navigation#d1`, `cap-navigation#q1` answered).
5. Stack exception: done (adr-032). q12 dropped, not corrected, because `entries.py correct` changes the text only.
6. Scripts and exposure: done (adr-033; « Pas encore respectée par » lists that `application.yml` sets only `server.port`; image premise corrected in « Structure et déploiement »: `cgr.dev/chainguard/jre:openjdk-21-dev`, busybox shell and `wget`, no Python).
7. Decision log: done (adr-034).
8. Contract parameters: done (`?type=`, `?status=`, overview groups tagged `[hypothèse]` with `experience#q17`, source path in `artifact`, `{vault}` key rule in Conventions, `check.py` and `entries.py verdict` not called, q22 for `refresh`).
9. Evidence: done (adr-035 without the six families; q23 lists the adrs awaiting the product owner).
10. Verification: done in text (JGit « non vérifié, à vérifier dans le jar à la première story de l'historique », diff library named `[hypothèse]`, graph library moved to q21).
11. Owners: not applicable as asked. `entries.py correct` takes only `{text}` and rewrites the question line, so it cannot change the « Responsable » line. q12 is dropped; q1 still says « sponsor », to be fixed by whoever can (drop and ask again, if wanted).
12. Size: nothing done; final line count 629 (`check.py` says 630, above the 300 target). The superseded adrs stayed.

Also done from the review, outside the numbered list: the `Standards hérités` rows for the exception and for `ck:7-securite#7-5-securite-frontend-typescript@43cd2ce` (F17), and the line saying `catalogue.py` and `vault_git.py` do not serve reading (F18).
Not done: F16 (vocabulary), the « Remplacée par » line on superseded blocks (impossible: no script), the `cap-nfr` weak governance beyond adding adr-032 and adr-033.

## Run B · verdict on ftr-005

Recorded as `ftr-005#d3`. Format of `findings.md`.

Verdict global : **passable** — the feature builds on the right decisions but cites two replaced ones and misses the contract decision.

Dimensions
- Décisions citées — correcte
- Contrats — cassée
- Exposition et limites — mince
- Pile et exception — correcte

Constats
- élevée (2)
  - [Décisions citées] Fraîcheur et dossier local (Constraints, Hypothèses, Hors périmètre) — the feature cites `adr-014` and `adr-023`; `adr-027` replaces the first, its hypothesis « dossier local ou clone complet » contradicts the local-folder-only rule, and « le cache de l'architecture se renouvelle autrement (adr-023) » is false now (each open re-checks the key). Correction: cite `adr-027`, drop the clone from the hypothesis, say a page is never older than the files.
  - [Contrats] `adr-026` (Évolutions de contrat: « Aucune ») — the feature creates `vaults`, `artifact-list`, `artifact`, `artifact-links` and `artifact-history`, and the OpenAPI file must exist before the controllers. Correction: answer `ftr-005#q2` with `adr-026` and write the rows through `agf-architecture`.
- moyenne (3)
  - [Exposition et limites] `adr-033` — `{vault}` and `{key}` validation and the process pool have no requirement and no « Terminé quand ». Correction: carry them as a story of the breakdown.
  - [Exposition et limites] « local ou d'une seule équipe » (Contraintes, `adr-024`) contradicts `adr-033`, which binds 127.0.0.1. Correction: say local only.
  - [Pile et exception] The feature does not cite `adr-032` (Java 21, Spring Boot 3.5.3, Angular 20.3, review 2026-11-15). Correction: add it to the constraints.
- faible (2)
  - [Décisions citées] `adr-018` asks every provisional read (list of all artefacts, outgoing links, history) to be named and its gap filed; the feature is silent.
  - [Pile et exception] `req-024#ac5` relies on the JGit rename following, still « non vérifié » (stack table).
- Conform: `adr-018`, `adr-019`, `adr-024` (no authentication), `adr-025`, `adr-031` (link fields only), `adr-035` (statuses from `resolve.py`, neutral badge for an unknown status).
The feature status is unchanged (`draft`). No correction was applied.

## Outputs

`check.py --paths` on `ARCHITECTURE.md`, `cap-navigation/capability.md`, `feature.md`: 0 error, 1 warning (size, 630 lines). Whole vault: 0 error, 4 warnings (this one and three « assistant » in the retired jrn-005).
`lint_architecture.py`: `{"ok": true, "total_findings": 0}`.
Line count of `ARCHITECTURE.md`: 629.

## Feedback

- 2026-10-20 · - · method — `entries.py adr` accepts one `replaces`, never moves a replaced adr to the history, and has no « Remplacée par » marker, so every supersession adds an adr and the file grows to 630 lines — `agf-method/scripts/entries.py` (`add_adr`) — move a replaced adr to the history like a decision, or accept a list.
- 2026-10-20 · - · method — `entries.py correct` rewrites only the text of a question: the « Responsable » and « À revoir le » lines cannot be corrected, so a wrong owner means drop and ask again — `agf-method/scripts/entries.py` (`correct_entry`) — accept `owner` and `review` in the input.
- 2026-10-20 · ? · method — The `## Contrats` rows are looked up by exact name, yet the template invites free text in the first cell; with one row per route the table has 13 rows that differ only by name — `.github/skills/agf-architecture/artefacts/architecture/template.md` — say a row is one contract with a short name and put the detail in a list.
- 2026-10-20 · + · method — The Validate intent produced a verdict that ties each gap to an adr and can be recorded as a feature decision in one call — `uv run agf-method/scripts/entries.py decision ftr-005 --input -` — keep.
- 2026-10-20 · - · method — An architecture update that supersedes a decision cited by a feature leaves the feature citing a dead adr with no script warning — `product-delivery/features/ftr-005-*/feature.md` (adr-014) — let `check.py` warn when a feature cites a replaced adr.
