# Report 02b-bug-008-workspace-css · The workspace CSS files take the token scale; the checker's folder exemption goes

- **Brief:** 02b-bug-008-workspace-css
- **Outcome:** the six `src/app/workspace/*.css` files hold no size literal outside `@media` conditions and no drop shadow; the `src/app/workspace/` exemption (and its `skipped` list) is removed from `ci/check-tokens.mjs`, which is clean on the whole tree. All gates green.
- **Commits:** `build/bug-008-workspace-css` on `repositories/agf-studio-front-wt/bug-008-workspace-css`: `db54322` shell stylesheet + tokens; `e28687a` layout and rail; `fec5152` split and search; `c7700cf` tabs + checker exemption removed (subjects end `(bug-008)`); nothing merged or pushed; worktree clean: yes

## Evidence

| Command | Result |
|---|---|
| `node ci/check-tokens.mjs` on `13f463f` with the exemption removed | 174 violations (layout 30, rail 42, search 26, split 8, tabs 30, shell 38) |
| `node ci/check-tokens.mjs` on `c7700cf` | `$?=0`, `check-tokens: clean` (0 violations) |
| `bash ci/lint` | `$?=0`, `lint: no new violations`, `All matched files use Prettier code style!` (also runs `ci/check-tokens.test.mjs`) |
| `AGF_REPORTS_DIR=<wt>/reports/bug-008-css bash ci/unit` | `$?=0`, `TOTAL: 1569 SUCCESS` (compact), `TOTAL: 13 SUCCESS` (wide) |
| `AGF_REPORTS_DIR=<wt>/reports/bug-008-css bash ci/build` | `$?=0`, no ERROR; `Initial total 1.04 MB \| 253.28 kB` |

Stylesheets over the 4 kB warning (warnings only, none errors): runtime-conversation-pane 5.58 kB, workspace-layout 4.59 kB, artifact-history 5.06 kB, workspace-rail 4.60 kB, artifact-page 6.11 kB, runtime-workspace-center 7.95 kB, method-help 5.05 kB. The two workspace ones are probably new to the list (the base build was not re-run to confirm; the `var(--...)` forms are longer than the literals).

## Tests per criterion

| Criterion | Test |
|---|---|
| no size literal / drop shadow in workspace CSS, exemption gone | `node ci/check-tokens.mjs` (clean), `ci/check-tokens.test.mjs` via `ci/lint` |
| no layout regression | existing Karma specs, in particular `workspace-chat-layout.spec.ts` (sidebar 272, split ratios), green in both profiles |

## Changes

- **Tokens added** (`src/tokens.css`, role-named, one-line comment each): `--icon-btn 32`, `--pane-head-h 48`, `--strip-w 40`, `--rail-w 56` (maquette names; `--row-h 30` already existed), `--banner-h 56`, `--sidebar-w 272`, `--reader-min-w 280`, `--chat-min-w 320`, `--search-w 800`, `--search-h 560`, `--search-bar-h 52`, `--sheet-max-w 32rem`, `--note-max-w 28rem`, `--tab-max-w 220px`, `--overflow-max-w 380px`.
- **`calc` kept** (exact values, no layout change): 12 = `calc(var(--space-xs) * 3)` (paddings/margins); 6 = `calc(var(--space-xs) * 1.5)` (tab and search-result paddings); 28 = `icon-btn - space-xs`; 24 = `icon-btn - space-sm`; 48 = `space-md * 3`; 56 = `space-xl - space-sm`; 9/14 tree indent = `space-sm + hairline` / `space-md - space-2xs`; divider 9 / 3 px = `space-sm + hairline` / `space-xs - hairline`; line-heights 22 and 20 as `calc` of space tokens (exact, never a `-size` token); selected-tab underline `hairline * 2`; 28 min-height = `row-h - space-2xs`.
- **Paddings rounded:** every 10 px (search results gap and horizontals, `p`, `h2`) to `--space-sm` (8); the 16 px inner `.shell-icon.small` to `--space-md`.
- **Font sizes moved:** 14 to `--small-size`, 12 to `--label-size`, 22 to `--h2-size`, 18 to `--h3-size`, 16 to `--body-size`; `letter-spacing` 0.04em / -0.01em to `--tracking-caps` / `--tracking-title`; weights of the search fonts to `--label-weight` / `--body-weight`.
- Inset rings kept (rail `inset 0 0 0 var(--hairline) ...`, 4 uses); `@media` conditions stay literal; `1px` to `--hairline`.

## Findings that changed the plan

1. The brief lists `--row-h` as possibly missing; it already existed (30). Not re-added.

## Limitations

- No screenshot comparison; layout equivalence rests on the exact `calc` values and the Karma layout specs. The 10 px to 8 px roundings shift search-palette rows by up to 2 px horizontally.
- The visual size of rail rows: line-height 22 kept exact, so heights are unchanged.

## Feedback

- `workspace-layout.css` and `workspace-rail.css` now warn at the 4 kB budget (4.59 and 4.60 kB); splitting them, or a different budget policy, is a decision for the vault.

Outcome: answered
Report status: complete
