# Report 09 · First feature of agf-studio, a walking skeleton (agf-feature, headless, Create)

Run on 2026-10-20. No commit, no `agf-git`. Session log `2026-10-20-premier-slice-agf-studio` closed with `captured`; outcome event logged. Files touched: the feature and the nine grouped requirements (their `features` field), nothing else.

## Feature

`ftr-005` · « Lire un artefact du vault de son produit, avec ses liens et son historique », `draft`, `kpis: []`, `depends_on: []`.
Path: `product-delivery/features/ftr-005-lire-un-artefact-du-vault-de-son-produit-avec-ses-liens/feature.md`.
No KPI exists in the vault; the outcome stands in words and says so (`prd#q8`). `agf-prd` was not invoked: no KPI and no domain term were missing from the glossary.

## Headless result

Not run through a validator.

```json
{
  "status": "partial",
  "intent": "create",
  "artefacts": [
    {"id": "ftr-005", "path": "product-delivery/features/ftr-005-lire-un-artefact-du-vault-de-son-produit-avec-ses-liens/feature.md", "action": "created"},
    {"id": "req-015", "action": "updated"}, {"id": "req-016", "action": "updated"}, {"id": "req-017", "action": "updated"},
    {"id": "req-018", "action": "updated"}, {"id": "req-019", "action": "updated"}, {"id": "req-020", "action": "updated"},
    {"id": "req-021", "action": "updated"}, {"id": "req-024", "action": "updated"}, {"id": "req-028", "action": "updated"}
  ],
  "decisions": [
    "ftr-005#d1 : revue cas limites (edge-case-hunter), verdict correcte, 12 constats dont 2 élevés, aucune correction appliquée"
  ],
  "assumptions": [
    "[élevée] [edge-case-hunter] req-018 : aucun critère n'assainit le corps markdown (HTML ou script) avant affichage — reporté en ftr-005#q3",
    "[élevée] [edge-case-hunter] req-028 / req-020 / req-021 : aucun critère ne traite l'échec ou le délai d'un script d'agf-method après l'ouverture du vault — reporté en ftr-005#q4",
    "[hypothèse] les vaults sont déjà sur la machine du back end (le produit ne clone rien)",
    "[hypothèse] le premier vault ouvert est celui d'agf-studio (prd#q9)",
    "[hypothèse] JGit suit les renommages (req-024#ac5), non vérifié",
    "[hypothèse] la tranche mince précède les graphes, le diff et le journal des décisions"
  ],
  "open_questions": [
    "ftr-005#q1 un lien des listes s'ouvre-t-il d'un geste (UX Designer)",
    "ftr-005#q2 contrats de l'API dans contracts/ (Architect)",
    "ftr-005#q3 corps markdown assaini (business analyst)",
    "ftr-005#q4 échec d'un script pendant la lecture d'une page (business analyst)",
    "ftr-005#q5 historique tronqué ou en retard (business analyst)"
  ],
  "manual_gates": [
    "3 to 6 'done when' checks are written, each observable without opening a story.",
    "Scope has at least one entry under 'out'.",
    "The feature checklist passes.",
    "Every requirement that names this feature in its `features` passes the requirement checklist.",
    "The `edge-case-hunter` lens of `agf-review` has run on the feature and its requirements and its verdict is recorded in the decisions; the architect has also reviewed it if it touches the architecture.",
    "No open question blocks the breakdown into stories."
  ],
  "blockers": []
}
```

## Requirements grouped

All nine named by the brief: `req-028`, `req-015`, `req-016`, `req-017`, `req-018`, `req-019`, `req-020`, `req-021`, `req-024`. Confirmed by `links.py incoming ftr-005`. None left out.
Two reservations, neither a reason to drop one:
- `req-024#ac5` (renamed file) rests on JGit following renames, unverified for the pinned version (`architecture` adr-019). It is not proved by any « Terminé quand » check but the breakdown's coverage rule will still ask a story to cite it.
- `req-024` shows the author as git records it, which `architecture#q15` and `cap-historique#q2` leave open; no question blocks.
Requirements named in « Hors périmètre » : `req-030`, `req-022`, `req-023`, `req-025`, `req-026`, `req-027`, `req-029`, plus the vault configuration (`cap-administration#q4`), authentication (`cap-acces#q4`), refreshing the vault, and editing.
The Group step was done by editing the `features` field of each requirement (a one-line replacement of `features: []`), since no script sets it.

## « Terminé quand » (6)

1. Vault choice and list (req-028#ac1–ac4, req-015#ac1, ac2, ac4, req-019#ac1).
2. Opening a page, living documents, a vanished artefact (req-016#ac1–ac3, req-019#ac2).
3. Status badge, type tag, same colour per status, neutral unknown status, unreadable frontmatter (req-017#ac1, ac3–ac6).
4. Rendered body (req-018#ac1–ac3).
5. Outgoing and incoming links, missing ID, no link (req-020#ac1, ac3, req-021#ac1, ac3).
6. Change list with date and author, other files excluded, never-saved artefact, non-git vault (req-024#ac1–ac4).
Not cited by a check: req-016 none, req-017#ac2, req-020#ac2, req-021#ac2, req-024#ac5.

## Review

`agf-review`, lens `edge-case-hunter` only, run by me on the feature and the nine requirements (no subagent). Verdict **correcte**; recorded as `ftr-005#d1`, credited « exécution headless ».
Findings (two élevée, the rest moyenne or faible):
- [edge-case-hunter] élevée · le corps d'un artefact contient du HTML ou un script (req-018) — XSS contre `ck:7-securite#7-5-securite-frontend-typescript@43cd2ce`. Correction : assainir avant l'affichage. → `ftr-005#q3`
- [edge-case-hunter] élevée · un script d'agf-method échoue ou dépasse son délai après l'ouverture du vault (req-020, req-021, req-028#ac3) — page sans lien ou en erreur, non dite. → `ftr-005#q4`
- moyenne · fichier avec changements non enregistrés, ou clone en profondeur limitée (req-024) — historique tronqué lu comme complet. → `ftr-005#q5`
- Others, counted in `d1` only: no vault configured; list line of an unreadable-frontmatter artefact; two artefacts with the same title (selection by title); full type order beyond feature before requirement; body `id#dN` citations missing from incoming links; very long history or merge commits; a page built from two vault states when HEAD moves; thousands of artefacts with no threshold; an author with no name.
The architect has not reviewed the feature although it touches the architecture; the decision says so, and it stays in the gate line.

## `to_confirm` lines (`transition.py set ftr-005 validated --check-only`)

`script_passed`: « At least one requirement names this feature in its `features`. » `script_failed`: none. The six lines above are copied verbatim into `manual_gates`. The feature stays `draft`.

## `check.py`

`check.py --paths` on the feature and the nine requirements: `{"findings": [], "counts": {"error": 0, "warning": 0, "info": 0}, "checked": 10}`.

## Notes

- « Évolutions de contrat » says « Aucune » with a pointer to `ftr-005#q2`: the feature creates the API routes of `architecture` « Contrats », but writing `contracts/` files is `agf-architecture`'s job and outside the files this brief lets me touch.
- The template's `## Questions ouvertes` and `## Décisions` headers were written empty and then filled by `entries.py`.

## Feedback

- 2026-10-20 · - · method — No script or documented command sets a requirement's `features` field, so the mandatory Group step is a hand edit of frontmatter, against the rule that scripts write IDs and entries — `.github/skills/agf-feature/SKILL.md` (Create step 7), `.github/skills/agf-capability/SKILL.md` — add a `links.py`/`entries.py` subcommand that sets or removes a feature in `features`.
- 2026-10-20 · ? · method — The `validated` gate asks that the architect reviewed a feature that touches the architecture, but a headless run cannot supply that review and the line is not tagged to say when it applies — `uv run agf-method/scripts/transition.py set ftr-005 validated --check-only` — split it into its own `[review]` line, applicable only for a feature with an architecture impact.
- 2026-10-20 · ? · method — « Évolutions de contrat » forces a choice between « Aucune » and a `contracts/` file written by another skill, so a feature that creates the first API of a product has no honest headless answer — `.github/skills/agf-feature/artefacts/feature/template.md` — allow a one-line « à décrire » with a question, or let the feature skill write the table row alone.
- 2026-10-20 · + · method — `links.py requirements --status proposed` and `links.py incoming` gave every requirement's statement and criteria in one call each, enough to choose and check the grouping without opening files — `uv run agf-method/scripts/links.py requirements --status proposed` — keep the shape.
- 2026-10-20 · - · tooling — The shell working directory moved into a subfolder after a `cd` in an earlier call and was only restored by another `cd`, against the skills' no-`cd` rule — shell calls of this run — keep the working directory fixed per call.
