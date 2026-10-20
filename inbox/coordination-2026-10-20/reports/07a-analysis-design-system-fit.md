# Report 07a · Fitting the Agentic Factory design system into the inherited Angular front

Date: 2026-10-20. Analysis only: no file of the vault or of `bmad-ihm` was changed.
Sources opened: `inbox/design-system-agentic-factory.md` (the copy, "DS" below), the front's style files and templates (paths `bmad-ihm:frontend/...`), and the output of `uv run agf-method/scripts/resolve.py --artefact <type>` for the 14 types.
Limits: `bmad-ihm:frontend/node_modules` is not installed, so nothing about Angular Material's internal token names or defaults could be read; those points are marked « non vérifié ». The Grep and Glob tools were not available in this session; I used bounded `grep -rn` / `grep -rc` in the shell (reported as feedback). Part A1 of report 03 is not repeated.

## 1 · Token pipeline

How the front defines and consumes tokens (all under `bmad-ihm:frontend/src/`):

| Layer | File | What it is |
|---|---|---|
| Material theme | `styles.scss` (`mat.theme(...)` on `html`) | Generates `--mat-sys-*` from a generated palette (`styles/theme-colors.scss`, SCSS maps from `ng generate @angular/material:theme-color --primary-color=#1e40af`), typography families from `styles/tokens/typography.scss` (`$font-family-plain`), density 0, and overrides of `primary*` and `error*` roles with `var(--md-sys-color-*)`. `body` takes `--bmad-ground` as background and `--mat-sys-body-medium` as font. |
| Custom roles | `styles/tokens/colors.scss` | CSS custom properties on `:root`: Material-3-named roles (`--md-sys-color-primary`, `-on-primary`, `-primary-container`, `-surface`, `-on-surface`, `-on-surface-variant`, `-outline`, `-success*`, `-warning*`, `-error*`, `-tertiary-auditor*`, `-partial*`), neutral aliases (`--bmad-ground`, `--bmad-ground-2`, `--bmad-border`, `--bmad-border-strong`, `--bmad-text-secondary`), status aliases (`--bmad-status-draft … -done`, `-partially-approved`, `-approved`, `-validated`, `-not-validated`, each with an `-on` text token) and `--bmad-chain-state-*`. |
| Others | `styles/tokens/typography.scss` (`--md-sys-typescale-*`, 5 sizes, Inter + JetBrains Mono), `spacing.scss` (`--space-1..16`: 4, 8, 12, 16, 20, 24, 32, 40, 48, 64), `shape.scss` (`--md-sys-shape-corner-*`: 4, 8, 12, 16), `elevation.scss` (`--md-sys-elevation-1/2/4`, double diffuse shadows), `fonts.scss` (`@font-face`), `patterns.scss` (global `.bmad-*` classes: page head, KPI strip, pill, table, buttons) |
| Governance | `styles/tokens/tokens.md` | States that Material's own components keep following `--mat-sys-*`, while custom components use `--md-sys-*` / `--bmad-*`; dark mode not implemented. |

Consumption: 24 files and 215 references use `--md-sys-color-*` (most used: `on-surface-variant` 32, `primary` 31, `on-surface` 24, `surface` 17, `outline-variant` 13, `outline` 13, `primary-container` 9); 19 files use `--bmad-*`; 8 files use `--mat-sys-*`; 7 SCSS files use `--md-sys-shape-*`; 15 SCSS files contain `box-shadow` (7 of them through `--md-sys-elevation-*`); 14 declarations hard-code a `border-radius` of 10 to 16 px. Hard-coded hexadecimal colours remain in `features/about/about.component.scss` (68), `shared/components/change-request-form/` (13) and a few others, despite the rule in `colors.scss` that none should appear.
A latent defect worth knowing: roles that are used but not defined in the token files I opened (`--md-sys-color-outline-variant` 13 references, `-surface-container-low/-lowest/-high`, `-secondary-container`, `-tertiary`, `-tertiary-container`, `--md-sys-typescale-title-medium-size`) are probably expected from `mat.theme()`; whether it emits those names rather than `--mat-sys-*` is « non vérifié ». `markdown-polymorphic-renderer.component.scss` uses several of them.

Can the DS tokens replace the current values with no structural change? **Values yes, names and structure no.**
- The DS tokens are flat semantic names (`--ink`, `--ink-muted`, `--background`, `--surface`, `--line`, `--line-strong`, `--navy`, `--sun`, `--photon*`, `--red`, …), with no primary/on-primary/container pairs, no success/warning/error roles, no `outline`. The DS copy lists the tokens in tables but does not contain its `tokens.css` (bundle.css says "every value is a token from tokens.css"); the front would have to author that file from the tables (53 palette tokens, 17 type styles, 5 spacing, 4 radius, 3 border widths, 9 layout).
- A name collision with inverted meaning: current `--md-sys-color-surface` is the white card (`#ffffff`) over a tinted ground (`--bmad-ground`), while the DS `--background` is white and `--surface` is the warm panel (`#f5f3ed`). A blind swap by name would invert the layering.
- The current shape scale (4, 8, 12, 16) and the elevation tokens contradict the DS (radii 0/4/8/999, no shadows); the spacing scale has 10 steps against the DS's 5 (4, 8, 16, 32, 64): 12, 20, 24, 40 and 48 px have no DS equivalent.
- Typography is expressed as sizes only (`--md-sys-typescale-*-size`), the DS as complete `font` shorthands (`--text-body` etc., size / line-height / weight / family).

Smallest migration that works with the existing consumers: add a DS token file (new `styles/tokens/ds.scss`: the DS names, verbatim) and turn `colors.scss`, `typography.scss`, `shape.scss`, `spacing.scss`, `elevation.scss` into an alias layer that maps the old role names to DS tokens (`--md-sys-color-primary: var(--navy)`, `-on-surface: var(--ink)`, `-on-surface-variant: var(--ink-muted)`, `-outline: var(--line-strong)`, `-outline-variant: var(--line)`, `-surface: var(--background)`, error → `--red`, `--md-sys-elevation-*: none`, corner scale → 4/8). That compiles without touching the 24 consuming files, but leaves M3 vocabulary in the code. The clean option is to rename in the consuming files, which the rework of A1 (filters, detail, sidebar, renderer) forces anyway.
Files to change, minimum: `styles/tokens/colors.scss`, `typography.scss`, `spacing.scss`, `shape.scss`, `elevation.scss`, `fonts.scss`, `styles.scss` (the `mat.theme` overrides and the `body` rule), `styles/theme-colors.scss` (regenerate or delete), `styles/tokens/tokens.md`, `styles/patterns.scss` (shadows, 12 px radii, `.bmad-btn` 8 px radius and primary colour), `index.html` (font preloads). What breaks: everything Material renders with `--mat-sys-*` (primary derived from the new navy via the generated palette, so tones shift), the `colors.spec.ts` contrast test mentioned in `tokens.md` (not opened; names change), the 14 hard-coded radii and the 15 files with shadows, and the chip/KPI patterns in `patterns.scss` that rely on tinted violet, orange and amber (`tertiary-auditor`, `partial`, `warning`), which have no DS equivalent.

## 2 · Angular Material

Count of Material usage in the templates (`grep -rho` over `*.html`, non-spec) — the artefact pages and what they compose:

| Page / component | Material and CDK used (from templates and imports) |
|---|---|
| `app.component.html` | `mat-toolbar` ×1 |
| `features/artifacts/artifact-list/artifact-list.component.html` (27 hits) | `mat-form-field` ×5 + `matInput` ×4 + `mat-label` ×5, `mat-select` ×1 + `mat-option` ×1, `mat-paginator` ×1, `mat-icon` ×8, `mat-button` ×2, `mat-stroked-button` ×2, `matTooltip` ×3; filters are native checkboxes, the list is cards (no `mat-table`) |
| `features/artifacts/artifact-detail/` + `shared/components/app-shell/` | no Material in the shell template; the page composes the components below |
| `markdown-polymorphic-renderer.component.html` | `mat-accordion`, `mat-expansion-panel`, `mat-expansion-panel-header`, `mat-panel-title` (long documents only) |
| `frontmatter-sidebar.component.html` | `matTooltip` ×3 |
| `audit-trail-panel.component.html` | `mat-icon` ×2 (origin icon, expansion) plus `@angular/cdk/scrolling` import |
| `approval-cta-cluster` (to drop) | `matTooltip`, dialogs, snack bar |

Across the whole front (templates): `mat-icon` 21, `mat-form-field` 17 / `mat-label` 17 / `matInput` 13, `matColumnDef` 12 (tables are in `changes-list` and `system-logs`, both dropped), `matTooltip` 10, `mat-button` 10, `mat-stroked-button` 7, `mat-divider` 6, `mat-flat-button` 5, `mat-step` 4 (admin wizard), `mat-select` 4, `mat-dialog-*` 4, `mat-paginator` 3, `mat-progress-bar` 2, `mat-chip-listbox` 1 (2 options), `mat-card` 2, `mat-spinner` 1, `mat-toolbar` 1. No `mat-menu`, `mat-tabs` or `mat-sidenav`. TypeScript imports (non-spec): `material/button` 14, `dialog` 9, `snack-bar` 8, `icon` 7, `form-field` 7, `tooltip` 6, `input` 6, `select` 4, `paginator` 3, `table` 2, `cdk/overlay` 3, `cdk/a11y` 3, `cdk/scrolling` 1, `cdk/portal` 1, `cdk/layout` 1.
For agf-studio's read-only first release, what survives is small: toolbar (or a plain header), filter inputs and select, pagination or virtual scroll, tooltip, accordion, icons, buttons, plus the CDK parts already used.

Compatibility with the DS rules:

| Component | Borders not shadows | Radii 0/4/8/999 | No yellow status | Fonts | Focus ring navy 2 px | Verdict |
|---|---|---|---|---|---|---|
| `mat-button`, `-stroked`, `-flat` | flat button: has the `--md-sys-elevation-1` look only via `.bmad-btn`; Material buttons themselves: shadow tokens « non vérifié » | Material 20 default is a fully rounded shape (« non vérifié ») against DS `radius-sm` 4 px | n/a | follows `mat.theme` families | Material draws its own focus indicator (« non vérifié »); the global `:where(a, button, [tabindex]):focus-visible` in `styles.scss` already sets 2 px / 2 px offset, in the primary colour | themable with effort; the DS primary button is `sun` with `ink` text |
| `mat-form-field` + `matInput` + `mat-select` | overlay panel of the select has an elevation | DS inputs: `radius-sm`, `line-strong` border, height not given | n/a | ok | floating label and state layers differ from a plain bordered input | poor fit: heaviest component to theme, 17 form fields in the code, 5 in the kept list page |
| `mat-paginator` | n/a | n/a | n/a | ok | ok | functional but its select panel and label styles must be overridden; infinite scroll or CDK virtual scroll would replace it |
| `mat-expansion-panel` | the renderer already forces `box-shadow: none; border: 1px solid` (`markdown-polymorphic-renderer.component.scss`) | corner radius 12 px by default (« non vérifié ») | n/a | ok | ok | good fit after a border colour change |
| `mat-tooltip` | overlay elevation | n/a | n/a | ok | n/a | simple |
| `mat-icon` + Material Icons font | n/a | n/a | n/a | the DS says: Lucide-like outline icons, 1.5 px stroke, 16/20/24 px, never filled; `public/fonts/MaterialIcons.woff2` is a filled/rounded set | n/a | does not match the DS icon rule |
| `mat-dialog`, `mat-snack-bar` | elevation | 28 px default (« non vérifié ») | n/a | ok | n/a | needed only for dropped features today |
| `mat-chip` | n/a | pill (matches status badges, not `radius-sm` tags) | state colours are the selected-state tint | ok | ok | used once (a listbox filter) |
| `mat-table`, `mat-stepper`, `mat-card` | card elevation | 12 px | n/a | ok | ok | all in dropped screens |
| `mat-toolbar` | flat by default | none | n/a | ok | n/a | trivial to replace |

Three options:

| Option | Work | Risk | Cost (indicative, from the counts above) |
|---|---|---|---|
| A · Keep Material, theme it with the DS tokens | Alias layer (Q1) + theming overrides per component (button shape, form-field, select panel, paginator, expansion, tooltip) + Lucide icons replacing `mat-icon` | Material internals change between versions; overrides rely on token names I could not read; shadows and 28 px dialog radii leak back | Smallest start (days), but a long tail: the DS rule "borders, not shadows" fights the library on every overlay; keeps `@angular/material` and the M3 vocabulary |
| B · Keep the CDK for behaviour, write the visible components from the DS classes | Build `af-button`, field/search input, select/combobox, chip/tag, tooltip, accordion, side panel, pagination or virtual scroll, in standalone components with the DS `af-*` classes (bundle.css, translated to component CSS); keep `cdk/overlay`, `cdk/a11y`, `cdk/scrolling`, `cdk/layout`, `cdk/portal` (already imported 3 + 3 + 1 + 1 + 1 times); remove `@angular/material`, the generated palette, `mat.theme()` | Accessibility of the hand-written select and tooltip is yours (the CDK gives focus trap, listbox keys, overlay positioning, not the markup); more initial work | About ten small components for a read-only app; most of the 17 form fields, stepper, tables and dialogs disappear with the dropped screens. Medium (one to two weeks of front work, not measured) |
| C · Drop Material and the CDK entirely | As B plus own overlay, focus management and virtual scroll | Re-implements solved accessibility problems for no design gain: the CDK is unstyled | Highest; not recommended |

**Recommendation: B.** The product is a reader, so the Material components that survive are few; the ones that fight the DS most (form-field, select, dialog, paginator, icons, shadows) are exactly the ones to rewrite, and the DS's own deliverable is CSS classes (`af-btn`, `af-badge`, `af-kpi`, `af-stream`, `af-node`), not a Material theme. Do it as a staged move: introduce the DS token layer and the new components first, keep Material only on screens not yet rewritten, then remove it with the dropped admin and approval screens. This is a recommendation for the architect, who owns the decision.

## 3 · Fonts

Current state: `bmad-ihm:frontend/src/styles/fonts.scss` declares `Inter` (`/fonts/Inter-VariableFont.woff2`, weight 100–900), `JetBrains Mono` (`/fonts/JetBrainsMono-VariableFont.woff2`, 100–800) and `Material Icons`, with `font-display: swap` (block for icons); `index.html` preloads the three files. Files live in `bmad-ihm:frontend/public/fonts/` (Angular 20 serves `public/`, per `angular.json` and the comment in `fonts.scss`), with `LICENSE-Inter-OFL.txt`, `LICENSE-JetBrainsMono-OFL.txt` and `LICENSE-MaterialIcons.txt`. Sizes: Inter 85 KB, JetBrains Mono 15 KB, Material Icons 128 KB.
What the DS needs: Bricolage Grotesque (`display`, weights 200–800, file `fonts/BricolageGrotesque-Variable.woff2`), Hanken Grotesk (`sans`, 100–900, `fonts/HankenGrotesk-Variable.woff2`), JetBrains Mono (`mono`, 100–800, `fonts/JetBrainsMono-Variable.woff2`). The DS copy says to fetch them from the artifact with the Artifact tool's `read` and `path` `project/fonts/<file>`; the copy in the inbox does not contain the files.
The front therefore needs:
1. the two missing woff2 files (Bricolage, Hanken) placed in `frontend/public/fonts/` — to be fetched once through the Artifact tool by a person or session that has it, then committed (self-hosted: the existing "no third-party fetch" rule in `fonts.scss`);
2. the JetBrains Mono file: already present; the DS variable file has the same weight range (100–800), so the existing one can stay or be replaced by the DS's; whether the present 15 KB file covers the French set the DS requires (accents, « », `’`, `…`, `−`, U+00A0) is « non vérifié »;
3. one `@font-face` per family in `fonts.scss` with the DS family names and `font-display: swap`, and `--font-display`, `--font-sans`, `--font-mono` stacks exactly as in the DS table (`"Bricolage Grotesque", "Helvetica Neue", Arial, sans-serif` …);
4. update `index.html` preloads (Hanken and JetBrains Mono, probably also Bricolage; remove Inter and, if icons move to Lucide, Material Icons);
5. remove Inter and its licence file once nothing references it (`features/about/about.component.scss` still names `'Inter'`).
Licence open point to record:
- JetBrains Mono: `bmad-ihm:frontend/public/fonts/LICENSE-JetBrainsMono-OFL.txt` states "This Font Software is licensed under the SIL Open Font License, Version 1.1" with the project copyright line — verified from that file for the file now in the repository.
- Bricolage Grotesque and Hanken Grotesk: **non vérifié**. The DS copy gives no licence statement and the font files and any licence text are not available here. They are believed to be open-licence fonts, as the brief says, but the licence file must be obtained with the files and committed beside them (`LICENSE-<family>-OFL.txt`), and the exact licence of the specific variable builds the DS ships must be read from the files.
- Whether the DS's copies are the original upstream builds or modified builds (modified builds may carry a reserved-font-name condition under OFL) is « non vérifié ».
- The DS rule for Office embedding (static Regular/Bold) is irrelevant to the web front.

## 4 · Status badges

Statuses per type (`resolve.py --artefact <type>`, key `values.statuses`; initial status first; an empty transition list marks a terminal status):

| Type | Statuses (in order) | Terminal |
|---|---|---|
| feature | draft, validated, ready, in-progress, done, dropped | done, dropped |
| requirement | proposed, active, retired | retired |
| capability | draft, active, retired | retired |
| opportunity | new, exploring, parked, dropped | dropped |
| journey | draft, active, retired | retired |
| story, spike, bug | draft, ready, in-progress, blocked, done, dropped | done, dropped |
| kpi | draft, not-measurable, active, retired | retired |
| prd, design, experience, architecture | draft, active | active |
| product-glossary | active (initial) | active |

Distinct status words across the method (14): `active`, `blocked`, `done`, `draft`, `dropped`, `exploring`, `in-progress`, `new`, `not-measurable`, `parked`, `proposed`, `ready`, `retired`, `validated` (`draft` is the initial status of 11 types).
The same word means different things by type (`active` is "in force" for a requirement and "approved document" for the PRD; `done` for a feature is a validated outcome), so the mapping is by word with a type note, not by type.

Rule applied: the DS's `status-*` colours (photon, orange, red, ink, hollow) are roadmap health. Lifecycle states use neutral grounds from `background`, `surface`, `navy-tint`, ink tokens. Only `blocked` is the same meaning (needs a decision), so only it takes `red-tint` / `red`. The word is always written (DS: "the dot is a reminder, the word is the meaning"), in French, with the DS's sentence case and mono uppercase label. No yellow.

| Status | Family | Badge ground token | Badge text token | Dot / mark |
|---|---|---|---|---|
| draft, new, proposed, parked, not-measurable | À venir | `background`, ring 1 px `line` | `ink-muted` | hollow ring, `line-strong` |
| validated, ready | Prêt | `surface` | `ink` | filled dot, `navy` |
| exploring, in-progress, active (requirement, capability, journey, kpi, and the five living documents) | Actif | `navy-tint` | `ink` | filled dot, `navy` |
| blocked | Bloqué | `red-tint` | `red` | ✕ or filled dot, `red` (the one health colour, same meaning as `status-blocked`) |
| done | Terminé | `surface` | `ink` | ✓ in `ink` |
| retired, dropped | Retiré | `surface` | `ink-muted` | filled dot, `line-strong` |

Contrast per DS notes: `ink` on `surface` 9.4:1, `ink-muted` on `surface` 4.9:1 and on `background` 5.4:1, `red` on `red-tint` is stated as usable text (6.6:1 on white; on `red-tint` not stated); `ink` on `navy-tint` is stated readable (ratio not given). Differences between "Prêt", "Actif" and "Terminé" rest on the written word and a ✓, not on colour alone, which matches the DS rule; whether "Prêt" and "Actif" must be told apart at a glance is a UX decision. `in-progress` deliberately does not use `photon` although the DS lists `status-on-track` as "On track / in progress": photon says "healthy", which a lifecycle status does not claim. `done` stays neutral as in the DS. A non-DS badge radius: the DS badge CSS uses `radius-full` for status badges (`.af-badge`); field tags (Q5) are a separate component.

## 5 · Components the DS lacks

| Need | What the DS gives | Enough to design it? | Open question for the UX designer |
|---|---|---|---|
| Tag or chip for a frontmatter field | `af-badge` (mono 12 px uppercase, `radius-full`, 18 px line, `space-xs` padding); radius text says "Badges, inputs, buttons: `radius-sm`" and "status badges: `radius-full`" | Mostly: reuse the badge geometry with neutral grounds (`surface`, `navy-tint`, `line` ring) and `code` style for IDs | The DS is ambiguous on non-status tags (pill or 4 px). Colour of link-field chips by target type. Truncation and wrapping of long values |
| Side panel | `surface` ground, `radius-md`, `line` hairline, `space-md` padding (KpiTile/card rules), `h2` for titles | Yes | Width, whether it collapses, behaviour below 1366 px |
| Graph node and edge | `ArchNode`: box with `border: stroke solid <kind stroke>`, `surface` or tint fill, `radius-sm`, mono uppercase type label + 15 px bold name; connectors `stroke` 1.5 px in `ink`, solid = synchronous call, dashed = async; 12-column grid, left→right or top→bottom; zones as `surface` panels with a mono label | Shape, type scale and edges: yes. Colours: **no**. `ArchNode` has six kinds (agent, tool, data, human, platform, external) with fixed meanings (agents carry a photon on their corner; humans are pink); artefact types (feature, requirement, capability, journey, story …, living documents) do not map to them and reusing them would mislead (a "feature" shown as an agent) | The colour or mark for an artefact type (ChartStyle's categorical order is `navy, cyan, orange, pink, green, ink`, but `orange` is the at-risk mark); how node status is shown (a badge inside the node); what solid versus dashed means for links (the DS semantics are call versus event); selected, hovered and focused states; node size at 100+ nodes in the global graph; the layout algorithm (the DS says grid-based, flow directional) |
| Diff presentation | No diff style. Closest: positive/negative deltas (`photon-strong` on `photon-tint`, `red` on `red-tint`), `sun-tint` highlighter, `chart-band` | Partly. Added = `photon-tint` ground + `photon-strong` text, removed = `red-tint` ground + `red` text is technically usable (the DS says photon and red are distinct by lightness for colour-blind readers), but the DS says deltas are "judged, not directional", and `red` is « blocked »: a removed sentence is not bad | Whether to use judged colours at all; a neutral alternative (added: `navy-tint` with a `+` marker, removed: `surface` with strikethrough and a `−` marker); always add the marker, not colour alone; inline word-level versus line-level; code font for unified view; `sun-tint` for "changed line" |
| Timeline for history and decision log | `af-stream` row pattern (hairline-separated rows, name + owner), mono labels, fr-FR dates (`15/10/2026`, `14:30`), `radius-full` dots, `line` hairline | Mostly composable: a vertical `line` rule with `radius-full` dots, mono date label, `body` text, role in `ink-muted`, `StatusBadge`-like tag for the entry kind | Grouping by day or by commit; how to show a replaced decision linked to its successor; entry kinds (decision, question open/answered/dropped/moved) as neutral families; dates shown with or without time (the data has dates only, see report 03 B1) |
| Tree or list of artefacts by type | `af-stream` list sorted by a rule, `StreamRow` | A list: yes (hairline rows, name, owner, badge). A tree with expand/collapse: no rule | Tree versus grouped list; indentation, expand icon (Lucide chevron), count display with mono numbers; sort order (the DS sorts blocked → at risk → rest) |
| Also missing | Inputs (only the radius rule `radius-sm` and `line-strong` border), select, tooltip, tabs, dialog, toast, pagination, empty state, loading state, code block, callout, link style (navy per "Links"), table (rules only: `surface` headers, `line` rules, `radius-none` cells) | No | Specify each, or accept the minimum; a search field and a type/status filter are required by the list screen |

## 6 · Markdown rendering

Current renderer (`bmad-ihm:frontend/src/app/shared/components/markdown-polymorphic-renderer/markdown-polymorphic-renderer.component.scss` and `markdown-render.util.ts`):
- column `max-width: 880px`, body `--md-sys-typescale-body-medium-size` (14 px), `line-height: 1.6`;
- headings use the plain (Inter) family, weight 600, `line-height: 1.3`, top margin `--space-8`: h1 = `headline-large` (28 px), h2 = `title-large` (18 px), h3 = 14 px uppercase with 0.02em tracking, h4 = 14 px italic;
- inline `code`: mono at 0.9em on `primary-container` with `on-primary-container` text, 4 px radius; `pre` blocks: inverse (dark) background `--md-sys-color-on-surface` with light text, 8 px radius;
- tables: full width, `border-bottom: 1px solid var(--md-sys-color-outline)` on every cell, no header ground, sortable header decoration (⇅ ↑ ↓) when a table has more than 5 body rows;
- no `blockquote` rule (count 0 in the SCSS), so it falls back to the browser style; no rule for lists or `hr`;
- links: external ones coloured `--md-sys-color-primary` with a ↗; `FR\d+`/`NFR\d+` references in violet (`tertiary-auditor-container`) — BMAD-specific;
- headings h2 and h3 get a hover-revealed `#` anchor button; long documents (> 800 lines) become `mat-expansion-panel`s with `box-shadow: none; border: 1px solid outline`;
- a type badge on `primary-container`, and the change-proposal header with an impact chip on warning/error containers;
- the template contains emoji (`🔧`, `⚠️` in `markdown-polymorphic-renderer.component.html`), against the DS rule "no emoji".

Mapping to DS type styles:

| Markdown element | DS style | Notes |
|---|---|---|
| `# <id> · <title>` (first heading of every artefact, per `agf-method/conventions.md`) | `h1` (32 px / 1.15, 600, `display`) | `display` (48 px) is "page title of the roadmap site, one per page"; the artefact page also has the shell's breadcrumb, so `h1` is the likelier choice: UX to confirm |
| `##` section | `h2` (22 px / 1.25, 600, `display`) | the DS lists `h2` for "sub-sections, card titles" |
| `###` | no DS style. Candidates: `body-strong` (16 px, 600, `sans`) or `label` (12 px mono uppercase); the current 14 px uppercase h3 resembles `label` | open question; `####` has no style either |
| paragraphs, lists | `body` (16 px / 1.5, 400, `sans`) | larger than the current 14 px; line length must be capped (DS `content-max-w` is 1200 px, too wide for reading; no reading measure is given) |
| emphasis | `body-strong` | |
| inline code, IDs (`ftr-002`, `req-014#ac2`) | `code` (14 px / 1.5, `mono`) on `surface`, `ink` text | DS: "Agent, tool and model names appear in `code` style"; IDs are named in the type table: "IDs inline" |
| code blocks | `code` on `surface` with `line` hairline and `radius-md` | the DS has no dark code surface; the current inverse block would leave the system |
| tables | header row on `surface`, `line` rules, `radius-none` cells; text in `small` (14 px, "table cells") — but the Type section also says mono is for "tables" and `slide-table` is mono | contradiction inside the DS: artefact tables are prose-heavy (requirement statements), so sans is likelier; open question |
| blockquote | none | open question (e.g. `line-strong` left rule, `ink-muted`) |
| links | `navy` (DS Color: "Links, focus ring"), underlined behaviour not specified | |
| captions and sources | `small` / `slide-caption` in `ink-muted` | |
| status and type badges at the top | `label` / `af-badge` | replaces `md-render__type-badge` |
| emoji | none | remove from the template |

Also affected: the heading anchors, sortable-table decoration and expansion panels need non-Material, non-shadow styling under option B.

## What the UX designer should record as open questions

1. Tag shape for frontmatter fields: pill (`radius-full`) or 4 px (`radius-sm`)? The DS gives both for badges.
2. Do the six badge families of section 4 distinguish enough, in particular "Prêt" versus "Actif"; may `in-progress` use `photon` (the DS lists it under on-track) or must it stay neutral?
3. Colour or mark per artefact type in the graph and in lists, given that `ArchNode`'s six kinds do not apply and `orange` is reserved for at-risk.
4. Link semantics in the graph: what do solid and dashed edges mean for field links versus `id#dN` citations; direction and labels.
5. Diff: judged colours (`photon`/`red`) or neutral markers; word-level or line-level; always with `+`/`−` markers.
6. Timeline: grouping, successor links of replaced decisions, entry kinds, date precision (the data has dates without time).
7. Artefact list: tree or grouped list, sort order, filters and search field, empty and loading states (the DS has none).
8. Markdown: `h3`/`h4` styles, table font (sans `small` or mono), blockquote, reading measure, light code blocks.
9. Inputs, select, tooltip, tabs, pagination or virtual scroll, dialog and toast: not in the DS; define or limit.
10. Icons: Lucide (outline, 1.5 px) replacing Material Icons; which icons for artefact types and entry kinds.
11. Sun usage: the primary button is `sun` ("one per view"); which single primary action each screen has, and where `sun-tint` marks a highlighted row.
12. Where the Bpifrance logo and the lockup ("Agentic Factory" + photon) appear on a web app header; the DS describes decks and pages.
13. Language and format: fr-FR (decimal comma, `JJ/MM/AAAA`, no-break spaces) against the data's `AAAA-MM-JJ` dates.
14. Dark mode: none in the DS, none in the front.

## What the architect should decide

1. Option A, B or C for Material (recommendation: B, staged), and whether to keep the CDK pieces already in use.
2. Token naming: alias layer over the M3 names versus renaming the 24 consuming files to DS names; where `tokens.css` is authored since the copy lacks it; who keeps it in step with the published DS.
3. Whether to regenerate or delete `theme-colors.scss` and `mat.theme()` (depends on decision 1).
4. How the two missing font files are obtained and committed, and who records the Bricolage and Hanken licences (« non vérifié » here).
5. Icon strategy: Lucide as an npm package or inline SVGs; removal of `MaterialIcons.woff2`.
6. How the status mapping is carried: a front-side table keyed by status word and type, or a family field supplied by agf-method's `artefact.toml` (not present today; see feedback).
7. Graph library and whether it can render the DS node and edge styles (none in `package.json`).
8. What happens to `patterns.scss`, `tokens.md` and the `colors.spec.ts` contrast test (not opened) in the rewrite; keep a contrast test against the DS ratios.
9. Treatment of the DS ambiguities (radius of badges, table font) until the UX designer records them: a default so work can start.
10. Whether the exception to the company design system (cadrage §2.8) needs a recorded decision with a review date (see `design#q1` in `product-knowledge/DESIGN.md`).

## Feedback bullets

- 2026-10-20 · - · factory — The design-system copy lists tokens in tables and component CSS in `bundle.css`, but not `tokens.css` nor the three font files, so no runnable stylesheet exists; every `var(--ink)` in `bundle.css` is undefined until someone writes the token file — `inbox/design-system-agentic-factory.md` (section "bundle.css", « tokens.css » mentioned but absent) — publish `tokens.css` as text in the copy, and either the fonts or a note saying how to fetch them.
- 2026-10-20 · ? · factory — The design system contradicts itself in places that a front must settle: badges are `radius-sm` in the Radius table and `radius-full` in `.af-badge`; tables are `small` sans in the Type table and mono in the Type section and `slide-table`; `.af-badge--not-started` draws its ring with `box-shadow` although the principle is "no shadows"; `status-on-track` is described as "On track / in progress" — `inbox/design-system-agentic-factory.md` (sections Radius, Type, Principles, bundle.css, Tokens) — settle each in the DS, or list them as open points.
- 2026-10-20 · - · factory — The DS has no licence statement for Bricolage Grotesque and Hanken Grotesk and its copy contains no font file, so the licence of two of the three fonts cannot be verified from the vault — `inbox/design-system-agentic-factory.md` ("Font files") — add the licence text and the upstream source of each font file to the DS.
- 2026-10-20 · - · factory — The DS covers six components (ArchNode, Button, ChartStyle, KpiTile, StatusBadge, StreamRow) and no input, select, tooltip, tab, dialog, tree, timeline or diff, while a viewer of structured documents needs them — `inbox/design-system-agentic-factory.md` — decide whether the DS grows these or each product records its own.
- 2026-10-20 · ? · method — `resolve.py --artefact <type>` gives statuses and transitions as JSON (`values.statuses`, `values.transitions`), but nothing says which statuses are terminal, in force, in progress or withdrawn; a viewer must infer it from empty transition lists and from the prose of `conventions.md` — `uv run agf-method/scripts/resolve.py --artefact story`, `agf-method/conventions.md` ("Statuses and gates") — add a `kind` (initial, active, closed, withdrawn) per status in each `artefact.toml` so UIs do not hard-code it.
- 2026-10-20 · - · tooling — The Grep and Glob tools named in the brief were not available in this session, so I searched with bounded `grep -rn` / `grep -rc` in the shell; the first attempt also failed on an unquoted `--include=*.html` under zsh — shell calls recorded in this report's method, no file — make the search tools available to analysis sessions, or say in the brief which shell form to use.
- 2026-10-20 · ? · factory — The inherited front uses `--md-sys-color-outline-variant` (13 references), `-surface-container-*`, `-secondary-container`, `-tertiary*` and `--md-sys-typescale-title-medium-size`, none defined in `styles/tokens/*.scss`; whether `mat.theme()` provides them could not be checked because `node_modules` is not installed — `bmad-ihm:frontend/src/styles/tokens/colors.scss`, `bmad-ihm:frontend/src/app/shared/components/markdown-polymorphic-renderer/markdown-polymorphic-renderer.component.scss` — build the front once (`npm ci`) before the token rewrite and list the roles that resolve to nothing.
- 2026-10-20 · + · method — `resolve.py --artefact` ran for all 14 types in about 0.1 s each, exit 0, with `problems: []`, and the statuses are enough to build the badge mapping without reading any artefact — `uv run agf-method/scripts/resolve.py --artefact feature` — keep this output shape stable for the viewer.
