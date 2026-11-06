# Report 06-sty-135-front · The global graph shows every artefact of the vault and opens one of them

- **Brief:** 06-sty-135-front
- **Outcome:** « Graphe global » page at `vaults/:vault/graph` (lazy route, rail link `global-graph-link`) draws every artefact and frontmatter link from `GET /api/v1/vaults/{vault}/graph` with the local graph's gestures, keyboard traversal, a folded text list and the empty / unavailable / vault-change states; tested on an `HttpTestingController` stub of the contract.
- **Commits:** `build/sty-135-graphe-global` on `repositories/agf-studio-front-wt/sty-135-graphe-global` (base `7e2132f`): `e53608f` Add the global graph page with its empty and unavailable states (sty-135); `f8bf464` Lay out the whole vault with a deterministic force simulation (sty-135); `6a6266b` Draw the vault graph with gestures, keyboard access and a text list (sty-135); `a6d1942` Drop the background click handler the lint baseline rejects (sty-135); nothing merged or pushed; worktree clean: yes

## Layout parameters and measured time

`vault-graph-layout.ts`: Fruchterman-Reingold, 300 iterations, no randomness (nodes on a circle by sorted key, radius `20*sqrt(n)` with a deterministic radial variation), repulsion `k²/d²`, spring `d/k` per edge, `k = 0.6*sqrt(W*H/n)`, linear cooling, centring pull 0.05, canvas 1200×800, fit into an ellipse. Isolated nodes sit on outer rings (spacing 24, ring step 26, margin 40). Measured for 400 nodes / 750 edges: **86.0 ms and 95.7 ms** (two runs, Chrome headless); asserted bound 1500 ms.

## Evidence

| Command | Result |
|---|---|
| `bash -c 'cd <wt> && AGF_REPORTS_DIR=<wt>/reports/sty-135 bash ci/unit'` | `$?=0`; compact `TOTAL: 1524 SUCCESS`; wide `TOTAL: 13 SUCCESS` (main: 1517 / 13) |
| `bash -c 'cd <wt> && bash ci/lint'` | `$?=0`; « lint: no new violations », Prettier clean |
| `bash -c 'cd <wt> && AGF_REPORTS_DIR=<wt>/reports/sty-135 bash ci/build'` | `$?=0`; Initial total 1.02 MB (249.69 kB transfer), main was 1.01 MB; warnings are pre-existing (500 kB budget, css budgets, NG8102 in `vault-overview.component.html`) |

## Tests per criterion

| Criterion | Test (file, name) |
|---|---|
| req-023#ac1 | `vault-graph.component.spec.ts` « un point par artefact et un trait par lien » ; layout spec ac1 |
| req-023#ac2 | component « deux artefacts sans lien… » ; layout spec « isolés… couronne extérieure » (two) |
| req-023#ac3 | component « choisir un point, à la souris ou avec Entrée » and « un clic modifié… » |
| req-023#ac4 | component « un ID absent du vault est un point introuvable… » |
| req-023#ac5 | component « deux champs qui lient la même paire… » (display of the single merged edge) |
| req-023#ac6 | component « un vault sans artefact le dit… » |
| req-023#ac7 | component 503, network error, « Réessayer relit le graphe » |
| req-023#ac9 | component « quitter le vault A avant la fin de sa lecture… » (first request cancelled, only B's node shown) |
| req-023#ac10, #ac11, #ac12 | component specs of the same names (two opposite distinct edges; single point without edge; no edge without a frontmatter link) |
| sty-135#c2 | component « chaque point reçoit le focus avec le nom… Entrée l'ouvre » and « complément textuel replié… » |
| gestures | component « zoome, recentre… », hover/focus highlight, family colours, 400/750 render |

## Findings that changed the plan

1. Gestures were duplicated from `artifact-local-graph.component.ts`, not extracted into `graph-gestures.ts`: they are bound to that component's constants and signals, so an extraction would have touched a component I was told to leave behaviour-identical. About 60 lines are duplicated; extracting later is a follow-up.
2. `routeHeading()` (`workspace.component.ts:806`) only fills for `vaults/:vault/method/*` and `vaults/:vault/repositories`, so the shell shows no route heading on the graph route; the page renders its own `<h1>Graphe global</h1>`, and the route is not hidden or broken. Not blocked; if the shell heading is wanted, `routeHeading()` needs `|| path === 'vaults/:vault/graph'` (a `.ts` file outside my hunks).
3. Recentrer returns to the initial view (zoom 1), since the layout already fits the whole vault in the canvas; the local graph's bounding-box fit is not needed.
4. Labels are hidden above 28 nodes except on hover/focus (as the local graph's `.crowded`); the full identity shows under the graph.

## Limitations

- The 10 s timeout path (ac7) uses the shared `GRAPH_TIMEOUT_MS` but has no dedicated test; 503 and network error are tested.
- The 503 `Retry-After` header is not read (not required by the brief).
- Verified on a stub only; the back endpoint was not run, and no visual check in a real browser (CSS applied in Karma only; checked fill/dash by computed style).
- `ac8` (access refusal) and ac5's dedup are the back's: the front displays what it receives (a 422 `not-a-vault` also lands on « Le graphe est indisponible. »).

## Feedback

- `routeHeading()` could include the graph route (see finding 2); extracting the gesture code shared by both graphs into `graph-gestures.ts` is worth a ticket.

Outcome: answered
Report status: complete
