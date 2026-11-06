merge

# R5f review, sty-135 front (branch build/sty-135-graphe-global, 7e2132f...a6d1942)

Steelman: the branch implements the whole brief in nine files, with one spec per criterion, a pure deterministic layout and a clean `ci` run.

## Gates (run by me)
- `ci/unit` (both Karma profiles): exit 0. Junit: compact 1543 tests, 0 failures; wide 13/13 SUCCESS.
- `ci/lint`: exit 0 ("no new violations", Prettier clean). Notice: "1 baselined violation(s) fixed; shrink the baseline". I did not check whether it comes from this branch or from main.
- `ci/build`: exit 0. Lazy chunk vault-graph-component 25.23 kB. Only the budget warnings for workspace-layout.css and artifact-history.component.css, which are files this branch does not touch. I did not read the "Initial total" line (the tail cut it).
- Layout measured: 400 nodes / 750 edges in 0.092 s (junit); the component spec with 400 nodes renders in 0.117 s. The bound asserted is 1500 ms.

## Findings
P0/P1/P2: none.

P3 (no blocking):
1. vault-graph.component.ts:134-190, ~60 lines of gesture code duplicated from the local graph. Accepted by the coordinator.
2. vault-graph.component.ts `wheel` (about line 230): `preventDefault()` is called unconditionally, even when the zoom is clamped at 0.25 or 4, so the page cannot scroll with the pointer over the graph. Same as the local graph; this is an arguable choice, not a defect.
3. vault-graph.service.ts: `Retry-After` of the 503 is not used. The brief does not ask for it.
4. Layout determinism holds for a given input order: springs are summed in the order of `graph.edges`. The back sorts edges, so this is fine. A float-level difference is possible with a reordered input, but the spec "quel que soit l'ordre reçu" passes.

## Probe results (searched, nothing found wrong)
- ac7: the `@if` chain runs loading, then error, then layout. `base()` returns undefined when `isLoading()`, `error()` or no value. On 503 and on a network error the empty message is absent and there are 0 nodes (spec lines 95-107). Réessayer calls `graph.reload()` and a new request is issued (spec 109-121).
- ac9: `rxResource` params carry the vault. The spec asserts `first.cancelled === true` and that only B's node is displayed. An effect resets positions, view, highlight and notice on a vault change.
- ac6: message text and testid are exact; no points, no edges.
- ac3/c2: every node is `tabindex=0` and has an `aria-label` (key and title), in sorted-key DOM order. Enter and Space call `preventDefault` then `open`, which navigates to `/vaults/{vault}/artifacts/{key}`. Click with ctrl/meta/shift/alt or a non-primary button returns early, so the browser handles the `href` (the spec at 162 covers this).
- Missing nodes: no `href`, `role=button`, `data-missing`, dashed stroke (css:137), and the label is "introuvable {key}". Clicking one shows a notice, with no navigation.
- Reciprocal edges: `placeEdges` (shared from the local graph) offsets reciprocal pairs and the `@for` track key is `source>target`, so two lines are drawn (spec at 199).
- Text complement: `<details data-testid="global-graph-text">` has one `<li>` per node (missing included) with "cite ..." listing its outgoing targets.
- CSS: grep for `[0-9]px`, `shadow` and hex/rgb in vault-graph.component.css returns nothing, so tokens only. The five family rules are copied.
- Commit a6d1942 removed only `(click)="clearDragClick()"` on the svg and its method. Keyboard and click handlers on the nodes are intact, and `suppressClick` is still reset in `start()`. Worst residual: after a drag released outside the node, the flag stays true until the next pointerdown, which resets it. Keyboard open does not read it.
- Scope: the diff touches only the nine allowed files. `app.routes.ts` has one 6-line block placed after the repositories route. `workspace.component.html` has one added line, after `method-repositories-link`. No existing css, `artifact-graph-layout.ts` or `artifact-graph.service.ts` was touched (the new files import from them). The git status of the worktree is clean.
- Not tested by me: browser-level wheel scroll behaviour and real drag; no headed run. The shell route behaviour (`routeHeading()`): the coordinator accepted no heading on this route.

## Verdict
merge. Acceptance: intent met, gates green, non_goals respected. Would change to fix first if the lint-baseline notice proves to be a regression introduced by this branch (unchecked), or if a P1 appears in a headed test of drag/keyboard.
