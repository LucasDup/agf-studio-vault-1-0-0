# Report 06c · Review corrections applied to the capabilities and requirements (agf-capability, headless, Update)

Run on 2026-10-20. No commit, no `agf-git`. Session log `2026-10-20-capabilities-corrections` closed with `captured`; outcome event logged. Files touched: the capabilities and requirements named below, nothing else.

## Headless result

Against `agf-method/schemas/headless-result.json` (read earlier today; not run through a validator).

```json
{
  "status": "partial",
  "intent": "update",
  "artefacts": [
    {"id": "req-030", "path": "product-knowledge/capabilities/cap-consultation/req-030-voir-l-apercu-d-un-vault.md", "action": "created"},
    {"id": "req-015", "action": "updated"}, {"id": "req-016", "action": "updated"}, {"id": "req-017", "action": "updated"},
    {"id": "req-018", "action": "updated"}, {"id": "req-019", "action": "updated"}, {"id": "req-020", "action": "updated"},
    {"id": "req-021", "action": "updated"}, {"id": "req-022", "action": "updated"}, {"id": "req-023", "action": "updated"},
    {"id": "req-024", "action": "updated"}, {"id": "req-025", "action": "updated"}, {"id": "req-026", "action": "updated"},
    {"id": "req-027", "action": "updated"}, {"id": "req-028", "action": "updated"}, {"id": "req-029", "action": "updated"},
    {"id": "cap-consultation", "action": "updated"}, {"id": "cap-navigation", "action": "updated"},
    {"id": "cap-acces", "action": "updated"}, {"id": "cap-administration", "action": "updated"},
    {"id": "cap-super-agent", "action": "updated"}, {"id": "cap-nfr", "action": "unchanged"}
  ],
  "decisions": [
    "cap-consultation#d2, cap-acces#d2, cap-administration#d2, cap-nfr#d3: rewritten shell approved on behalf of the analyst by the coordinateur (by: coordinateur, per brief correction 3)"
  ],
  "assumptions": [
    "[hypothèse] req-030: en cours = in-progress, exploring, ready, validated; prévu = draft, proposed, new; en vigueur = active, done; other statuses are counted by status only (to confirm by the product owner, experience#q17)",
    "[hypothèse] req-017 ac1: the type shown as a tag",
    "[hypothèse] req-022 ac4 and req-023 ac4: a link to an absent ID is shown as a point marked introuvable",
    "[hypothèse] req-024 ac5: the history follows file renames",
    "[hypothèse] req-025: for a first version the system says it is the first version (showing the whole text as added is the alternative)",
    "[hypothèse] req-027 ac4: a credential embedded in a remote is not shown (a precaution chosen by the coordinator, in no source)"
  ],
  "open_questions": [],
  "manual_gates": [],
  "blockers": []
}
```

`partial`: the corrections are applied, but the hypotheses above wait for the product owner, and cap-consultation#q4 now describes a requirement that no longer says what it quotes (see « Things you should know »). No question was added; no `transition.py` call was made.

## Corrections

| # | Finding | Status | What was done |
|---|---|---|---|
| 1 | F1, F16 | Done | **req-030 « Voir l'aperçu d'un vault »** created in `cap-consultation`, `proposed`, citing `opp-020` (ac1 counts, ac2 list of one status, ac3 empty vault, ac4 grouping, which is correction 16). Overview line moved from `cap-navigation` (Intention and Inclut, now an exclusion pointing to `cap-consultation`) to `cap-consultation` Inclut; Réussite of `cap-consultation` now mentions the overview. `req-015`: statement says « classés par type puis par titre », ac1 reworded without « première / seconde », a new ac4 for two requirements of one type; Hors périmètre no longer rules out « le filtre » (it names the status filter of `req-030`; sorting and search stay excluded) |
| 2 | F2, F15 | Done | `cap-administration`: Inclut has « Choisir et ouvrir un vault configuré » and keeps « La configuration des vaults »; title changed to « Configuration des vaults et repositories » (a free text field: changed in place, heading too). `cap-acces`: « arrivée sur un vault » removed from Inclut, added to N'inclut pas with a pointer to `cap-administration`; its Intention no longer says it arrives on a vault. `req-028`: statement proposes the vaults by name then opens the chosen one; ac3 « un vault configuré introuvable »; ac4 added for a folder that exists but has no `agf-method/` folder |
| 3 | F3 | Done | Decision `by: coordinateur` with the given text and reason on `cap-consultation#d2`, `cap-acces#d2`, `cap-administration#d2`, `cap-nfr#d3` (cap-nfr already had d1 and d2). The four stay `active` |
| 4 | F5 | Done | `req-018`: `opp-013` added to `opportunities`, and its source (the transcript's « visualiser ce markdown… ») named in Hors périmètre. `req-019`: Hors périmètre says the source path is a `[document]` choice from `inbox/prd-suggestion.md`, not a request |
| 5 | F6, F7, F13 | Done | `req-017`: statement gained a `Si … alors` for an unreadable frontmatter; ac1 marks the type-as-tag line `[hypothèse]`; **ac2 rewritten**: link fields are not rendered as tags here, they appear once, in the outgoing-links list (`req-020`), said also in Hors périmètre; ac3 uses a capability and a requirement both `active`; ac5 (status with no defined colour: neutral pastille, word shown); ac6 (frontmatter that does not parse: the page says it is unreadable and still shows the body) |
| 6 | F8 | Done | `req-016`: statement and ac2 reworded around an artefact of the list that no longer exists in the vault (no typed address); ac3 added for a living document without ID (the PRD), reached by its type |
| 7 | F9, F10 | Done | `req-024`: ac1 says « l'auteur de la modification » with fictitious author values (`auteur-a`, `auteur-b`, `auteur-c`); `Si … alors` and ac4 for a vault that is not a git repository; ac5 for a renamed file (tagged `[hypothèse]` in Hors périmètre) |
| 8 | F11 | Done | `req-025`: statement says the two versions are chosen from the list of `req-024`; ac4 status change shown as two pastilles, not YAML; ac5 first version (the system says so; showing everything as added is noted as the alternative) |
| 9 | F12 | Done | `req-026`: statement lists artefact of origin, date, text, role, question state or history reason, and the replaced decision; covers entries still in the artefacts (new ac5) and those of `product-delivery/history/`; ac3 now `answered` (not « close »), ac6 covers `dropped` and `moved`; reasons `replaced`, `corrected`, `kept` named in Hors périmètre; `links.py resolve <id>#<entrée>` cited as `[observé]` |
| 10 | F14, F21 | Done | `req-021`: « calculés au moment de l'affichage » dropped from the statement. `req-027` and `cap-administration`: « les repositories que le vault déclare », `uv run agf-method/scripts/resolve.py --config` (`repositories[]`: `name`, `remote`, `branch`) cited as `[observé]`; `req-027` statement says the remote is shown without any credential it may embed, with ac4 |
| 11 | F17, F19 | Done | `req-022` ac4 (link to an absent ID: a point marked introuvable, `[hypothèse]`) and ac5 (two fields on the same pair: one trait). `req-023` the same two as ac4 and ac5, plus ac6 (empty vault); the ordering sentence is gone from its Hors périmètre, the `[déclaré]` quote kept |
| 12 | F18 | Done, rename not possible | `req-029` title and heading are « Discuter avec le super agent à côté d'un artefact »; statement gained a `Si … alors` and ac3 (the super agent cannot answer; the artefact stays readable). **The file name still ends in `-plus.md`**: no script of agf-method renames a requirement file (`ids.py` only allocates), so I left it |
| 13 | F20 | Done | `req-020` and `req-021` use `opp-901`, `opp-902`, `ftr-901`, `req-902`, `req-903` |
| 14 | F23 | Done | `cap-super-agent` exclusion is « Modifier un artefact depuis la discussion (voir `cap-super-agent#q1`) »; the deferral stays in Contraintes (`prd#d7`) |
| 15 | UX 07 f.9 | Done | `req-025` ac2: the diff must be told apart without colour alone, by a mark or a text treatment such as strike-through; raw diff syntax (`@@`, `+++`, `---`) is still forbidden; the mark is left to `design#q13` |
| 16 | UX exp#q15 | Done | In `req-030`: the statuses of « en cours », « prévu » and « en vigueur » as given, tagged `[hypothèse]`, in ac4 and in Hors périmètre, pointing to `experience#q17` |

New requirement: **req-030** (`cap-consultation`, cites `opp-020`).

## Things you should know

- **Texts that the method does not let me rewrite are now stale**, because entries are never edited in place: `cap-consultation#q4` says `req-017` poses « chaque ID d'un champ de lien en tags », which `req-017` ac2 no longer does; `cap-acces#d1` still says the capability describes « l'arrivée sur un vault »; `cap-administration#d1` still says « lus dans agf-method/config.toml »; `cap-navigation` has no stale entry. Answering or dropping `cap-consultation#q4` is the owner's call.
- **Documents that quote the old criteria**: `EXPERIENCE.md` cites `req-016#ac2` for « Aucun artefact ne porte l'identifiant… » and `req-026#ac3` for « question close »; the criteria changed meaning (an artefact that no longer exists; `answered`). Those files belong to the UX Designer and were not touched. `jrn-007#s3` and the failure path of jrn-007 cite the old `req-016#ac2` too.
- **Opportunities**: `opp-018`, `opp-019` and others were not touched (not named in the brief); `req-018` now cites `opp-013` and `opp-020`.
- `req-015` gained ac4 beyond the letter of the brief, to make the defined order testable.
- `req-017` ac2 had to be rewritten, not just extended: the brief asks that link fields appear once, which contradicts the old « un tag par ID » criterion.
- The `req-024` Gherkin uses fictitious author values; the real value remains `cap-historique#q2`.

## `check.py` output

```
check.py --paths product-knowledge/capabilities   (42 files)
{"findings": [], "counts": {"error": 0, "warning": 0, "info": 0}, "checked": 42}

check.py   (whole vault, 87 files)
{"findings": [ARCHITECTURE.md size 360 lines (warning); jrn-005 lines 28, 51, 55 « assistant » (3 warnings)],
 "counts": {"error": 0, "warning": 4, "info": 0}, "checked": 87}
```

0 errors; the 4 warnings are older than this run and outside the files I touched (jrn-005 is retired).

## Feedback

- 2026-10-20 · - · method — No script renames a requirement or capability file when its title changes, so a title correction either leaves a stale file name or needs a manual move — `product-knowledge/capabilities/cap-super-agent/req-029-discuter-avec-le-super-agent-a-cote-d-un-artefact-plus.md` (title « Discuter avec le super agent à côté d'un artefact », file name ends `-plus`) — add `ids.py rename <id> --input -` that renames the file and keeps links by ID.
- 2026-10-20 · - · method — Entries cannot be rewritten after a correction changes what they quote, so a question and two decisions now describe the old wording — `cap-consultation#q4`, `cap-acces#d1`, `cap-administration#d1` — let `entries.py correct` work on an `active` artefact for an entry written by `exécution headless` in the same day, or have the skill list the stale entries in its result.
- 2026-10-20 · ? · method — `entries.py decision` accepted `"by": "coordinateur"` without refusing a headless-credit rule mismatch, which is what the brief asked; the same field says « exécution headless » for every other entry, so the vault mixes two credits in one run — `cap-consultation#d2` against `cap-consultation#d1` — say in `headless.md` when a caller may name a role other than `reviewer`.
- 2026-10-20 · - · method — The experience, the journeys and the design cite criteria by ID (`req-016#ac2`, `req-026#ac3`); changing a criterion's meaning in place silently breaks those citations, and no check reads them — `product-knowledge/EXPERIENCE.md`, `product-knowledge/journeys/jrn-007-…md` — add a `check.py` rule that reports a cited `req-nnn#acN` whose criterion text changed since the citing artefact was written, or ask for a new requirement that `replaces` the old one.
- 2026-10-20 · + · method — `links.py requirements --capability cap-consultation` returned all six requirements with their statements and criteria in one call, which made the post-edit check of the statements cheap — `uv run agf-method/scripts/links.py requirements --capability cap-consultation` — keep this shape.
