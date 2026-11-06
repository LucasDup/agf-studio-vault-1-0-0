# Plan 02b-bug-008-workspace-css

Worktree `repositories/agf-studio-front-wt/bug-008-workspace-css`, branch `build/bug-008-workspace-css`, base `13f463f`. Baseline: checker with the `workspace/` exemption removed reports 174 violations (layout 30, rail 42, search 26, split 8, tabs 30, component 38).

## Tasks (one commit per two files, subjects end `(bug-008)`)

1. `src/tokens.css` + `workspace.component.css` + `workspace-split.css`: add role tokens (`--rail-w 56`, `--pane-head-h 48`, `--strip-w 40`, `--icon-btn 32`, `--banner-h 56`, `--sidebar-w 272`, `--reader-min-w 280`, `--chat-min-w 320`, `--search-w 800`, `--search-h 560`, `--sheet-max-w`, ...); convert both files.
   proves: `node ci/check-tokens.mjs` lists no line of these files.
2. `workspace-layout.css` + `workspace-rail.css`.
   proves: same, for these files.
3. `workspace-search.css` + `workspace-tabs.css`.
   proves: same.
4. `ci/check-tokens.mjs`: remove the `workspace/` exemption (and the `skipped` list if empty).
   proves: `node ci/check-tokens.mjs` exit 0 "clean" on the whole tree; `node --test ci/check-tokens.test.mjs` green.
5. Gates: `ci/lint` 0, `ci/unit` both profiles green, `ci/build` 0 with no ERROR (quote Initial total and stylesheets over 4 kB).

## non_goals

Any other file; any `.ts`/`.html` change; any visual redesign; colours; the seven inset rings stay; `@media`/`@container` conditions stay literal.
