# Plan 06-sty-135-front · Global graph page (front)

Worktree `repositories/agf-studio-front-wt/sty-135-graphe-global`, branch `build/sty-135-graphe-global`. Tests run on an `HttpTestingController` stub of the back contract. `W` = the worktree; unit proofs use `npx ng test --watch=false --browsers=ChromeHeadlessNoSandbox --karma-config=karma.ci.conf.js --include=<spec>`.

1. **Service, route, rail link, states (req-023#ac6, #ac7, #ac9).** `vault-graph.service.ts`, `vault-graph.component.{ts,html,css,spec.ts}`, route `vaults/:vault/graph` after the repositories block, rail link after `method-repositories-link`. proves: the component spec's skeleton, empty, unavailable+retry and vault-change specs pass; commit green.
2. **Layout (req-023#ac2 isolated nodes).** `vault-graph-layout.ts` deterministic force layout (300 iterations, seed-free circle init by sorted key, repulsion + springs + weak centring, isolated nodes on an outer ring, fit to canvas). proves: `vault-graph-layout.spec.ts` (determinism, bounds, isolated ring, 400 nodes / 750 edges under a generous bound); commit green.
3. **Rendering and gestures (req-023#ac1, #ac3, #ac4, #ac5, #ac10, #ac11, #ac12).** SVG, nodes, edges with arrows, missing nodes, hover/focus highlight, click opens, zoom/pan/recentre, drag. Shared pointer/zoom maths extracted to `graph-gestures.ts` only if the local graph stays unchanged (otherwise duplicated, stated). proves: one `it` per criterion in the component spec; local graph spec unchanged and green; commit green.
4. **Keyboard and text (sty-135#c2).** Tab focus with accessible name, Enter opens, `<details data-testid="global-graph-text">`. proves: `it` citing `sty-135#c2`; then full gates `ci/unit` (both profiles), `ci/lint`, `ci/build`.

## non_goals (Limites)

- The local graph of an artefact (untouched).
- Filters by type or status.
- ftr-016's asynchronous contract.
- Any CSS change outside the files I create (bug-008 rewrites stylesheets in parallel: tokens only, no `px` literal).
- Not touched: `artifact-graph-layout.ts`, `artifact-graph.service.ts`, existing `.css`, `src/app/runtime/**`; `app.routes.ts` and `workspace.component.html` only in the hunks named.
