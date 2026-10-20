# Report 10 · Breakdown of ftr-005 into stories (agf-breakdown, headless)

Run on 2026-10-20. No commit, no `agf-git`, no question to the user. Session log `ftr-005` closed with `captured`; outcome event logged. All eight stories are `draft`; the feature stays `validated`. Files written: `sty-007` to `sty-014` in the feature's folder, and `ftr-005#d6`, `ftr-005#d7` (decisions) written by `entries.py`.

## Headless result

Not run through a validator.

```json
{"status": "partial", "intent": "create",
 "artefacts": [
  {"id": "sty-007", "path": "product-delivery/features/ftr-005-lire-un-artefact-du-vault-de-son-produit-avec-ses-liens/sty-007-le-contrat-openapi-du-back-end-decrit-les-cinq-routes.md", "action": "created"},
  {"id": "sty-008", "path": "product-delivery/features/ftr-005-lire-un-artefact-du-vault-de-son-produit-avec-ses-liens/sty-008-le-back-end-et-le-front-demarrent-en-local-sans-base.md", "action": "created"},
  {"id": "sty-009", "path": "product-delivery/features/ftr-005-lire-un-artefact-du-vault-de-son-produit-avec-ses-liens/sty-009-un-vault-configure-s-ouvre-et-la-page-d-un-artefact.md", "action": "created"},
  {"id": "sty-010", "path": "product-delivery/features/ftr-005-lire-un-artefact-du-vault-de-son-produit-avec-ses-liens/sty-010-la-liste-des-artefacts-du-vault-ouvert-se-lit-par-type.md", "action": "created"},
  {"id": "sty-011", "path": "product-delivery/features/ftr-005-lire-un-artefact-du-vault-de-son-produit-avec-ses-liens/sty-011-un-vault-qui-ne-s-ouvre-pas-une-liste-indisponible.md", "action": "created"},
  {"id": "sty-012", "path": "product-delivery/features/ftr-005-lire-un-artefact-du-vault-de-son-produit-avec-ses-liens/sty-012-la-page-d-un-artefact-liste-les-artefacts-qu-il-cite.md", "action": "created"},
  {"id": "sty-013", "path": "product-delivery/features/ftr-005-lire-un-artefact-du-vault-de-son-produit-avec-ses-liens/sty-013-la-page-d-un-artefact-rend-toutes-les-familles-de-statut.md", "action": "created"},
  {"id": "sty-014", "path": "product-delivery/features/ftr-005-lire-un-artefact-du-vault-de-son-produit-avec-ses-liens/sty-014-l-historique-d-un-artefact-liste-ses-modifications.md", "action": "created"},
  {"id": "ftr-005", "path": "product-delivery/features/ftr-005-lire-un-artefact-du-vault-de-son-produit-avec-ses-liens/feature.md", "action": "updated"}],
 "decisions": [
  "ftr-005#d6 : découpage en 8 stories, contrat d'abord, tracer bullet sty-009, parallèle sty-010 / sty-012 / sty-014, différés listés",
  "ftr-005#d7 : vérification du découpage, passable avec réserves, aucun constat critique ni élevé"],
 "assumptions": [
  "[hypothèse] les cinq lignes d'Évolutions de contrat tiennent en une seule story (sty-007), car elles aboutissent dans un seul fichier et la consigne limite à 8 tickets",
  "[hypothèse] la page d'un artefact s'ouvre par son adresse tant que la liste n'existe pas (sty-009)",
  "[hypothèse] délai de 10 secondes par appel de script (adr-033)",
  "[hypothèse] role devops pour sty-008 (mise en place du démarrage local et de la CI)",
  "[hypothèse] repositories [bmad-ihm], le seul déclaré, non readonly"],
 "open_questions": ["sty-008#q1", "sty-009#q1", "sty-009#q2", "sty-010#q1", "sty-010#q2", "sty-011#q1", "sty-012#q1", "sty-013#q1", "sty-014#q1", "sty-014#q2", "sty-014#q3"],
 "manual_gates": [], "blockers": []}
```

`partial` because eleven non-blocking open questions remain on the stories. No manual gate: the skill's Headless section says there is none, and the run changed no status. `transition.py set ftr-005 ready --check-only` lists four `to_confirm` lines for the later Accept, copied in the section below for the caller.

## Tickets in build order

All are stories, `draft`, repository `bmad-ihm` (the only declared repository, not `readonly`; no `-acceptance` repository exists).

| Order | ID | Title | Role | depends_on | Criteria cited | What it proves |
|---|---|---|---|---|---|---|
| 1 | sty-007 | Le contrat OpenAPI du back end décrit les cinq routes de lecture d'un vault | builder | — | none from a requirement; `sty-007#c1` to `c4` | The code repository holds one OpenAPI 3.1 file with the five routes, one error schema, the « à préciser » marks kept, and a test that fails when the file is broken |
| 2 | sty-008 | Le back end et le front démarrent en local sans base ni annuaire, le back end n'écoutant que 127.0.0.1 | devops | — | none from a requirement; `sty-008#c1` to `c6` | Both parts start on a laptop without identity or database variables, the back end answers on 127.0.0.1 only, one documented command runs both, a missing `uv` is said, and CI runs lint and tests without a database service |
| 3 | sty-009 | Un vault configuré s'ouvre et la page d'un artefact montre son statut, son type, son corps et son fichier source | builder | sty-007, sty-008 | `req-028#ac1`, `req-017#ac1`, `req-018#ac1`, `req-018#ac4`, `req-019#ac2`; `sty-009#c1` to `c3` | The whole chain works once: front, back end, scripts, vault file, with the key and vault name validated before any process and a 10-second script limit |
| 4 | sty-010 | La liste des artefacts du vault ouvert se lit par type puis par titre et ouvre la page de chaque artefact | builder | sty-007, sty-009 | `req-015#ac1` to `ac4`, `req-019#ac1`, `req-016#ac1`, `req-016#ac3`; `sty-010#c1` | The list, living documents included, with the source path of each row and a click that opens the page |
| 5 | sty-011 | Un vault qui ne s'ouvre pas, une liste indisponible et un artefact retiré sont dits sans page vide | builder | sty-007, sty-010 | `req-028#ac2` to `ac5`, `req-016#ac2`; `sty-011#c1` | The three failure messages and the isolation between vaults |
| 6 | sty-012 | La page d'un artefact liste les artefacts qu'il cite et ceux qui le citent | builder | sty-007, sty-009 | `req-020#ac1` to `ac4`, `req-021#ac1` to `ac4` | Both link lists, the missing-ID mark, the empty phrases, and the « indisponibles » case that keeps the body |
| 7 | sty-013 | La page d'un artefact rend toutes les familles de statut, un frontmatter illisible, les tableaux et les blocs de code | builder | sty-007, sty-012 | `req-017#ac2` to `ac6`, `req-018#ac2`, `req-018#ac3` | One colour per status for every type, the neutral badge, the unreadable frontmatter message, tables and code blocks |
| 8 | sty-014 | L'historique d'un artefact liste ses modifications avec leur date et leur auteur | builder | sty-007, sty-009 | `req-024#ac1` to `ac5`; `sty-014#c1` | The git history of one file, newest first, without other files, with the two « no history » cases, the rename case and no write to the vault |

Parallel work after sty-009: sty-010, sty-012 and sty-014 touch different routes and screens. sty-007 and sty-008 can run together at the start. sty-011 waits for sty-010, and sty-013 waits for sty-012. Longest chain: sty-007, sty-009, sty-010, sty-011.

Story-only criteria: 4 + 6 + 3 + 1 + 1 + 0 + 0 + 1 = 16, none of them restating a requirement's criterion. No ticket has more than eight criteria (sty-007: 4, sty-008: 6, sty-009: 8, sty-010: 8, sty-011: 6, sty-012: 8, sty-013: 7, sty-014: 6).

## The walking-skeleton story and why it is the thinnest

**sty-009.** It crosses every layer the feature touches: Angular vault picker and page, Spring routes `vaults` and `artifact`, the script runner (`resolve.py`, `links.py`) with its 10-second limit and bounded processes, the markdown rendering with sanitising, and the vault file. It carries five criteria from four requirements and three of its own. It leaves out the list, the links, the history, the failure messages of the picker and the complete rendering, which come after.

Why this is the thinnest slice that still proves the chain:
- The page needs no list. The experience says the page is reachable from « son adresse » (`experience#sc4`), so the story opens the page by address (`sty-009#c1`, tagged `[hypothèse]`, question `sty-009#q1`). Adding the list here would have added eight criteria and a second screen.
- The sanitising criterion `req-018#ac4` is inside the walking skeleton, not in sty-013. Without it the first page that renders a body would show unsanitised markdown, and the company constraint on front-end security would be broken for the first demo.
- `req-017#ac2` to `ac6` and `req-018#ac2`, `ac3` come later, because the first page needs only one status badge and the basic body to cross the layers.

Two tickets come before it, which breaks rule 1 of `tree-rules.md` (« the first ticket is the tracer bullet »):
- sty-007 comes first by the skill's own rule for contract changes (step 4 of agf-breakdown): the contract story is first in the feature and listed in the `depends_on` of every story that provides or consumes a contract.
- sty-008 is a real prerequisite: the inherited back end does not start without identity variables and a database (report 03, A4, and `bmad-ihm:backend/src/main/resources/application.yml`, which has no defaults for the `PING_IDENTITY_*` values and sets a datasource). Folding it into sty-009 would have made the tracer bullet the fattest story.

## Deviations from the skill, and why

1. **One contract story for five rows.** Step 4 of the skill says to cut one story per row of « Évolutions de contrat ». The five rows would give five stories and push the set to twelve, above the brief's limit of eight. All five rows land in the same file (`adr-036`), so sty-007 applies them together. A reviewer can split it by contract if the single story is too large (it is mostly copying and one test).
2. **Contract story with no requirement.** sty-007 and sty-008 have `requirements: []` and say in their description that they are delivery-only. The ticket template wants either requirements or that sentence.
3. **No code path in the tickets.** The brief allowed `bmad-ihm:<path>` « only in the section the ticket template allows ». The story template forbids source-code paths and snippets in every section (« the builder reads the repository »), so the tickets name no path. Every `bmad-ihm:<path>` cited in this report was opened in this run: `Makefile`, `.gitlab-ci.yml`, `docker-compose.yml`, `backend/pom.xml`, `backend/src/main/resources/application.yml`, `backend/src/test/java/tech/bank/bmadihm/architecture/HexagonalArchitectureTest.java`, `frontend/proxy.conf.json`, `frontend/src/app/app.routes.ts` and `frontend/src/app/shared/components/markdown-polymorphic-renderer/markdown-render.util.ts`.

## Where each ticket's verification can run

From `bmad-ihm:Makefile`, `bmad-ihm:.gitlab-ci.yml` and `bmad-ihm:docker-compose.yml`:
- `make test-frontend` (`npm run lint`, then `npm test -- --ci`) and `make test-backend` (`mvn test`) are the checks every story can use. In CI they are the jobs `frontend:lint`, `frontend:test` and `backend:test`.
- The backend tests of the inherited code start a Spring context on a PostgreSQL database (compose service `db`, `max_connections=300`, comment in `docker-compose.yml` on the `@SpringBootTest` classes). sty-008 must make the test suites run without it (`sty-008#c6`); until it is done, no later story can be checked in CI.
- `e2e:playwright` in `.gitlab-ci.yml` starts PostgreSQL, a Vault service and a fake Ping Identity, and is blocking (`allow_failure: false`). It cannot pass once the proof chain is gone; `sty-008#c6` covers its removal or replacement.
- `HexagonalArchitectureTest` keeps only the three « domain depends on Spring, JPA or servlet » rules; the stories add no new layer, so it stays as it is (`architecture#q1`).
- `make bootstrap` runs `db-up` and `migrate`, which need Docker and Flyway; sty-008 replaces it with a documented run that needs neither (`sty-008#c4`).
- The front's `/api` proxy exists (`bmad-ihm:frontend/proxy.conf.json`, port 8080) and its `/oauth2` and `/login` routes fall with `adr-024`.
- The front's route table has only the inherited BMAD-IHM routes (`bmad-ihm:frontend/src/app/app.routes.ts`: dashboards by role, `projects/:projectId/artifacts`, admin). sty-009 adds the vault picker and the vault routes; the old routes go with the proof chain.
- The inherited markdown renderer already removes `script`, `iframe`, `style` and attributes beginning with `on` (`bmad-ihm:frontend/src/app/shared/components/markdown-polymorphic-renderer/markdown-render.util.ts`, `stripDangerousContent`). `req-018#ac4` is a rework of that file, not a new feature. The analysis (report 03, A1) lists it as « keep (rework) ».

## Coverage check

`uv run agf-method/scripts/transition.py set ftr-005 ready --check-only`:

- `script_passed`: « Coverage: every acceptance criterion of the `proposed` functional requirements naming this feature is cited by at least one of its stories, and every `proposed` non-functional requirement naming it is cited by at least one story. » No `coverage` finding.
- `script_failed`: « The feature's decision in force carries `Verdict : acceptée`. » with the finding `feature-not-accepted`: expected here, not a gap of the breakdown. The check exits 1 for that reason alone.
- `to_confirm` (for the later Accept, not confirmed by this run, copied verbatim):
  - « The breakdown workflow has cut the feature's stories. »
  - « Each contract change in « Évolutions de contrat » is confirmed by the developer, the UX designer, the PM and the architect, and each confirmation is recorded in the decisions. »
  - « Each breaking change has a decision saying why a compatible change was not possible, with the architect's analysis of the impact on the consumers. »
  - « Every decision recorded since the feature became `validated`, the breakdown's scope changes included, is reviewed in the acceptance verdict. »

The nine requirements have 37 criteria: `req-015` 4, `req-016` 3, `req-017` 6, `req-018` 4, `req-019` 2, `req-020` 4, `req-021` 4, `req-024` 5, `req-028` 5. Each is cited by one story: req-015 in sty-010; req-016 in sty-010 (ac1, ac3) and sty-011 (ac2); req-017 in sty-009 (ac1) and sty-013 (ac2 to ac6); req-018 in sty-009 (ac1, ac4) and sty-013 (ac2, ac3); req-019 in sty-010 (ac1) and sty-009 (ac2); req-020 and req-021 in sty-012; req-024 in sty-014; req-028 in sty-009 (ac1) and sty-011 (ac2 to ac5).

## Validation of the ticket set (`validate.md`)

**Done by the same session, not by a subagent.** Headless cannot start a subagent, and the set has eight tickets, where `validate.md` asks for a reader that was not in the conversation. I ran the eight rules of `tree-rules.md` myself, then `tickets.py status`, `check.py` and the coverage check. The first pass could not be flushed from working context, so the result is weaker than the interactive one; a later session that did not write the set should run `validate.md` again. The verdict is recorded as `ftr-005#d7`.

Verdict: **passable with reservations**, no critical or high finding.

| Dimension | Verdict | Findings |
|---|---|---|
| Couverture | correcte | 37 criteria cited, no `coverage` finding |
| Tranches | correcte avec réserve | Rule 1: the first ticket is not the tracer bullet (sty-007 by the skill's contract rule, sty-008 as a real prerequisite) — suggest, accepted. sty-008 may exceed a session: the share of inherited code to remove is not measured (`sty-008#q1`) — ask, left to the Architect |
| Prérequis | correcte | No cycle, no unknown ID, no `dropped` prerequisite (`tickets.py status`: `problems: []`). Each dependency is real: sty-011 needs the list (`req-028#ac2`), sty-013 needs the link list (`req-017#ac2`) |
| Vérification | correcte | Every ticket cites criteria or carries its own; sty-007 and sty-008 have only their own, as delivery-only stories |
| Périmètre | correcte | All five « Dans le périmètre » items are in a story; the « Hors périmètre » items are in no story |

Low findings kept as suggestions:
- sty-012 and sty-014 each add an element to the artefact page, so they touch a common area without depending on each other. Left parallel; a merge conflict is cheaper than an artificial prerequisite.
- Three constats of `ftr-005#d1` still have no criterion: unreadable frontmatter in a list row and same-title rows (`sty-010#q1`), the order of types (`sty-010#q2`), a very long history or a merge commit (`sty-014#q3`), a page made of two states of the vault and a vault of thousands of artefacts (`sty-009#q2`). They are open questions on the stories, not criteria, because no source answers them.

## Deferred scope (in `ftr-005#d6`)

- The in-memory cache of `adr-027`: no criterion needs it and freshness holds without it (every call reads the vault). Reopen when a page takes too long (`sty-009#q2`).
- The « actualiser » action and the `refresh` route (`architecture#q22`).
- Full removal of the proof-chain code beyond what blocks start-up (`sty-008`, limits).
- The overview (`req-030`), the graphs (`req-022`, `req-023`), the diff (`req-025`), the decision log (`req-026`), the linked repositories (`req-027`) and the super agent (`req-029`): outside the feature.
- The « à préciser » points of the contracts (vault name format, `family` values, order of links, `invalid-key` message, pagination, author and date display): kept in sty-007 `c4`, owned by the open questions of the architecture, the design and the experience.

## Open questions written on the stories

| ID | Question | Owner |
|---|---|---|
| sty-008#q1 | How much of the proof chain must go for the back end to start without a database or a directory, and does it fit in one session? | Architect |
| sty-009#q1 | Is the artefact page opened by its address only until the list exists? | UX Designer |
| sty-009#q2 | What does the page do when the vault changes between the calls that build it, and from how many artefacts is reading without cache too slow? | Architect |
| sty-010#q1 | What does a list row show for an unreadable frontmatter, and how are two same-title artefacts told apart? | business analyst |
| sty-010#q2 | In which order are the types ranked beyond « feature before requirement »? | UX Designer |
| sty-011#q1 | What does the vault picker show when no vault is configured? | business analyst |
| sty-012#q1 | Does a link line open the page it points to (`ftr-005#q1`)? | UX Designer |
| sty-013#q1 | Which family values and colours does the front render (`design#q10`)? | UX Designer |
| sty-014#q1 | Does JGit 6.10.0 follow renames (`req-024#ac5`, `adr-019` unverified)? | Architect |
| sty-014#q2 | Unsaved or shallow-clone history, and how the author name is written (`ftr-005#q5`, `architecture#q15`)? | business analyst |
| sty-014#q3 | How does a very long history or a merge commit read? | business analyst |

None is blocking. The feature's own questions `ftr-005#q1`, `#q5` and `#q6` stay open as before.

## Things the caller should know

- **Stale text in the feature.** `ftr-005#d4` still says the routes are not described in a `contracts/` folder; `adr-036` and the current table say the opposite. A decision in force cannot be edited, and the replacement belongs to `agf-feature`. The new decisions `ftr-005#d6` and `#d7` do not repeat it.
- **Sizing.** The set is exactly at the limit of eight. sty-008 is the one most likely to be too large; if the Architect answers `sty-008#q1` with a large part of the proof chain, the feature should be offered a split through `agf-feature`.
- **Contract story.** If the product owner or the architect wants one story per contract, sty-007 can be split into five without changing any criterion, and the set then exceeds eight.
- **Next step.** The Product Manager accepts the feature through `agf-feature` (intent « Accepter »); that sets it `ready` and the `draft` stories `ready`. This run changed no status.

## `check.py`

`uv run agf-method/scripts/check.py --paths product-delivery/features/ftr-005-lire-un-artefact-du-vault-de-son-produit-avec-ses-liens`: `{"counts": {"error": 0, "warning": 0, "info": 1}, "checked": 9}`. The info is `feature-no-kpi` on `feature.md`, which was there before. A first run on sty-009 reported three `link-unresolved` errors because the example ID `req-902` was written in backticks; the example now uses the requirement's name « Export », and the errors are gone.

`uv run agf-method/scripts/tickets.py status --feature ftr-005`: 8 tickets, all `draft`, `problems: []`.

## Feedback

- 2026-10-20 · + · method — `check.py` flagged an invented example ID written in backticks inside a story criterion as an unresolved link, which caught a fake ID before it stayed in the vault — `check.py --paths` on sty-009, rule `link-unresolved` — keep, and say in the ticket template that examples use names, not IDs.
- 2026-10-20 · - · method — Rule 1 of `tree-rules.md` (« the first ticket is the tracer bullet, with no prerequisite ») contradicts the contract-story rule of step 4 (« first in the feature and before the tracer bullet »), and has no place for a start-up or CI story the tracer bullet needs — `.github/skills/agf-breakdown/references/tree-rules.md`, `SKILL.md` step 4 — let rule 1 allow the contract story and a named enabler story ahead of the tracer bullet.
- 2026-10-20 · - · method — Step 4 asks for one contract story per row, which cannot fit the eight-ticket limit when a feature changes five contracts that all land in one file — `SKILL.md` step 4 and `agf-ticket/artefacts/story/checklist.md` (« 8 tickets at most ») — allow one story for several rows that share a target file, or leave contract stories out of the count.
- 2026-10-20 · - · method — The brief let the tickets cite `bmad-ihm:<path>` while the story template forbids any source-code path, so the code evidence went to the report only — `agf-ticket/artefacts/story/template.md`, `agf-breakdown/references/slice.md` « Learn the product first » — say where a ticket may point at code (a « Références » line `<repo>:<path>`), or state that it may not.
- 2026-10-20 · - · method — A headless breakdown cannot run the independent reader that `validate.md` asks for when a set has more than three tickets, so the set was checked by the session that wrote it — `.github/skills/agf-breakdown/references/validate.md` step 2 — add a headless route (a second headless run on the written tickets, given only the files) instead of a self-check.
- 2026-10-20 · ? · tooling — `entries.py question` wrote the open-question section itself after I had removed a hand-written one, and the file notices showed the edit — `entries.py question sty-008` — no change needed; worth saying in `agf-ticket` that the questions section is never part of the file written by hand, because the template shows it.
