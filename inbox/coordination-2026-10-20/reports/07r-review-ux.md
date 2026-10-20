# Review 07r · Design, experience and journeys jrn-007 to jrn-010 of agf-studio

Reviewed: `product-knowledge/DESIGN.md` (219 lines), `product-knowledge/EXPERIENCE.md` (223 lines), `product-knowledge/journeys/jrn-007` to `jrn-010`, against `inbox/design-system-agentic-factory.md`, the analysis `07a`, the PRD, the glossary, the cadrage, the capabilities, the requirements, `inbox/prd-suggestion.md` section 7 and the three UX checklists. Nothing was changed. Line numbers are those of the file named.

Format: `[dimension] severity · title (location) — note. Correction: …` (severities: critique, élevée, moyenne, faible; per `agf-method/findings.md`).

## Verdict: accept with corrections

The design is faithful to the design system: every token value, type style, radius, spacing step and contrast ratio it cites matches the copy (table below, no mismatch), and everything it adds is mostly tagged `[hypothèse]` or an open question. There is no shadow, no yellow status and no emoji, and the status mapping uses red only for `blocked` inside cp1. `design#q1` is `answered` (in `product-delivery/history/design.md:11`) and `design#d1` names the product owner as the decider with `[déclaré]`. The experience is rich (10 screens, 19 states, 43 test IDs, 19 honest open questions), and the journeys cite only requirements that exist.

No critical finding. The corrections concern three things: (1) the requirement `req-030` (overview) now exists and the experience and journey 009 do not know it; (2) a few places where the three documents contradict each other or `req-019`; (3) the component rows that a builder cannot build from, and the invented status families that the design system forbids.

## Findings

### Élevée

1. **[consistency] élevée · `req-019#ac1` (source path in the list) is missing from the design, the experience and the test IDs** (`EXPERIENCE.md:28`, `:68`, `:111-116`; `DESIGN.md:118`)
   - `req-019#ac1` says the list row shows the path of the source file. sc3 « Liste des artefacts » is described as « Parcourir les artefacts par type, titre et statut » only; the « Ligne d'artefact » behaviour (line 68) and cp3 (type, title, ID, pastille) do not show a path; no test ID `artifact-list-row-source-path` exists (lines 111-116). Only sc4 shows it (`artifact-page-source-path`, line 121).
   - It is also the rule « chaque élément montre sa source » that the experience adopts (line 45): the list row is where it matters most.
   - Correction: add the path to cp3 (`code`, `ink-muted`), to the sc3 role, to the row behaviour and to the test IDs.

### Moyenne

2. **[consistency] moyenne · `req-030` now exists; the experience and journey 009 still say the overview has no requirement** (`EXPERIENCE.md:69`, `:180` (q15), `:188` (q17); `jrn-009…md:27`, `:36`)
   - `product-knowledge/capabilities/cap-consultation/req-030-voir-l-apercu-d-un-vault.md` (proposed, written after this UX run) gives the counts « par type et par statut, regroupés en « en cours », « prévu » et « en vigueur » » and lets the user list the artefacts of a chosen status. The experience's tile « un type par tuile » (line 69) shows no status and no grouping; q15 and q17 are answered by it in part; jrn-009 s2 cites `cap-navigation` and says « Aucun requirement n'écrit encore cet aperçu » (line 36); `links.py overview` now counts 16 `proposed` requirements.
   - Correction: re-run the UX pass: cite `req-030` in sc2, in the tile behaviour and in jrn-009 s2; answer q15 for the overview and q17 with the three groups; add the groups and the « liste du statut choisi » to the design (a tile per group, a filter control that q15 leaves undefined).

3. **[coverage] moyenne · sc2 promises counts « par type et par statut » but the only component counts types** (`EXPERIENCE.md:27`, `:69`; `DESIGN.md:110`; `jrn-009…md:27`)
   - The tuile d'indicateur is « un type par tuile, avec son compte ». The statuses are counted nowhere on the screen: the key moment of jrn-009 (« par type et par statut ») is not offered by sc2.
   - Correction: define the tile for a group (« en cours », « prévu », « en vigueur ») or a table of type × status; say it in the design (KpiTile reused) and in the test IDs (`vault-home-count-tile` has no status variant).

4. **[journey] moyenne · jrn-008's climax asks for what no screen offers** (`jrn-008…md:37-38`, `:20`; `EXPERIENCE.md:31-32`, `:38`)
   - « le business analyst lit, à côté du diff de s6, ce qui a été décidé » : sc6 replaces sc4 and sc7 is a separate screen reached from the navigation; nothing is « à côté du diff ». And the Objectif promises « les décisions qui le concernent », while sc7 lists every entry of `product-delivery/history/` of the vault with no filter (q1 of the journey says it, but the climax is written as if it worked).
   - Correction: write the climax as two screens (« passe de l'historique au journal »), and either word the success « trouve, dans le journal, les entrées du requirement » with the effort named, or open the filter as a question for the UX Designer too (the experience has no question about it).

5. **[consistency] moyenne · A frontmatter tag: link (design) or not (experience)** (`DESIGN.md:117` against `EXPERIENCE.md:67`, `jrn-007…md:47`, `:51`)
   - cp2 gives the tag « focus au clavier … si le tag est un lien vers l'artefact »; the experience says « un tag ne s'ouvre pas tant que `jrn-007#q1` est ouvert ». But `jrn-007#q1` asks whether a line of the *incoming-links list* opens, not a tag, so the reference does not hold.
   - Correction: one question (does a tag of a link field open the artefact?) with the right owner, referenced from both documents; fix the reference.

6. **[design] moyenne · Six status families are an invention the design system forbids, and the table is not tagged** (`DESIGN.md:131-138`; DS `Composant StatusBadge`)
   - The design system says « Don't invent extra states or colors » and « Use the same six states everywhere ». The table adds « Prêt », « Actif » and « Retiré » and rows 14 method statuses; only the paragraph above (line 128) and the bullets (lines 141-142) say `[hypothèse]`, and q10 names the origin (« analyse de la coordination »). The table itself, which a builder reads, carries no tag, and neither does the design system's rule it breaks.
   - The mapping is coherent in itself: `draft/new/proposed/parked/not-measurable` hollow; `validated/ready` and `exploring/in-progress/active` navy dot; `blocked` red; `done` ✓; `retired/dropped` grey; the red is only for `blocked`; the same word has the same pastille for every type (`req-017#ac3`, whose own example must change, see the `06r` review).
   - Correction: tag the table `[hypothèse]`, quote the rule it departs from, and ask for the exception in q10 (« le design system interdit d'inventer des états »). Also two visually close families (« Prêt » / « Terminé », both `surface`, `ink`) rely on the mark alone (`navy` dot against ✓ in `ink`): say it is the only difference, as line 142 does.

7. **[design] moyenne · `red` is used for a missing link, which the design system and the brief do not allow** (`DESIGN.md:37-38`, `:117`, `:120`, `:150`; DS `Color`)
   - The design system gives `red` to « Blocked status, bad deltas ». The design adds « un lien introuvable » (cp2, cp5, the À faire row) without a tag. A broken link is a data problem, not a blocked status; it makes `red` carry two meanings, against the principle « chaque couleur a un seul rôle » that the design itself quotes (line 16).
   - Correction: tag it `[hypothèse]` and ask in a question, or use a neutral treatment (`line-strong` dashed ring and the word « introuvable », as the DS gives dashed to external/missing).

8. **[builder] moyenne · Components cannot be built from rows without spacing, text colour or states** (`DESIGN.md:116-125`)
   - A builder needs ground, text, border, radius, spacing and states. Missing: cp3 (padding, text colour of type and ID), cp7 (spacing of the line and of the point), cp8 (text colour, spacing), cp9 (spacing between blocks, only a « colonne de lecture »), cp10 (padding, text colour), cp4 (only « ouvert »), cp1 (single state). None of these is an open question, and `design#q14` and `design#q15` only cover some of them.
   - Correction: fill the spacing (`space-sm` / `space-md`) and text colours, or open a question per missing token.

9. **[builder] moyenne · Screens use parts that have no component** (`EXPERIENCE.md:26`, `:30`, `:37`, `:31`; `DESIGN.md:110-125`)
   - No row exists for: the vault picker (sc1 list and its item), the vault navigation (« présente sur tous ses écrans », q14), the line of the link list in sc5 (cp4 « porte la liste des liens » only), the « Fichier source : » line, the choice of two versions in sc6 (gesture undefined, q18). `cp8` allows « vide, introuvable, erreur » but the experience's st1, st4 and st6 are « Chargement… » messages in a message component.
   - The checklist item « Component coverage: every component the experience names has a visual spec here, or is listed as taken from the system unchanged » holds for the names of the experience's table (names are identical: cp1 to cp10, bouton secondaire and tuile d'indicateur), but not for what the screens describe.
   - Correction: add rows (or questions) for the picker, the navigation, the link row, the version chooser and the loading state; add « chargement » to cp8.

10. **[states] moyenne · Several state gaps** (`EXPERIENCE.md:80-100`)
    - No state for: a vault without artefact on sc7, sc8 (st5 covers sc2 and sc3 only; `req-023` has no empty case), a loading state for sc3 and sc5 to sc9 (only st1, st4, st6), a file whose frontmatter does not parse (sc4), a vault that is not in git (sc6; st14 « historique illisible » is the nearest), a single version (sc6), a very large graph (q12 in the design asks, no state here).
    - st17 and st19 correctly say « Non décrit par les sources », which is honest; but st2 « Aucun vault configuré » has no wording either, while the tone table has a row for every other message.
    - Correction: add the missing states, or one question for them (q15 names three of them).

11. **[test IDs] moyenne · Test IDs do not cover what the acceptance criteria assert** (`EXPERIENCE.md:102-148`)
    - `links.py testids` reports no problem (43 IDs, see the outputs), but: sc7 lacks the date, the text, the role and the state of an entry (`req-026#ac1`, `ac3` check them; only `decision-log-entry` and `decision-log-entry-replaces` exist); sc9 lacks the name, the remote and the branch (`req-027#ac1`); sc3 lacks the source path (finding 1); sc6 lacks the control that chooses two versions; sc4 lacks the statuses of linked tags and the link list rows (`artifact-links-outgoing` is a list without an item ID, so « chaque ligne montre l'ID, le titre et le statut » of `req-020#ac1` is not testable).
    - Correction: add `-item`, `-id`, `-title`, `-status` and the missing fields.

12. **[wording] moyenne · The screen descriptions themselves use the words the rule forbids** (`EXPERIENCE.md:29`, `:34`, `:59`, `:67`, `:72`; rule at `:45`)
    - « Aucun mot de git ni de markdown dans l'interface » : sc4 says « Lire le frontmatter en tags » and the component table says « aucune ligne `clé: valeur` ni `---` » (YAML words); sc9 says « remote » and « branch » (git words, left to q22); the tone row for sc6 says « Changements entre … » (good) but the title of sc6 and the name of its component are « diff en ligne », which the glossary defines as readable « sans connaître git » (fine); the pastille shows `in-progress` in English (q9).
    - The rule applies to the text the interface shows, not to the experience's own descriptions, so this is a reading problem: the descriptions are in the method's vocabulary. The three that reach the interface are the remote, the branch and the English status word, each already a question (q22, q9).
    - Correction: say in the rule that it concerns the interface text only, and add the English status words to the « À ne pas écrire » table if q9 is answered the other way.

13. **[acceptance] moyenne · sc7 shows no source for its entries** (`EXPERIENCE.md:32`, `:73`)
    - « chaque élément montre sa source » (line 45): an entry of the journal says « Origine : prd · replaced » in the history file, but the screen shows date, text, role and replaced decision only (`req-026`); the reader cannot tell which artefact the entry belongs to. The `06r` review raised it for `req-026`; the experience should ask it too.
    - Correction: add a question or an « artefact d'origine » tag cp2 on each entry.

### Faible

14. **[design] faible · `design#d1` records the decision of the product owner, but `Décidé par` says headless** (`DESIGN.md:216`, `:219`). The sentence « Décision du product owner, [déclaré] » is there (brief point met); the field `Décidé par : exécution headless` says another thing. The `entries.py decision` command may not take a decider: see the feedback bullet. Same in `experience#d1` (« Décision de la demande de réécriture »).
15. **[design] faible · The exception has no review date** (`DESIGN.md:161`, `:216`). The checklist asks « À revoir le » for an exception; `q7` asks for it, honestly. It must be answered before `active`.
16. **[design] faible · The design restates every inherited token with its value** (`DESIGN.md:27-40`, `:56-66`, `:74-80`, `:88-92`, `:99-104`). Checklist « Inherit, then differ ». The tables carry « héritée (#ffffff) » and the full style table; this duplicates the design system's copy and will drift when it changes (the copy is a snapshot of 2026-10-20). Keep the « Usage » and « Jamais pour » columns and drop the values, or accept the duplication for reading.
17. **[design] faible · Contrast targets stated as « visé » can be stated** (`DESIGN.md:46-49`). Computed from the copy's values: `ink` on `navy-tint` 8.2:1, `red` on `red-tint` 5.3:1, `ink` on `sun-tint` 9.3:1, and `ink-muted` on `navy-tint` 4.2:1 (below 4.5: not used, keep it so). The design gives « 4,5:1 visé, ratio non donné ». State the computed values `[hypothèse]` (derived), and add « `ink-muted` jamais sur `navy-tint` » to the « Jamais pour » of `ink-muted`.
18. **[design] faible · Look-only rule: behaviour and wording inside the design** (`DESIGN.md:116`, `:122`, `:125`, `:149`, `:157`). « Une pastille est toujours accompagnée de son mot », « mention de la décision qui la remplace », « lecture seule, sans action », « Écrire un format français » are behaviour or wording rules, which belong to the experience (which has them too: lines 66, 73, 76, 44). Keep one copy.
19. **[design] faible · fr-FR rules half applied** (`DESIGN.md:157`; `EXPERIENCE.md:59`, `:200`). Punctuation and the decimal comma are in; thousands grouping with a no-break space, `lang="fr"` (in the experience, line 12), units and the `JJ/MM/AAAA` date format are questioned (q20) or implied by an example tagged `[hypothèse]`. Add the thousands rule (counts of tiles can pass 1 000 in a large vault) and cite q20 in the design.
20. **[evidence] faible · A pin that cannot be verified** (`EXPERIENCE.md:18`). `ck:7-securite#7-5-securite-frontend-typescript` · `43cd2ce`: the section « 7.5 Sécurité Frontend TypeScript » exists in `agf-method/company-knowledge/enterprise-constraints-bpi/7-securite.md:161` and « Prévention XSS » at `:174`, but the hash `43cd2ce` appears nowhere in the vault except here (other sections of `ARCHITECTURE.md` use other hashes, for example `6e987c9`), so the pin cannot be checked. Check it with `agf-company-knowledge`.
21. **[journey] faible · The journeys open on the list, the experience on the overview** (`jrn-007…md:28`, `jrn-010…md:27`; `EXPERIENCE.md:37`). jrn-007 s2 and jrn-010 s2 say « La liste des artefacts … s'affiche » / « Le vault s'ouvre sur la liste de ses artefacts »; the experience says the vault opens on sc2 (overview), with the list below (`[hypothèse]`, line 28). Only jrn-009 s1 matches. The journeys name no screen at all (no `sc` ID), so « screens named identically » holds only through the words (« liste des artefacts », « page », « graphe local », « journal des décisions », « historique »), except « l'affichage des repositories » (jrn-010) against the screen « Repositories liés ».
22. **[journey] faible · jrn-010 is thin** (`jrn-010…md`, 39 lines). Three steps, the climax is the last step, no question; it still has a failure path (empty list, vault that does not open) and a repeat variant. Acceptable for a screen of one list. It could carry the open point about remotes with credentials (`06r`, finding 21).
23. **[journey] faible · The journeys cover the PRD's first-release scope, with two thin spots** (see the coverage table). The decision journal has no journey of its own (only s7 of jrn-008), and no journey reads a living document without ID (PRD, glossary), whereas `req-016#ac2` assumes an ID.
24. **[vocabulary] faible · Avoid words** (`EXPERIENCE.md:212`): « chatbot » not present; « assistant » not present in the six files (the warnings of the earlier whole-vault run on DESIGN and EXPERIENCE are gone); the grep hit on line 212 is « parcours au clavier » (q23: « traversal »), which is the avoid-list word « parcours » in an ordinary sense (the method avoids it for `journey`); use « navigation au clavier ».

## Checks

1. **Design.**
   - Tokens: all match (table below). The cp1 mapping: coherent, `red` only for `blocked` (but see finding 7 for the missing link), yellow never a status (`sun` and `sun-tint` have no status use: line 25, line 151), no shadow (lines 94, 152-153, and the DS's own inset ring replaced by a border: a good catch against `bundle.css`), no emoji (the ✓ and ✕ marks are the characters the design system prescribes).
   - Every component row: see findings 8 and 9. The first sentence of the section (lines 110-112) says what is taken unchanged and what is not used, which is what the checklist asks.
   - `design#q1`: `answered` in `product-delivery/history/design.md:11`; no blocking question remains in the vault (`links.py overview`: `blocking_questions: []`). `design#d1` says « Décision du product owner, [déclaré] », cites decision 8 of the cadrage and the abandoned alternatives; the date of review is `q7`.
2. **Experience.**
   - Screens reached by a journey: sc1 to sc9 are all in the « Journeys » column; sc10 is not, and says so with q24 (honest). Every screen has a state or a question; findings 10 and 11 list the holes.
   - Test IDs: consistent in form (`screen-element-…`), unique, none flagged by `links.py testids` (43, `problems: []`).
   - Accessibility floor: honest. « Niveau visé : non fixé », with `cap-nfr#q4` as the owner, and what is claimed (focus ring, no colour-only status, text version of the graph `[hypothèse]`, announcements of the diff) is each tagged or questioned.
   - fr-FR: dates questioned (q20), punctuation and decimals in the design, `lang="fr"` stated; see finding 19.
3. **Journeys.** Protagonists are roles (« Un product owner », « Un business analyst »). Every step cites an existing requirement: `req-015`, `016`, `017`, `018`, `019`, `020`, `021`, `022`, `023`, `024`, `025`, `026`, `027`, `028` (all `proposed`) or `cap-acces`, `cap-navigation` (`active` and `draft`, not `retired`). Each has a climax in bold and failure variants. Together they cover reading (007, 008), links (007, 008), history (008), overview (009), repositories (010), global graph (009), decision journal (008 s7). `req-029` (super agent) is for later and no journey reaches it.
4. **Consistency.**
   - Component names are identical in the design and the experience (Pastille de statut, Tag de frontmatter, Ligne d'artefact, Tuile d'indicateur, Panneau latéral, Nœud et lien du graphe, Diff en ligne, Frise des modifications et des décisions, Message d'état, Rendu du markdown, Ligne de repository lié).
   - Screens are not named in journeys (finding 21).
   - Nothing in the journeys that no screen offers, except the climax of jrn-008 (finding 4), the « variante » of jrn-007 s7 (a link opened from the list, `jrn-007#q1`), and the choice of two versions (q18).
5. **Vocabulary and people.** The glossary terms are used as written (« diff en ligne », « graphe local », « graphe global », « historique d'un artefact », « journal des décisions », « pastille de statut », « repository lié », « super agent » in « Discussion avec le super agent »). No « opportunité », « exigence », « capacité », « coffre », « référentiel produit », « fonctionnalité », « mode intégré », « assistant », « chatbot » in the six files (`grep -nEi` over the six files found only « parcours », finding 24). Roles are capitalised (UX Designer, Architect, PM); « product owner » and « business analyst » are lowercase (users). No person's name (`grep -rnE "<noms>"` over the six files: no hit).

## Token mismatches

No value of the design differs from the design system. Verified against the copy of `inbox/design-system-agentic-factory.md`:

| Group | Checked | Result |
|---|---|---|
| Color | `background` #ffffff, `surface` #f5f3ed, `ink` #4b3c3c, `ink-muted` #6e6a5f, `line` #e3dfd5, `line-strong` #8c857a, `navy` #1d418a, `navy-tint` #dfe4ef, `red` #af282c, `red-tint` #f4e1e1, `sun` #ffcd00, `sun-tint` #fff2bf | all identical |
| Contrast | `ink` 10,4 / 9,4 / 7,0; `ink-muted` 5,4 / 4,9; `navy` 9,7; `red` 6,6 | all identical to the copy |
| Type | `display` 48/1,05/700, `h1` 32/1,15/600, `h2` 22/1,25/600, `body` 16/1,5/400, `body-strong` 16/1,5/600, `small` 14/1,45/400, `label` 12/1,3/500 mono, `kpi-value` 40/1/500 mono, `code` 14/1,5/400 mono; families Bricolage Grotesque, Hanken Grotesk, JetBrains Mono | all identical; `slide-*` correctly excluded |
| Spacing | 4, 8, 16, 32, 64 | identical |
| Radius | 0, 4, 8, 999 | identical |
| Border width | `hairline` 1, `stroke` 1,5, `focus` 2 (navy, offset 2) | identical |
| Layout | `content-max-w` 1200, `grid-cols` 12, `gutter` 24 | identical, tagged `[hypothèse]` for the web page |
| Button | `.af-btn` 36 px, border `line-strong`, focus ring | identical |

Added or extended without the design system carrying it, with the tag status:

| Item | Where | Tagged? |
|---|---|---|
| Six status families and their colours | `DESIGN.md:131-138` | partly (line 128, 141-142), not the table; finding 6 |
| `navy` as a status dot | `:35`, `:134-135` | no |
| `red` for a missing link | `:37-38`, `:117`, `:120` | no; finding 7 |
| `sun-tint` for the artefact being read | `:40`, `:118`, `:120` | yes |
| `radius-sm` for tags | `:102`, `:106` | yes (q8) |
| `h1` for the title of an artefact page | `:59` | yes |
| `navy-tint` for an added passage, strike-through for a removed one | `:121` | yes (q13) |
| Padding `space-xs` of a pastille (the DS code uses 2/10/2/8 px) | `:116` | no (the DS usage table says « badge padding » `space-xs`) |

## Script outputs

`uv run agf-method/scripts/check.py --paths product-knowledge/DESIGN.md product-knowledge/EXPERIENCE.md product-knowledge/journeys/jrn-007-… jrn-008-… jrn-009-… jrn-010-…` (the six files):

```
{"findings": [], "counts": {"error": 0, "warning": 0, "info": 0}, "checked": 6}
```

`uv run agf-method/scripts/links.py testids` (43 identifiers, no problem; the first three and the last shown, the list is the table of `EXPERIENCE.md:104-148`):

```
{"testids": [
  {"screen": "sc1", "element": "Liste des vaults configurés", "testid": "vault-picker-list"},
  {"screen": "sc1", "element": "Un vault de la liste", "testid": "vault-picker-item"},
  {"screen": "sc1", "element": "Message d'un vault qui ne s'ouvre pas", "testid": "vault-picker-error-message"},
  … 39 more …,
  {"screen": "sc9", "element": "Message d'absence de repository", "testid": "linked-repositories-empty-message"}],
 "problems": []}
```

Count 43, `problems: []` (as printed by the script; the middle rows are not reproduced).

`uv run agf-method/scripts/links.py overview` (checked on the way): journeys `draft` 4 (jrn-007 to jrn-010) and `retired` 6 (jrn-001 to jrn-006); requirements `proposed` 16 (req-015 to req-030); `blocking_questions: []`.

## Feedback bullets

- 2026-10-20 · + · method — the headless `agf-ux` run copied every token value, type style, radius and spacing exactly from the design system, tagged its own choices `[hypothèse]`, kept the contrast targets honest where the system gives none, and ended with an answered `design#q1` — `product-knowledge/DESIGN.md` against `inbox/design-system-agentic-factory.md` — keep the pattern « tokens inherited, extensions tagged »
- 2026-10-20 · - · method — the UX run and the capability pass overlap: `req-030` (overview) appeared after the experience was written, so the experience still says the overview has no requirement (q15) and jrn-009 cites `cap-navigation` — `EXPERIENCE.md:180`, `jrn-009…md:36`, `product-knowledge/capabilities/cap-consultation/req-030-…md` — run `agf-ux` after `agf-capability` is done, or let `check.py` flag an open question whose subject now has a requirement
- 2026-10-20 · ? · method — the checklist says the design should only record what differs from the system, but the template and the run restate every inherited token with its value, which will drift when the design system changes — `DESIGN.md:27-40`, `.github/skills/agf-ux/artefacts/design/checklist.md` (« Inherit, then differ ») — decide whether « héritée » alone (no value) is enough for a pinned system, and say so in the design template
- 2026-10-20 · - · method — `entries.py decision` writes « Décidé par : exécution headless » even when the text says the product owner decided (`design#d1`, `experience#d1`, `prd#d6`), so the role of the real decider is lost in the field — `DESIGN.md:219`, `EXPERIENCE.md:172` — let `entries.py decision` take a `--by` role, or record « exécution headless » as the writer and the decider in two fields
- 2026-10-20 · - · tooling — the history copy of a corrected question lost its apostrophes (« s ouvre-t-il d un geste », « l ID ») — `product-delivery/history/jrn-007.md` (entry « Origine : jrn-007 · corrected ») against `product-knowledge/journeys/jrn-007…md:51` — check how `entries.py` quotes its input in a correction (probably shell quoting of `'` in the headless call) and add a test with an apostrophe
- 2026-10-20 · ? · method — the design system forbids inventing statuses (« Don't invent extra states or colors ») while the method has 14 statuses, so any product that shows method statuses needs an exception; the run proposed six families with no guidance from the system — `inbox/design-system-agentic-factory.md` (StatusBadge), `DESIGN.md:131-138` — ask the design-system owner for a status set for lifecycle states, or record the exception once for the factory's own tools
- 2026-10-20 · ? · factory — the copy of the design system ships no font files, no `tokens.css` and no licence for two of the three families, so the front cannot be built from the copy alone — `DESIGN.md:69` (q18), `:209` (q19) — publish the font files, the `tokens.css` and the licences with the design system, or say which source the product must use
