# Report 06 · Capability map recut for agf-studio (agf-capability, headless)

## Headless result

Written against `agf-method/schemas/headless-result.json` (read this time; not run through a validator).

```json
{
  "status": "partial",
  "intent": "update",
  "artefacts": [
    {"id": "cap-audit", "path": "product-knowledge/capabilities/cap-audit/capability.md", "action": "updated"},
    {"id": "cap-journal-preuve", "path": "product-knowledge/capabilities/cap-journal-preuve/capability.md", "action": "updated"},
    {"id": "cap-validation", "path": "product-knowledge/capabilities/cap-validation/capability.md", "action": "updated"},
    {"id": "cap-demandes-modification", "path": "product-knowledge/capabilities/cap-demandes-modification/capability.md", "action": "updated"},
    {"id": "cap-donnees-personnelles", "path": "product-knowledge/capabilities/cap-donnees-personnelles/capability.md", "action": "updated"},
    {"id": "cap-consultation", "path": "product-knowledge/capabilities/cap-consultation/capability.md", "action": "updated"},
    {"id": "cap-acces", "path": "product-knowledge/capabilities/cap-acces/capability.md", "action": "updated"},
    {"id": "cap-administration", "path": "product-knowledge/capabilities/cap-administration/capability.md", "action": "updated"},
    {"id": "cap-nfr", "path": "product-knowledge/capabilities/cap-nfr/capability.md", "action": "updated"},
    {"id": "cap-navigation", "path": "product-knowledge/capabilities/cap-navigation/capability.md", "action": "created"},
    {"id": "cap-historique", "path": "product-knowledge/capabilities/cap-historique/capability.md", "action": "created"},
    {"id": "cap-super-agent", "path": "product-knowledge/capabilities/cap-super-agent/capability.md", "action": "created"},
    {"id": "req-015", "action": "created"}, {"id": "req-016", "action": "created"}, {"id": "req-017", "action": "created"},
    {"id": "req-018", "action": "created"}, {"id": "req-019", "action": "created"}, {"id": "req-020", "action": "created"},
    {"id": "req-021", "action": "created"}, {"id": "req-022", "action": "created"}, {"id": "req-023", "action": "created"},
    {"id": "req-024", "action": "created"}, {"id": "req-025", "action": "created"}, {"id": "req-026", "action": "created"},
    {"id": "req-027", "action": "created"}, {"id": "req-028", "action": "created"}, {"id": "req-029", "action": "created"}
  ],
  "decisions": [
    "cap-consultation#d1", "cap-acces#d1", "cap-administration#d1", "cap-nfr#d2: capability rewritten for agf-studio on 2026-10-20, reason the framing note (all by exécution headless)",
    "Five retirements confirmed by coordinateur, per brief and cadrage decision 10 (no decision written by the retirements themselves: the script wrote none)"
  ],
  "assumptions": [
    "[hypothèse] a product owner configures the vaults the application opens (cap-administration)",
    "[hypothèse] agf-studio shows the list of linked repositories only, not their content, and does not write them",
    "[hypothèse] req-017 renders the type and each link ID as tags; req-022 shows direct neighbours only",
    "The third new capability is named cap-super-agent, not cap-assistant: the product glossary lists « assistant » under « À éviter » for Super agent"
  ],
  "open_questions": [
    "cap-consultation#q3 (UX Designer): status colour code",
    "cap-consultation#q4 (UX Designer): which frontmatter fields become tags",
    "cap-acces#q4 (Architect): does agf-studio require a login, and by which means",
    "cap-administration#q4 (product owner): who configures the vaults and how a vault is designated",
    "cap-nfr#q3 (product owner): page-open time threshold",
    "cap-nfr#q4 (product owner): accessibility standard",
    "cap-navigation#q1 (product owner): do ID mentions in body text count as links",
    "cap-historique#q1 (Architect): which agf-method script gives an artefact's git history and a diff (vault_git.py has none)",
    "cap-historique#q2 (product owner): how to designate who changed an artefact (git author or role)",
    "cap-super-agent#q1 (product owner): can the chat modify an artefact or only explain it"
  ],
  "manual_gates": [],
  "blockers": []
}
```

`partial`: the three new capabilities stay `draft` (an analyst approves a shell before `active`), the 15 requirements stay `proposed`, and ten non-blocking questions are open. No `transition.py` call returned a line I could not confirm under the brief.

## Capabilities

| ID | Status | Action |
|---|---|---|
| cap-audit | retired | `transition.py` with the 4 `to_confirm` lines verbatim, `by: coordinateur` |
| cap-journal-preuve | retired | same |
| cap-validation | retired | same |
| cap-demandes-modification | retired | same |
| cap-donnees-personnelles | retired | same |
| cap-consultation | active | rewritten, decision d1, questions q1-q2 dropped, q3-q4 asked |
| cap-acces | active | rewritten, decision d1, questions q2-q3 dropped, q4 asked |
| cap-administration | active | rewritten, decision d1, questions q1-q3 dropped, q4 asked |
| cap-nfr | active | rewritten, decision d2, questions q1-q2 dropped, q3-q4 asked |
| cap-navigation | draft | created |
| cap-historique | draft | created |
| cap-super-agent | draft | created (the brief's proposal was cap-assistant) |

The retired files hold nothing beyond what `transition.py` wrote.

## Requirements (all `proposed`, `features: []`)

| ID | Capability | Title | Opportunities |
|---|---|---|---|
| req-015 | cap-consultation | Lister les artefacts d'un vault par type, titre et statut | opp-020 |
| req-016 | cap-consultation | Ouvrir la page d'un artefact depuis la liste | opp-020 |
| req-017 | cap-consultation | Rendre le frontmatter en tags et en pastilles de statut | opp-013 |
| req-018 | cap-consultation | Rendre le corps markdown d'un artefact | opp-020 |
| req-019 | cap-consultation | Montrer le fichier source de chaque artefact | opp-020 |
| req-020 | cap-navigation | Montrer les liens sortants d'un artefact | opp-014 |
| req-021 | cap-navigation | Montrer les liens entrants d'un artefact, calculés à la lecture | opp-014 |
| req-022 | cap-navigation | Afficher le graphe local à côté d'un artefact | opp-014 |
| req-023 | cap-navigation | Afficher le graphe global des artefacts d'un vault | opp-015 |
| req-024 | cap-historique | Lister les modifications d'un artefact avec leur date et leur auteur | opp-016 |
| req-025 | cap-historique | Montrer le diff en ligne entre deux versions d'un artefact | opp-016 |
| req-026 | cap-historique | Afficher le journal des décisions d'un produit | opp-017 |
| req-027 | cap-administration | Lister les repositories liés d'un vault | opp-018 |
| req-028 | cap-administration | Ouvrir l'un des vaults configurés | opp-020 |
| req-029 | cap-super-agent | Discuter avec le super agent à côté d'un artefact, plus tard | opp-019 |

Every `new` opportunity (opp-013 to opp-020) is cited at least once; `links.py overview` now lists all eight as `promoted_opportunities`.
No non-functional requirement is written: the template needs a numeric threshold and no source gives one (see the questions on cap-nfr). The company knowledge has no accessibility standard (search « accessibilité »: no result) and no numeric front-end performance threshold (search « performance »: code-review checklists only).
The overview of what exists, is in progress and is planned is in cap-navigation's boundary, but no requirement carries it: the brief's list had none, and opp-020 asks it only in its Besoin.
The opportunities opp-014, opp-015 and opp-016 still point to `cap-consultation` in their `capabilities` field; I did not touch them (not in the task).

## Open questions asked

| Question | Owner | Blocking |
|---|---|---|
| cap-consultation#q3 status colour code | UX Designer | no |
| cap-consultation#q4 which frontmatter fields become tags | UX Designer | no |
| cap-acces#q4 login: required, and by which means | Architect | no |
| cap-administration#q4 who configures the vaults, how a vault is designated | product owner | no |
| cap-nfr#q3 page-open time threshold | product owner | no |
| cap-nfr#q4 accessibility standard | product owner | no |
| cap-navigation#q1 do ID mentions in text count as links | product owner | no |
| cap-historique#q1 which script gives git history and diff | Architect | no |
| cap-historique#q2 how to name who changed an artefact | product owner | no |
| cap-super-agent#q1 can the chat modify an artefact | product owner | no |

I also dropped nine open questions of the previous direction (cap-consultation q1-q2, cap-acces q2-q3, cap-administration q1-q3, cap-nfr q1-q2), each with a reason; they asked about requirements already `retired`. This goes beyond the brief's letter: it is a judgment call, and the entries are in `product-delivery/history/<cap>.md`.

## Glossary terms added

None. The terms used (diff en ligne, graphe local, graphe global, historique d'un artefact, journal des décisions, pastille de statut, repository lié, super agent) are in `PRODUCT-GLOSSARY.md`. « vault », « artefact » and « lien » are method words.

## `check.py` and `links.py overview`

`uv run agf-method/scripts/check.py` on the whole vault: 0 errors, 13 warnings, none in a file of this task:

```
counts: {"error": 0, "warning": 13, "info": 0}, "checked": 82
- product-knowledge/ARCHITECTURE.md: 360 lines, above the 300 to aim for
- product-knowledge/DESIGN.md:123, EXPERIENCE.md:36,91,135-138,217-218, journeys/jrn-005-…:28,51,55: « assistant », a word the product glossary says to avoid
```

The « assistant » warnings come from the glossary rewrite in report 02 (Super agent, « À éviter : assistant »). The UX Designer's files use the word; I did not touch them.

`uv run agf-method/scripts/links.py overview`:

```
counts: architecture draft 1 · capability active 4, draft 3, retired 5 · design draft 1 · experience draft 1 · feature dropped 4 · journey draft 6 · opportunity dropped 12, new 8 · prd draft 1 · product-glossary active 1 · requirement proposed 15, retired 14 · story dropped 6
blocking_questions: design#q1
promoted_opportunities: opp-013 … opp-020
```

## Other

- Session log `2026-10-20-capabilities-agf-studio` closed with `captured`; outcome event written.
- Citations: no `bmad-ihm:<path>` in any file of this run; every requirement is future behaviour. Evidence cited is the framing note, the PRD, `agf-method/help/artefacts.md`, `agf-method/conventions.md`, `agf-method/config.toml` and the `--help` of `links.py` and `vault_git.py`.
- I wrote `cap-super-agent/capability.md` just before calling `ids.py next capability` for that name; the script then answered `already exists`, so it did not confirm the ID before the write. The name is the one the ID rule gives.
- Correction to earlier reports: the result JSON in reports 02 and 04 was composed without reading the schema. In report 04 `artefacts` is a list of strings and `decisions` and `assumptions` are missing; the schema wants objects `{id, action}` and the two arrays. The files themselves are not affected.
- Nothing committed, no `agf-git`, no file outside the task touched.

## Feedback

- 2026-10-20 · - · method — `vault_git.py` offers only `status`, `save` and `init`: nothing reads the git history of one artefact or a diff between two versions, which cap-historique needs — `uv run agf-method/scripts/vault_git.py --help` — add `history <id>` and `diff <id> <a> <b>` to agf-method, then open a gap in the umbrella inbox
- 2026-10-20 · - · method — the requirement template has no place for the source of a behaviour that is not yet built, so I put it in « Hors périmètre » — `.github/skills/agf-capability/artefacts/requirement/template.md` — add an optional « Sources » section, or say where a `proposed` requirement cites a `[document]`
- 2026-10-20 · - · method — retiring a capability needs the same four `[review]` lines confirmed for each one, with no `[script]` line, although the files can be checked mechanically — `transition.py set cap-audit retired --check-only` — make the folder and links checks `[script]` lines
- 2026-10-20 · ? · method — dropping a stale question needs one call per question and nine calls here — `entries.py drop` — accept several questions in one call, or retire a capability's questions when its requirements are retired
- 2026-10-20 · ? · method — `ids.py next requirement` creates nothing, so two parallel calls return the same ID and the 15 requirements had to be written one by one — `ids.py next requirement --capability` — allow a batch (`{"titles": [...]}`) that returns consecutive IDs
- 2026-10-20 · - · method — the brief's name `cap-assistant` collides with the glossary, which lists « assistant » under « À éviter » for Super agent; `check.py` flags the word only after the fact — `product-knowledge/PRODUCT-GLOSSARY.md`, `check.py` on the DESIGN, EXPERIENCE and jrn-005 files — have `ids.py next capability` warn on an avoided word
- 2026-10-20 · - · tooling — the headless-result JSON in two earlier reports did not follow `headless-result.json` because the schema was not read — `agf-method/schemas/headless-result.json` — put the schema path in every brief, or give a script that validates a result
- 2026-10-20 · + · method — `check.py --paths` caught a glossary-avoid word (« journal d'audit ») and three unresolved links right after the write, so each was fixed in one step — `check.py --paths` — none
