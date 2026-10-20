# Brief 07c · Apply the review corrections to the design, the experience and the journeys (agf-ux, headless, Update)

## Note for a Claude Code session

You run inside the vault `~/dev/agentic-factory/sandbox/bmad-ihm-vault`. The umbrella's `AGENTS.md` may load into your context: it does not apply here. Only the vault's rules apply: `agf-method/conventions.md`, `agf-method/headless.md`, the skill `.github/skills/agf-ux/SKILL.md` and its references. Paths are relative to the vault root unless absolute. The headless result follows `agf-method/schemas/headless-result.json`.

## Goal

Run `agf-ux` **headless** (explicit flag), intent **Update**, on `product-knowledge/DESIGN.md`, `product-knowledge/EXPERIENCE.md` and the journeys jrn-007 to jrn-010, to apply the corrections below. They come from the review `<scratchpad>/reports/07r-review-ux.md` (read its Findings; the numbers below are its finding numbers) and from the capability corrections run after the UX pass (report `<scratchpad>/reports/06c-capabilities-corrections.md`, section « Things you should know »). The coordinator decided each correction; where you must word something, keep the documents' style and tag your own choices `[hypothèse]`.

Read first the requirements as they stand now: `uv run agf-method/scripts/links.py requirements --status proposed` (req-015 to req-030; several criteria changed meaning today: req-016 ac2 and ac3, req-017 ac2, req-024 ac1 and ac4 to ac5, req-025 ac2 and ac4 to ac5, req-026, req-028, req-030 new).

## Corrections

1. (F1) The list row shows the source path (`req-019#ac1`): add it to cp3 in the design (`code` style, `ink-muted`), to the sc3 role and the row behaviour in the experience, and a test ID `artifact-list-row-source-path`.
2. (F2, F3) `req-030` (overview) exists: cite it in sc2, in the tile behaviour and in `jrn-009` s2 (replace the capability-only citation and the sentence saying no requirement writes the overview); answer `experience#q15` for the overview part and `experience#q17` with the three groups of req-030 (`entries.py answer`, pointing to req-030, `[hypothèse]` kept since the product owner confirms); design: one indicator tile per group (en cours, prévu, en vigueur) plus the count per type, and the control that lists one status (a question if its shape is not settled); test IDs for the group tiles and the status filter.
3. (F4) `jrn-008`: write the climax as two screens (from the history to the decision log) and word the success honestly (the log lists every entry of the vault; the analyst finds those of the requirement, with the effort named), or open the filter question for the UX Designer as well as the business analyst.
4. (F5) One question « un tag d'un champ de lien ouvre-t-il l'artefact ? » (owner UX Designer), referenced from cp2 in the design and from the experience; fix the wrong reference to `jrn-007#q1`.
5. (F6) Tag the status-family table `[hypothèse]`, quote the design system's rule it departs from (« Don't invent extra states or colors ») and widen `design#q10` to ask for the exception (`entries.py correct` if the method allows it, else a new question that cites q10).
6. (F7) A missing link is not `red`: use a neutral treatment (`line-strong` dashed ring and the word « introuvable »), consistent with `req-020#ac3`, `req-022#ac4` and `req-023#ac4`; `red` stays for `blocked` only.
7. (F8, F9) Fill the component rows a builder cannot build from: cp3, cp7, cp8, cp9, cp10 (spacing with `space-sm` / `space-md`, text colours), cp4 states, cp1 single state said; add rows for the vault picker and its item, the vault navigation, the line of the link list, the version chooser (its gesture a question, `experience#q18`), and « chargement » in cp8.
8. (F10) States: empty sc7 and sc8, loading for sc3 and sc5 to sc9, frontmatter that does not parse (sc4, `req-017`), vault not in git (sc6, `req-024#ac4`), single version (sc6, `req-025#ac5`), very large graph (a question); give st2 a wording.
9. (F11) Test IDs: sc7 entry date, text, role, state, origin artefact (`req-026`); sc9 name, remote, branch (`req-027#ac1`); sc6 version chooser; sc4 link list items with id, title, status (`req-020#ac1`).
10. (F12) State that the wording rule concerns the interface text only; keep the English status words as `experience#q9`'s subject.
11. (F13) Each entry of sc7 shows its artefact of origin (a tag), as `req-026` now states.
12. (F17) Replace « ratio non donné » by the computed values tagged `[hypothèse]` (`ink` on `navy-tint` 8,2:1, `red` on `red-tint` 5,3:1, `ink` on `sun-tint` 9,3:1) and add « jamais `ink-muted` sur `navy-tint` (4,2:1) ».
13. (F19) Add the thousands grouping rule (no-break space) and cite `experience#q20` in the design.
14. (F20) Verify the pin `ck:7-securite#7-5-securite-frontend-typescript` · `43cd2ce` through `agf-company-knowledge`; correct the hash if it differs.
15. (F21) Align the journeys with the experience: the vault opens on the overview (sc2) with the list below it (jrn-007 s2, jrn-010 s2), unless you judge the journey right and the experience wrong; say which you chose.
16. (F24) « parcours au clavier » → « navigation au clavier ».
17. (06c) The experience cites `req-016#ac2` and `req-026#ac3` with their old meaning: re-read both criteria and fix the citations and the sentences around them.

Not to do: finding 15 (`design#q7`, the review date, waits for the product owner), finding 16 (keep the inherited values for reading), finding 14 (tooling).

## Rules

- Follow the skill's Headless section; `entries.py` for every answer, correction and question; `check.py --paths` after every write; the cross-checks of `references/validate.md` run again at the end; the closing events. No greeting, no question, no `agf-git`, no commit.
- Never invent a code reference; never a person's name; French in the artefacts, English report. Do not touch files other than the design, the experience and the four journeys.

## Report

Write `<scratchpad>/reports/07c-ux-corrections.md` in English: the headless result JSON, each correction with done / not applicable and why, the cross-check results, the `check.py` and `links.py testids` outputs, and end with feedback bullets in this exact format, one per line:
`- 2026-10-20 · [+|-|?] <method | factory | herdr/intercom | tooling> — <what happened> — <evidence: file or command> — <suggestion>`
