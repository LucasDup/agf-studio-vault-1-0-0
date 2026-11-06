# Report 01-open-wave

Brief: 01-open-wave (analyst / UX designer, under the product owner's delegation of 2026-11-05, re-confirmed 2026-11-06). Vault `main`, base `1d1604a`.

## Outcome
bug-008, sty-133, sty-134, sty-135 and sty-136 exist in `product-delivery/backlog/`, all `in-progress` (via `ready`). Design decisions d28 to d31 and ftr-016#d4 are written. `agf-method check` is at 0 errors. Saved at commit `16007b6`. No second save was needed: `git status --short` shows only the untracked `inbox/coordination-2026-11-06/`; nothing remains under `product-delivery/history/`.

## Ids
`ids next` returned bug-008, sty-133, sty-134, sty-135, sty-136 in the brief's order, each re-run after the previous file existed. No difference.

## Per ticket
All paths are under `~/dev/work/agentic-factory/sandbox/agf-studio-vault/product-delivery/backlog/`.

| id | file | final status | decision |
|---|---|---|---|
| bug-008 | `bug-008-des-tailles-et-des-ombres-ecrites-en-dur-hors-de-tokens.md` | in-progress | bug-008#d1 |
| sty-133 | `sty-133-le-raccourci-de-recherche-et-les-raccourcis-clavier.md` | in-progress | sty-133#d1 |
| sty-134 | `sty-134-un-diagramme-mermaid-du-corps-d-un-artefact-est-dessine.md` | in-progress | sty-134#d1 |
| sty-135 | `sty-135-le-graphe-global-montre-tous-les-artefacts-du-vault.md` | in-progress | sty-135#d1 |
| sty-136 | `sty-136-la-page-mes-conversations-liste-les-conversations-de.md` | in-progress | sty-136#d1 |

Transitions: `set <id> ready --check-only` returned no findings, `script_failed` empty, no open question, no unverified requirement (req-023 and req-053 are `proposed` with `provenance: null`; the check did not refuse them). I then confirmed every `to_confirm` line verbatim with `--confirm -`, `by: analyst, sous délégation du product owner, 2026-11-06`; each returned `written: true`. `set <id> in-progress` then wrote with empty `to_confirm`. No ticket stayed `draft`.

Confirmed lines, bug-008: reproduction followable with actual and expected values (two commands quoted, measured numbers given); cause hypothesis names where and prescribes no fix; `severity` set (P3) with its reason in the body; `requirements: [req-068]`; criteria runnable and include the tests criterion and the no-change criterion.
Confirmed lines, the four stories (identical): title and one-sentence description; `requirements` not empty; criteria cited as `req-nnn#acN` or written as story-only Gherkin; one slice a single session can finish, criteria checkable; assumptions kept as `[hypothèse]` decisions; checklist passes.

## Decisions written
- design#d28 (answers to src-013 §5 and §9.4), design#d29 (sizes from `tokens.css`, lint check), design#d30 (mermaid as a lazy chunk, Architect to review), design#d31 (shortcut bindings, partial answer to design#q15). All `[hypothèse]`, `by` = « ux designer, sous délégation du product owner, 2026-11-06 ».
- ftr-016#d4 (sty-135 as first step, synchronous read); then `entries answer ftr-016 q1 --decision ftr-016#d4 --partial` returned `state: partial` (partial list ftr-016#d2, ftr-016#d4). q1, q4 and q5 stay open.
- bug-008#d1, sty-133#d1, sty-134#d1, sty-135#d1, sty-136#d1, each `[hypothèse]`.

## Reproduction figures (bug-008), measured 2026-11-06
- The brief's `grep -o '[0-9.]*px' …/*.css …/**/*.css | wc -l` returns 1061, not "about 1 200". Per-file counts match the brief: `runtime-conversation-pane.component.css` 130, `runtime-workspace-center.component.css` 111, `method-help.component.css` 87. The ticket quotes 1061. A recursive count of all `.css` files gives 1028 literals in 33 files; I did not use it in the ticket.
- `grep -rn 'box-shadow' …/src/app | wc -l` returns 8 (as in the brief): one drop shadow `0 4px 16px` in `app.css:89`, the others `inset` rings (4 in `workspace-rail.css`, one each in `artifact-page`, `method-help`, `runtime-workspace-center`). The ticket says seven are `inset` rings of a hairline; I checked only that one non-`inset` line remains (`grep -v inset` gives 1).

## Wording choices to know
- Story criteria are in the template's numbered form, `**Name** (`sty-nnn#cN`)`, with the Given/When/Then texts copied from the brief; the brief's `c1`..`c5` map to the numbered items.
- sty-135 cites `req-023#ac4` under its actual title « Un lien vers un ID absent du vault `[hypothèse]` ` (with the tag), after check raised `criterion-text-changed` on the shorter title; it was fixed before saving. sty-135 also states in plain text that ac8 is not delivered by this slice.
- sty-136#d1 says the page "a sa propre route dans l'espace" without naming a path: the brief asks for "the page's route" but gives none, and I did not invent one. The builder follows the space's existing routing. Coordinator may want to name the route.
- sty-135#d1 names the front route `vaults/:vault/graph` as the brief says.

## Check (`agf-method check --paths product-delivery product-knowledge/DESIGN.md`)
`0 error(s), 36 warning(s), 36 info(s)`. Warnings by rule: glossary-avoid 18, ticket-cites-replaced-adr 11, criterion-text-changed 5, criterion-unparsed 1, size 1. None concerns the five new tickets. The size warning is `DESIGN.md` at 383 lines (target 300), now longer by my four decisions. DESIGN.md also carries a glossary-avoid warning (« chat », « employer : Conversation »); I did not check whether my text or earlier text causes it. The others are in files I did not touch.

## Feedback
- `ids next` plus the template left no way to cite a criterion whose title carries backticks except copying the title literally; worth a line in `ticket.md`.
- `entries decision` accepts a free-text `by`; it takes the role and the delegation date together without complaint.

Outcome: answered
