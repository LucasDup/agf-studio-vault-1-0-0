# Report 07c · Review corrections applied to the design, experience and journeys (agf-ux, headless, Update)

Run on 2026-10-20. No commit, no `agf-git`. Files touched: `DESIGN.md`, `EXPERIENCE.md`, `jrn-007` to `jrn-010`, and the entries of the first two. Session log `2026-10-20-ux-corrections` closed with `captured`; outcome event logged.

## Headless result

Against `agf-method/schemas/headless-result.json` (not run through a validator). The `manual_gates` lines are those of the status gate of the experience (`transition.py set experience active --check-only`, re-run at the end); the design and the four journeys return the same lines as in report 07 and are not repeated.

```json
{
  "status": "partial",
  "intent": "update",
  "artefacts": [
    {"id": "design", "path": "product-knowledge/DESIGN.md", "action": "updated"},
    {"id": "experience", "path": "product-knowledge/EXPERIENCE.md", "action": "updated"},
    {"id": "jrn-007", "action": "updated"}, {"id": "jrn-008", "action": "updated"},
    {"id": "jrn-009", "action": "updated"}, {"id": "jrn-010", "action": "updated"}
  ],
  "decisions": [
    "experience#d2 [hypothèse kept]: the overview groups of req-030 (en cours, prévu, en vigueur) are adopted; answers experience#q17 (by exécution headless, per brief correction 2)"
  ],
  "assumptions": [
    "[hypothèse] design cp1 status families: now tagged, the design-system rule it departs from is quoted, the exception is asked in design#q10 (corrected in place)",
    "[hypothèse] a missing link is a neutral dashed ring in line-strong with the word « introuvable », not red (cp2, cp5, cp13)",
    "[hypothèse] contrast: ink on navy-tint 8,2:1, red on red-tint 5,3:1, ink on sun-tint 9,3:1 (computed values given by the brief); ink-muted on navy-tint 4,2:1 never used",
    "[hypothèse] the vault opens on the overview (sc2) with the list below it (sc3); the journeys were aligned to the experience, not the opposite",
    "[hypothèse] wordings « Aucun vault n'est configuré. », « Les propriétés de cet artefact sont illisibles. », « Aucun historique n'est disponible pour ce vault. », « Première version de l'artefact. », and « Chargement… » for every loading state"
  ],
  "open_questions": [
    "experience#q26 (UX Designer): does an ID of a link field open the artefact, on a link row or in a tag",
    "experience#q27 (UX Designer): how the user chooses a status in the overview to list its artefacts"
  ],
  "manual_gates": [
    "[experience] The form factor and the interface system are stated, and every company standard that binds the front end is pinned as `ck:<id>` and its version, or recorded as « non documenté ».",
    "[experience] Every screen of the information architecture is reached from somewhere, and every journey that is not `retired` lands on screens it lists.",
    "[experience] Every screen lists the states it can show (empty, loading, error, no access, and the others that apply), each with its treatment.",
    "[experience] Every component named has a behaviour rule here and a visual spec in the design, or is taken from the interface system unchanged.",
    "[experience] The accessibility floor names its target level and the behaviours that meet it.",
    "[experience] No blocking open question remains."
  ],
  "blockers": []
}
```

`partial`: the documents stay `draft` (manual gates). The other open questions of report 07 (`design#q7` to `q19` except q10 reworded, `experience#q14` to `q25` except q15 narrowed) are unchanged and not repeated here.

## Corrections

| # | Finding | Status | What was done |
|---|---|---|---|
| 1 | F1 | Done | cp3 shows the source path under the title (`code`, `ink-muted`, `req-019#ac1`) and a new cp16 « Chemin du fichier source » specifies it; sc3 role and the « Ligne d'artefact » behaviour cite it; test ID `artifact-list-row-source-path` added |
| 2 | F2, F3 | Done | `req-030` cited in sc2, in the « Tuile d'indicateur » behaviour (one tile per group), in a new « Aperçu du vault » component and in `jrn-009` s2 (cap-navigation citation and the « aucun requirement » sentence replaced). `experience#q15` **corrected** to drop the overview part (see note 1); `experience#q17` answered by `experience#d2` with the three groups of `req-030`, `[hypothèse]` kept. Design cp15 « Aperçu du vault »: three indicator tiles plus the count per type and status; the status chooser is a question (`experience#q27`). Test IDs for the tile, the type/status count, the status filter, the status list, the empty message |
| 3 | F4 | Done | `jrn-008`: the climax s7 is « Passe de l'historique au journal des décisions » (two screens); the Objectif and Moment clé say the log lists every entry of the vault and that the analyst finds those of the requirement by their origin artefact, which means scanning the list; `jrn-008#q1` is referenced. I did not open a second filter question (the brief gave either option) |
| 4 | F5 | Done | One new question `experience#q26` (owner UX Designer), referenced from cp2, cp13, the « Tag de frontmatter » and « Ligne de lien » behaviours; the wrong reference to `jrn-007#q1` is gone from the experience (q26 says it takes over `jrn-007#q1`). Because `req-017#ac2` no longer renders link fields as tags, cp2 and the tag behaviour now say so |
| 5 | F6 | Done | Status-family table tagged `[hypothèse]` (header and paragraph), the design system rule quoted (« Don't invent extra states or colors », « Use the same six states everywhere »), the Prêt/Terminé difference said to rest on the mark alone; `design#q10` widened with `entries.py correct` (allowed on one's own entry while draft) to ask for the exception |
| 6 | F7 | Done | A missing link is no longer red: neutral dashed ring `line-strong` plus the word « introuvable » in cp2 (removed), cp5 and the new cp13; `red` and `red-tint` rows, the « À faire, à éviter » row and `ink` rows updated; the behaviour in the experience matches `req-020#ac3`, `req-022#ac4`, `req-023#ac4` |
| 7 | F8, F9 | Done | Spacing and text colours added to cp3, cp7, cp8, cp9, cp10; cp4 states stated; cp1 single state stated; « chargement » added to cp8; new rows cp11 Sélecteur de vault, cp12 Navigation du vault, cp13 Ligne de lien, cp14 Choix de deux versions (gesture a question, `experience#q18`), cp15 Aperçu du vault, cp16 Chemin du fichier source; the same names appear in the experience « Comportement des composants » |
| 8 | F10 | Done | New states: st20 loading (sc3, sc5 to sc9), st21 unreadable properties (`req-017#ac6`), st22 status with no colour (`req-017#ac5`), st23 vault not in git (`req-024#ac4`), st24 single version (`req-025#ac5`), st25 and st26 empty vault on sc7 and sc8, st27 very large graph (not described: `design#q12`, `experience#q23`); st2 has a wording; st3, st5, st7, st10, st17 reworded to the new criteria |
| 9 | F11 | Done | Test IDs now 65 (`links.py testids`, `problems: []`): sc7 date, text, role, state, origin artefact; sc9 name, remote, branch; sc6 version chooser, no-git, first-version messages; sc5 link-list item, id, title, status; sc4 unreadable message; sc8 empty message. The link list is on sc5, not sc4: I put its IDs under sc5 |
| 10 | F12 | Done | The Ton section now says the rule concerns the interface text, not the descriptions, and names the three texts left outside it while questions are open (remote and branch, author, English status words: `experience#q22`, `cap-historique#q2`, `design#q9`). The brief says `experience#q9`; that question was dropped long ago, the status words are `design#q9` |
| 11 | F13 | Done | sc7 role and the frise behaviour: each entry shows its origin artefact in a tag (`req-026`); cp7 has the tag; test ID `decision-log-entry-origin-artifact` |
| 12 | F17 | Done | Computed values `ink`/`navy-tint` 8,2:1, `red`/`red-tint` 5,3:1, `ink`/`sun-tint` 9,3:1 tagged `[hypothèse]`; « jamais `ink-muted` sur `navy-tint` (4,2:1) » in the Jamais pour of `ink-muted` and in the contrast lines. I did not recompute them |
| 13 | F19 | Done | Thousands grouped by a no-break space (`12 480`) added to « À faire, à éviter » and cp15, with `experience#q20` cited for the date format |
| 14 | F20 | Done, no change | `company_knowledge.py get 7-securite#7-5-securite-frontend-typescript --pin 43cd2ce --no-text` returns `version: 43cd2ce`, `changed: false`: the pin is right |
| 15 | F21 | Done | I judged the experience right: the journeys now say the vault opens on the overview with the list below (jrn-007 s2, jrn-009 s1, jrn-010 s2); sc2 and sc3 carry the three journeys |
| 16 | F24 | Done | « parcours au clavier » became « navigation au clavier » in `experience#q23` (`entries.py correct`) |
| 17 | 06c | Done | « Aucun artefact ne correspond à » + title for `req-016#ac2` (tone row and st7); `req-026#ac3` now reads `answered`, `dropped`, `moved` (`req-026#ac3`, `ac6`) in the frise; `jrn-007`'s failure path for a missing artefact was also worded on a typed address and was fixed (`jrn-007` s3) |

Not done, as the brief says: finding 15 (`design#q7` waits for the product owner), finding 16 (inherited values kept for reading), finding 14 (tooling).

## Notes

1. **q15 was corrected, not answered.** Answering it would have closed the three other parts (no vault configured, history read failing, loading and read failure) that `req-030` does not cover; the correction narrows it and says `req-030` answers the overview part.
2. The `vault-home-count-tile` ID kept its name; its « Élément » is now « Tuile d'indicateur d'un groupe de statuts », because the tile counts a group, not a type.
3. `jrn-009#q1` (graph and a link to an absent ID) is left open although `req-023#ac4` now states a behaviour tagged `[hypothèse]`; the journey variant says so. Answering it was outside the brief.
4. `EXPERIENCE.md` carries `req-017#ac6` wording through « propriétés illisibles » because the word « frontmatter » is a method word the interface rule excludes.

## Cross-checks (`references/validate.md`)

| Cross-check | Result |
|---|---|
| Tokens cited in backticks in the experience are defined in the design | Pass (`focus`, `navy`, `code`) |
| Component names identical in both documents | Pass: 16 design rows `cp1` to `cp16` and the secondary button and indicator tile (listed as taken from the system) against the 17 names of « Comportement des composants »; new names Sélecteur de vault, Navigation du vault, Ligne de lien, Choix de deux versions, Aperçu du vault, Chemin du fichier source appear in both |
| Every journey that is not retired lands on listed screens | Pass: jrn-007 sc1 to sc5, jrn-008 sc3 to sc7, jrn-009 sc1 to sc4 and sc8, jrn-010 sc1, sc2, sc9; sc2 now lists jrn-007, jrn-009 and jrn-010 |
| Every screen reached | sc10 still reached by no journey (`experience#q24`) |
| References resolve | Pass (`check.py` finds no unresolved `design#`, `experience#`, `req-` reference; the first run flagged `experience#q26` and `q27` before they were created, fixed by creating them) |

## `check.py` and `links.py testids` outputs

```
check.py --paths DESIGN.md EXPERIENCE.md jrn-007 jrn-008 jrn-009 jrn-010
{"findings": [], "counts": {"error": 0, "warning": 0, "info": 0}, "checked": 6}

check.py (whole vault, 87 files)
{"findings": [ARCHITECTURE.md size 360 lines (warning); jrn-005 lines 28, 51, 55 « assistant » (3 warnings)],
 "counts": {"error": 0, "warning": 4, "info": 0}, "checked": 87}

links.py testids
65 identifiers, "problems": []
(sc1 3, sc2 6, sc3 7, sc4 8, sc5 11, sc6 12, sc7 9, sc8 3, sc9 6)
```

## Feedback

- 2026-10-20 · - · method — An answer closes a whole question, so a question that a new requirement answers only in part (`experience#q15`) cannot be answered without losing its remaining parts; I used `entries.py correct` instead — `experience#q15`, `entries.py --help` — allow a partial answer, or have the skill split a question before answering.
- 2026-10-20 · - · method — `req-017#ac6` and the other criteria contain method words (« frontmatter ») that the experience's own rule forbids in the interface, so the experience has to rephrase a criterion's wording to get an interface sentence — `product-knowledge/EXPERIENCE.md` (tone table), `req-017` — let a requirement say « le système dit que… » without quoting the exact words when the words are the interface's.
- 2026-10-20 · ? · method — The brief cited `experience#q9` for the English status words, but `experience#q9` was dropped in the rewrite; the question that holds that subject is `design#q9` and `experience#q22` — `product-delivery/history/experience.md` — a coordinator brief should be checked against the open question list before it is sent; `links.py overview` could list open questions by artefact.
- 2026-10-20 · - · method — Each pass through `agf-capability` that changes a criterion silently breaks the citations of the experience and the journeys; this run had to find them by reading — `req-016#ac2`, `req-026#ac3` cited in `EXPERIENCE.md` and `jrn-007` — add to `links.py` a command that lists the artefacts citing `req-nnn#acN` (`links.py incoming` does not read `#ac` citations in text).
- 2026-10-20 · + · method — `company_knowledge.py get <id> --pin <hash> --no-text` checks a pin in one call and returns `changed: false`; the review's worry about an unverifiable hash is settled by it — `uv run agf-method/scripts/company_knowledge.py get 7-securite#7-5-securite-frontend-typescript --pin 43cd2ce --no-text` — keep, and say in the experience checklist that this is how a pin is verified.
