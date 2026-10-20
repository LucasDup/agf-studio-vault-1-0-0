# Report 07 · Journeys, design and experience of agf-studio (agf-ux, headless)

Run on 2026-10-20 in the vault `bmad-ihm-vault`. No commit, no `agf-git`, no file outside the task touched. Session log `2026-10-20-ux-agf-studio` closed with `captured`; outcome event logged with `logs.py event` (`finished`).

## Headless result

Written against `agf-method/schemas/headless-result.json` (read first; not run through a validator). The `manual_gates` entries carry a `[<artefact>]` prefix that is mine; the text after it is the `to_confirm` line verbatim. The four journeys return the same four lines, given once under `[jrn-007 to jrn-010]`.

```json
{
  "status": "partial",
  "intent": "update",
  "artefacts": [
    {"id": "jrn-001", "path": "product-knowledge/journeys/jrn-001-preparer-la-preuve-d-un-controle-en-exportant-l-archive.md", "action": "updated"},
    {"id": "jrn-002", "path": "product-knowledge/journeys/jrn-002-valider-un-artefact-sans-ouvrir-de-terminal.md", "action": "updated"},
    {"id": "jrn-003", "path": "product-knowledge/journeys/jrn-003-se-voir-refuser-l-approbation-d-un-artefact-dont-on.md", "action": "updated"},
    {"id": "jrn-004", "path": "product-knowledge/journeys/jrn-004-retrouver-la-preuve-d-un-projet-dont-le-depot-git-n.md", "action": "updated"},
    {"id": "jrn-005", "path": "product-knowledge/journeys/jrn-005-raccorder-un-nouveau-projet-a-la-plateforme.md", "action": "updated"},
    {"id": "jrn-006", "path": "product-knowledge/journeys/jrn-006-demander-la-modification-d-un-artefact-deja-termine.md", "action": "updated"},
    {"id": "jrn-007", "path": "product-knowledge/journeys/jrn-007-lire-une-feature-avec-ses-requirements-et-ses-stories.md", "action": "created"},
    {"id": "jrn-008", "path": "product-knowledge/journeys/jrn-008-comprendre-un-requirement-par-ses-liens-son-historique.md", "action": "created"},
    {"id": "jrn-009", "path": "product-knowledge/journeys/jrn-009-voir-ce-qui-existe-ce-qui-est-en-cours-et-ce-qui-est.md", "action": "created"},
    {"id": "jrn-010", "path": "product-knowledge/journeys/jrn-010-voir-quels-repositories-sont-lies-au-vault.md", "action": "created"},
    {"id": "design", "path": "product-knowledge/DESIGN.md", "action": "updated"},
    {"id": "experience", "path": "product-knowledge/EXPERIENCE.md", "action": "updated"}
  ],
  "decisions": [
    "design#d1 [déclaré]: the Agentic Factory design system replaces the company design system as an exception (decision of the product owner, cadrage decision 8); answers design#q1",
    "experience#d1: the experience is rewritten for agf-studio on 2026-10-20 (request of the rewrite, [déclaré])",
    "jrn-001 to jrn-006 retired, gate line confirmed verbatim by « coordinateur » (the script wrote no decision)",
    "design#q1 answered by design#d1; design#q2 to q6 and experience#q1 to q13 dropped, each with a reason"
  ],
  "assumptions": [
    "[hypothèse] status badges: the 14 method statuses fall into six neutral families (À venir, Prêt, Actif, Bloqué, Terminé, Retiré); only blocked takes red; the badge text is the status value as the method writes it (design cp1, design#q9, design#q10)",
    "[hypothèse] tag of a frontmatter field is radius-sm, one tag per link ID (design cp2, design#q8)",
    "[hypothèse] graph: nodes without a colour per type, all links solid with an arrow; the node of the artefact read is on sun-tint (design cp5, design#q11, design#q12)",
    "[hypothèse] inline diff: added on navy-tint, removed struck through in ink-muted on surface, no + or - at line start because req-025#ac2 forbids it (design cp6, design#q13)",
    "[hypothèse] a navigation of the vault present on every screen of an open vault; the list of artefacts sits under the overview on the vault home (experience sc2, sc3, experience#q14)",
    "[hypothèse] desktop browser; dates shown as JJ/MM/AAAA; loading shows « Chargement… » (experience Fondations, st1, st4, st6)",
    "[hypothèse] the links lists of the side panel are the text version of the local graph (experience Accessibilité, experience#q23)",
    "[hypothèse] the protagonists' situations (before a progress meeting, taking over a requirement, at the start of a work week, checking the repositories) are inferred from the framing note, not stated by it"
  ],
  "open_questions": [
    "jrn-007#q1 (business analyst): does a line of the incoming-links list open the artefact in one gesture",
    "jrn-008#q1 (business analyst): can the decision log be limited to one artefact",
    "jrn-009#q1 (business analyst): what the global graph shows for a link to an ID absent from the vault",
    "design#q7 (product owner): review date of the exception",
    "design#q8 (UX Designer): tag shape, radius-sm or radius-full",
    "design#q9 (UX Designer): badge text, method status value or French word",
    "design#q10 (UX Designer): do the six families distinguish enough; in-progress and photon; rank of promoted",
    "design#q11 (UX Designer): colour or mark per artefact type; icons",
    "design#q12 (UX Designer): graph link semantics, node states, size of the global graph",
    "design#q13 (UX Designer): inline diff, judged colours or neutral marks; word or line grain",
    "design#q14 (UX Designer): markdown elements the design system does not style",
    "design#q15 (UX Designer): fields, selects, tooltips, tabs, pagination, dialogs, toasts, shadow of overlays",
    "design#q16 (UX Designer): width and collapse of the side panel",
    "design#q17 (UX Designer): logo, lockup, display style, illustrations, dark mode",
    "design#q18 (Architect): font files and licences of Bricolage Grotesque and Hanken Grotesk",
    "design#q19 (Architect): keep Angular Material or build on the design system classes; who writes tokens.css",
    "experience#q14 (UX Designer): navigation between the screens of a vault; one configured vault",
    "experience#q15 (business analyst): behaviours without a requirement (overview, no vault configured, unreadable history, loading and read failure)",
    "experience#q16 (UX Designer): grouping, order and search of the artefact list",
    "experience#q17 (product owner): which statuses count as in progress and planned in the overview",
    "experience#q18 (UX Designer): how two versions are chosen in the history; default pair",
    "experience#q19 (UX Designer): grouping, successor links, entry kinds and date precision of the timeline",
    "experience#q20 (UX Designer): date format, JJ/MM/AAAA or AAAA-MM-JJ",
    "experience#q21 (UX Designer): does any screen have a primary action (sun button)",
    "experience#q22 (UX Designer): git words the interface rule excludes but req-027 needs (remote, branch), author, English status values",
    "experience#q23 (UX Designer): text alternative of the local and global graphs",
    "experience#q24 (UX Designer): where and how the super agent chat opens; sc10 has no journey, no state, no test ID",
    "experience#q25 (product owner): supported browsers, minimum width, what is shown below it"
  ],
  "manual_gates": [
    "[design] The interface system the product builds on is named (a company design system pinned as `ck:<id>` and its version, a library, or none), and the design states only what differs from it.",
    "[design] Every token the design or the experience cites is defined in a token table, with a value or as inherited from the interface system.",
    "[design] Every colour pair that carries text states its contrast target.",
    "[design] No blocking open question remains.",
    "[experience] The form factor and the interface system are stated, and every company standard that binds the front end is pinned as `ck:<id>` and its version, or recorded as « non documenté ».",
    "[experience] Every screen of the information architecture is reached from somewhere, and every journey that is not `retired` lands on screens it lists.",
    "[experience] Every screen lists the states it can show (empty, loading, error, no access, and the others that apply), each with its treatment.",
    "[experience] Every component named has a behaviour rule here and a visual spec in the design, or is taken from the interface system unchanged.",
    "[experience] The accessibility floor names its target level and the behaviours that meet it.",
    "[experience] No blocking open question remains.",
    "[jrn-007 to jrn-010] Every step has an id (`s1`, `s2`, ...), a user action, a visible result and at least one requirement or capability it relies on in the body, unless the step is marked as outside the product.",
    "[jrn-007 to jrn-010] Every requirement or capability cited by a step exists and is not `retired`.",
    "[jrn-007 to jrn-010] The journey has a climax beat and at least one failure or alternative path, or says in one line why none applies.",
    "[jrn-007 to jrn-010] Every capability in `capabilities` exists and is not `retired`."
  ],
  "blockers": []
}
```

`partial`: the four journeys, the design and the experience are born `draft`; becoming `active` is a manual gate (14 lines above). The `[script]` line passed for both documents; no script check failed. None of the 28 open questions is blocking.

## Retired journeys

`transition.py set <jrn> retired --check-only` returned the same single `to_confirm` line for each of jrn-001 to jrn-006 (« No other artefact still relies on the journey as the reference for a requirement, or the reason is recorded in the journey. »). Each was then run with `--confirm -`, that line verbatim, `"by": "coordinateur"`; all six returned `written: true`, `to_confirm: []`. The script wrote no decision in them.

## New journeys

| ID | Title | Protagonist | Capabilities | Climax | Failure and alternative paths |
|---|---|---|---|---|---|
| jrn-007 | Lire une feature avec ses requirements et ses stories | Product owner | cap-acces, cap-administration, cap-consultation, cap-navigation | s6, incoming links of the feature | vault does not open (s2), empty vault (s2), artefact not found (s3), no incoming link (s6), link to an absent ID (s6) |
| jrn-008 | Comprendre un requirement par ses liens, son historique et ses décisions | Business analyst | cap-consultation, cap-navigation, cap-historique | s7, decision log | link to an absent ID (s3), no incoming link (s4), **artefact with no history (s5)**, identical versions (s6), empty decision log (s7) |
| jrn-009 | Voir ce qui existe, ce qui est en cours et ce qui est prévu | Product owner | cap-acces, cap-consultation, cap-navigation, cap-administration | s2, overview (capability only) | vault does not open (s1), empty vault (s1), vault without links (s5), link to an absent ID (s4, `jrn-009#q1`) |
| jrn-010 | Voir quels repositories sont liés au vault | Product owner | cap-acces, cap-administration | s3, linked repositories | vault does not open (s2), no linked repository (s3), repository declared later (s3) |

All steps cite a requirement or a capability; `jrn-009#s2` cites `cap-navigation` alone, because no requirement writes the overview (finding below). Every cited requirement is `proposed`, none is `retired`. The three failure paths asked for are covered: a vault that does not open (jrn-007, jrn-009, jrn-010), a broken link (jrn-007, jrn-008, jrn-009), an artefact with no history (jrn-008). Protagonists are roles; the situations are `[hypothèse]` and tagged as such, the goals `[déclaré]` from the framing note.

## Design

- **Socle:** the Agentic Factory design system, cited `[document]` from `inbox/design-system-agentic-factory.md`; exception to `ck:6-developpement-frontend-angular` · `7599d1c` (read through `company_knowledge.py search` and `get --pin 7599d1c --no-text`: `changed: false`). A search for « accessibilité » returned nothing.
- **Tokens:** 12 colour tokens with value, usage and « Jamais pour » (`background`, `surface`, `ink`, `ink-muted`, `line`, `line-strong`, `navy`, `navy-tint`, `red`, `red-tint`, `sun`, `sun-tint`), 7 contrast lines, 9 type styles, 5 spacing steps, 3 border widths, 4 radii. No product-specific token was invented. The rule « never yellow for a status » is in the colours text, in the `sun` and `sun-tint` rows and in « À faire, à éviter ».
- **Components:** 10 rows `cp1` to `cp10` (Pastille de statut, Tag de frontmatter, Ligne d'artefact, Panneau latéral, Nœud et lien du graphe, Diff en ligne, Frise des modifications et des décisions, Message d'état, Rendu du markdown, Ligne de repository lié); taken unchanged: secondary button, indicator tile (KpiTile), icons; not used: ArchNode, StreamRow, ChartStyle.
- **Decision:** `design#d1` records the exception, text « décision du product owner, [déclaré] », `by` « exécution headless », and answers `design#q1` (`entries.py answer design q1 --decision design#d1`; the question moved to `product-delivery/history/design.md`). No « À revoir le » date exists in any source, so none was written; `design#q7` asks for it.
- **Old questions:** q2 to q6 dropped with a reason each (tokens of the inherited code; they are no longer the design).
- The old rows cp1 to cp28 were not carried over and the numbering restarts at cp1; `design#d1` says so (see feedback on the « never renumber » rule).

## Status mapping chosen for the badges (`[hypothèse]`, design cp1)

The method's statuses are lifecycle states. The design system's `status-*` colours are roadmap health, so they are not used, except blocked, which means the same thing (« needs a decision »). The badge writes the status value as the method writes it; colour and mark come from the family. Not recorded as a decision: it is my inference (headless rule), with `design#q9` (text) and `design#q10` (families) open.

| Family | Method statuses | Ground | Text | Mark |
|---|---|---|---|---|
| À venir | draft, new, proposed, parked, not-measurable | `background`, `line` ring | `ink-muted` | hollow ring `line-strong` |
| Prêt | validated, ready | `surface` | `ink` | filled dot `navy` |
| Actif | exploring, in-progress, active | `navy-tint` | `ink` | filled dot `navy` |
| Bloqué | blocked | `red-tint` | `red` | ✕ in `red` |
| Terminé | done | `surface` | `ink` | ✓ in `ink` |
| Retiré | retired, dropped | `surface` | `ink-muted` | filled dot `line-strong` |

Not ranked: `promoted`, which the method's glossary lists as a computed opportunity status but `resolve.py` does not list (`design#q10`). The design system says « the same six states everywhere » and names five; I mapped to my six families, not to its five.

## Experience

- **Screens:** sc1 Choix du vault, sc2 Accueil du vault (overview), sc3 Liste des artefacts, sc4 Page d'un artefact, sc5 Panneau latéral d'un artefact, sc6 Historique d'un artefact (readable diff), sc7 Journal des décisions, sc8 Graphe global, sc9 Repositories liés, sc10 Discussion avec le super agent (later). 19 states `st1` to `st19`, 43 test IDs checked by `links.py testids` (`problems: []`).
- **Foundations:** web application (`[document]`), desktop browser (`[hypothèse]`, `experience#q25`), interface in French; standards `ck:6-developpement-frontend-angular` · `7599d1c` and `ck:7-securite#7-5-securite-frontend-typescript` · `43cd2ce` (both pins verified; the second read in full: its XSS rule binds the markdown rendering). Accessibility and RGAA: non documenté dans les contraintes d'entreprise.
- **Wording:** no git or markdown words, summaries before detail, every item shows its source, taken from `inbox/prd-suggestion.md` section 7 and cited as a draft written for another kit.
- **Accessibility:** target level not named (`cap-nfr#q4` is open); the rules that are written are behaviours (keyboard, visible focus, no status by colour alone, text version of the graph, announced diff passages).
- **Decision:** `experience#d1` (rewrite). **Old questions:** q1 to q13 dropped with a reason each; q3 points to `cap-nfr#q4`.
- Same numbering note as the design: sc, st and the test IDs restart.

## Cross-checks (`references/validate.md`) and review lenses

Run one lens after the other: journey checklist (4 journeys), design checklist, experience checklist, then the three cross-checks.

| Cross-check | Result |
|---|---|
| Tokens cited in backticks in the experience (`focus`, `navy`, `code`) are defined in the design | Pass |
| Component names identical in both documents | Pass: the 10 rows `cp1` to `cp10` appear under the same names in « Comportement des composants »; secondary button and indicator tile are listed as taken from the system |
| Every journey that is not `retired` lands on listed screens | Pass: jrn-007 on sc1 to sc5, jrn-008 on sc3 to sc7, jrn-009 on sc1 to sc4 and sc8, jrn-010 on sc1, sc2, sc9 |
| Every screen is reached | **sc10 is reached by no journey**: left in place for `req-029`, recorded as `experience#q24` |
| Every `design#` and `experience#` reference exists | Pass (checked by hand: d1, cp1, cp6, q7 to q19, q14 to q25) |

Findings, with the document to change:

1. **medium** · `[state coverage]` experience: no « no access », « no network » or « stale data » state; `st14` and `st19` are marked « non décrit par les sources ». Fix: `agf-capability` writes the requirements (`experience#q15`); access depends on `cap-acces#q4`.
2. **medium** · `[requirement coverage]` jrn-009#s2 and experience Tuile d'indicateur: the overview has no requirement, though `cap-navigation` includes it in its boundary. Fix: `agf-capability` writes it; the experience and the journey are not changed.
3. **medium** · `[screen closure]` experience sc10, see above.
4. **medium** · `[company standard followed]` design: the exception has no « À revoir le » date; fix: answer `design#q7`.
5. **medium** · `[accessibility floor]` experience: the draft to active gate asks for a named level and none exists; fix: answer `cap-nfr#q4`, then record the level.
6. **low** · `[elicited, not imposed]` design cp1 to cp10 and experience IA carry many `[hypothèse]` values; each has an open question, none is a decision.
7. **low** · `[look only]` design « À faire, à éviter » holds a line about French number format (a wording rule); kept because the design system puts it in its Locale section; the experience could carry it once `experience#q20` is answered.
8. **low** · `[test IDs]` experience: the loading and read-failure messages (`st1`, `st4`, `st6`, `st19`) have no test ID; add them when a test reads them.
9. **low** · `[conflict between sources]` `req-025#ac2` forbids a `+` or `-` at line start in the diff, while the coordinator's analysis asks for markers so that the diff does not depend on colour; I used strike-through on removed passages, hidden text for the screen reader (`design#q13`).

## `check.py` output

```
check.py --paths <the 6 files written: DESIGN.md, EXPERIENCE.md, jrn-007 to jrn-010>
{"findings": [], "counts": {"error": 0, "warning": 0, "info": 0}, "checked": 6}
```

Whole vault (`check.py`, 86 files): 0 errors, 4 warnings, none in a file of this task: `ARCHITECTURE.md` size (360 lines) and three « assistant » in `jrn-005` (retired). The 13 warnings before this run are down to 4, because the « assistant » of DESIGN.md and EXPERIENCE.md are gone.

First runs, fixed before the final one: `EXPERIENCE.md` had 2 errors (`link-unresolved` on the example ID `ftr-999`, lines 51 and 52) and 4 warnings (glossary words « journal d'audit », « patch », « assistant », « chatbot » written in the « À ne pas écrire » column). I reworded the cells so they no longer write the forbidden words.

## Things you should know

- `design#q6`'s drop reason ends with a clause I cannot source (« la cible tactile n'est pas un sujet d'un outil de poste de travail »). It is in the history now and `entries.py correct` does not reach it. It should be read as my inference.
- I used `<<'EOF'` here-documents (and `<<<` for short JSON) to feed standard input, because the skill forbids pipes and an apostrophe breaks a quoted shell argument. The skill does not name this form.
- The rows `cp1` to `cp28`, `sc1` to `sc17`, `st1` to `st42` and the old test IDs are gone. I judged no ticket cites them (features and stories are `dropped`); I did not search the vault for a citation.
- The cadrage never says that agf-studio runs on a desktop browser; the brief says it. It is `[hypothèse]` in the document.
- Nothing is committed.

## Feedback

- 2026-10-20 · - · method — `entries.py` lays out `## Décisions` after `## Questions ouvertes` when the section does not exist yet, against the template order (Décisions, then Questions ouvertes) — `product-knowledge/DESIGN.md` (Questions line 158, Décisions line 213) — insert a missing section before « Questions ouvertes ».
- 2026-10-20 · - · method — A dropped question's reason cannot be corrected: `entries.py correct` only works on one's own entry in a `draft` artefact, and the dropped entry has already gone to the history — `product-delivery/history/design.md` (design#q6) — let `correct` reach the history entry of a question dropped in the same session, or print the reason for confirmation before writing.
- 2026-10-20 · ? · method — The method says an ID never changes and is never renumbered, but a full rewrite of the design or the experience for a new product direction has no rule: I restarted `cp`, `sc`, `st` and said so in a decision — `design#d1`, `experience#d1` — say in the skill whether a rewrite restarts the numbering or continues it.
- 2026-10-20 · ? · method — Three sources disagree on the words of a status badge: the method's glossary keeps statuses in English (`in-progress`), the product glossary gives `active` and `in-progress` as examples, the design system wants a French word always written; there is no rule for a UI — `design#q9`, `agf-method/glossary.md` (Statuts), `inbox/design-system-agentic-factory.md` (StatusBadge) — give each status a French display label in its `artefact.toml`, or write in the glossary that a UI shows the raw value.
- 2026-10-20 · ? · method — `check.py` reads an example ID written in prose as a link and reports `link-unresolved` as an error (`ftr-999`), so an example of a broken link cannot be written in an experience — `product-knowledge/EXPERIENCE.md` (first run, lines 51 and 52) — accept a marker for an example ID, or document that examples avoid the ID form.
- 2026-10-20 · - · method — The overview of the vault (what exists, in progress, planned) is in `cap-navigation`'s boundary but no requirement writes it, and `jrn-009#s2`, the climax of the journey, rests on the capability alone — `product-knowledge/journeys/jrn-009-voir-ce-qui-existe-ce-qui-est-en-cours-et-ce-qui-est.md`, `experience#q15` — `agf-capability` writes the requirement before the journey becomes `active`.
- 2026-10-20 · - · factory — The design system names « six states » for the badge and lists five (`--not-started`, `--on-track`, `--at-risk`, `--blocked`, `--done`), and its code draws the ring of `--not-started` with `box-shadow` against the principle « borders, not shadows » — `inbox/design-system-agentic-factory.md` (StatusBadge, bundle.css) — fix the count and draw the ring with a border.
- 2026-10-20 · ? · method — `req-025#ac2` (no `+` or `-` at the start of a diff line) and the colour-blind guidance of the design system pull in different directions for the inline diff; the design settles it with strike-through and hidden text, a choice that belongs to the requirement's owner — `design#q13`, `product-knowledge/capabilities/cap-historique/req-025-montrer-le-diff-en-ligne-entre-deux-versions-d-un-artefact.md` — `agf-capability` confirms that marks other than `+` and `-` are allowed.
- 2026-10-20 · + · method — `transition.py set <jrn> retired --check-only` then `--confirm -` worked six times in a row with the same single line, and `links.py testids` returned the 43 test IDs with `problems: []` — `transition.py` (jrn-001 to jrn-006), `links.py testids` — keep these shapes stable.
- 2026-10-20 · ? · tooling — The skill forbids pipes and `cat` but is silent on here-documents, which this run needed for any text with an apostrophe; a quoted argument breaks on `'` — `.github/skills/agf-ux/SKILL.md` (Conventions) — allow `<<'EOF'` for `--input -` in the skill's conventions.
