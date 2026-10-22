---
id: src-005
type: source
title: "Design system Agentic Factory"
status: active
template_version: 1
origin: document
dated: 2026-10-21
from: "inbox/design-system-agentic-factory.md"
sha256: "291664e9477987fa38258269a0c4ab3b4d8dd23ae024bbf6b59eb583198e8bab"
author: "responsable produit, Agentic Factory"
replaces: null
---

# src-005 · Design system Agentic Factory

## Résumé

### Ce que dit le document

- à préciser

### Pistes

- à préciser

### Questions ouvertes

- à préciser

## Texte promu

~~~text
# Design system Agentic Factory (copie de référence)

Copie, le 2026-10-20, du design system « Agentic Factory » publié comme artifact Claude (https://claude.ai/artifact/SVc3XYsNxyt4LmsM85qubg), déposée dans l'inbox pour que les agents puissent le lire. Le product owner d'agf-studio a décidé le 2026-10-20 de l'utiliser à titre exceptionnel à la place du design system de l'entreprise. Document de référence : il est cité `[document]`, jamais modifié ici.

## README du design system

Agentic Factory is a Bpifrance sub-brand: where agents are built, run and measured. It borrows the parent's sun and taupe, and adds one thing of its own — the photon, a green disc that stands for the agent at work.

## Principles

- **Sun is the parent, photon is ours, taupe does the talking.** Every color has one job; nothing doubles up.
- **Numbers first.** Lead with the figure, then the sentence that explains it.
- **One thing highlighted per view.** Everything is taupe and grey until it matters; then it gets the `sun` highlighter or the single `photon`.
- **Borders, not shadows.** Structure comes from `line` hairlines and `surface` panels. No drop shadows, gradients or glows.

## Brand architecture

- The lockup is "Agentic Factory" in Bricolage Grotesque 700, `ink`, followed by the `photon` disc sized to the x-height, like a full stop. Never recolor, outline or animate the photon.
- The Bpifrance logo appears on every deck and page — bottom-right on content slides; top-left on covers and closing slides, where it always sits on the `sun` panel — in its official colors, never redrawn or recolored. The sub-brand never sits inside the parent's logo space.
- `sun` is used as large fields (cover panel, section openers, the primary button), never as text, thin marks or KPI tiles.

## Content fundamentals

- **Every output is in French, locale fr-FR** — slides, pages, charts, labels, alt text, speaker notes. See *Locale — fr-FR* below.
- Voice: plain, factual, confident. « Nous » is the factory team; « vous » is the reader. No hype words, no emoji.
- Sentence case for titles and buttons (« Le temps de cycle baisse de 38 % », « Exporter en PDF »). Uppercase only for mono labels and eyebrows, accents kept (« À RISQUE », « ÉCHÉANCE »).
- Slide and chart titles are takeaways, not topics: « Les escalades ont augmenté après la panne du connecteur », not « Escalades ».
- Numbers carry a unit and a comparison: « 3,4 h de temps de cycle médian, −38 % vs T2 ».
- Agent, tool and model names appear in `code` style and are never translated.

## Locale — fr-FR

- **Language tag.** `lang="fr"` on every HTML root; `fr-FR` as the text language of every Office run, chart and document property, so proofing and number display follow French rules.
- **Numbers.** Decimal comma (`3,4`); thousands grouped with a no-break space (`12 480`); true minus sign (`−38 %`) and explicit plus for gains (`+18,2 %`). Round to what the audience decides on: `12 480`, not `12 479,6`.
- **Units and symbols** follow the number after a no-break space: `38 %`, `3,4 h`, `0,8 pt`, `1 250 €`, `14 M€`, `250 k€`. Currency after the amount, never before.
- **Dates and time.** Prose: `15 octobre 2026`; compact: `15 oct. 2026`; tables and fields: `15/10/2026` (`JJ/MM/AAAA` as the placeholder); ranges `15–22 oct. 2026`. Days and months in lowercase. Time in 24 h: `14 h 30` in prose, `14:30` in data. Weeks `S1`–`S52`, quarters `T1`–`T4`, half-years `S1 2026` only when no week appears nearby.
- **Punctuation.** No-break space before `:` `;` `?` `!` and inside « guillemets »; typographic apostrophe `’`; ellipsis `…`. Use U+00A0 (U+202F is missing from Hanken Grotesk and JetBrains Mono).
- **Fixed vocabulary.** Status words: *Non démarré*, *En bonne voie*, *À risque*, *Bloqué*, *Terminé*. Comparisons: « vs T2 », « vs l'an dernier ». Decisions: « Décisions attendues ». Next steps: « Prochaines étapes » with *Action · Porteur · Échéance*.
- **Charts.** Tick and value labels use the fr-FR format (`0,5`, `1 000`); month axis labels abbreviated `janv. févr. mars avr. mai juin juil. août sept. oct. nov. déc.`.
- **Sorting** follows French collation (accents ignored at first level).

## Color

- Ground `background`, panels `surface`, text `ink`, secondary text `ink-muted` (never lighter), hairlines `line`, meaningful borders `line-strong`.
- `sun` is a field; text on it is `ink` (7.0:1). `sun-tint` is the highlighter: chart bands, a highlighted row, a callout ground.
- `photon` is the signature and the positive color: the disc in the lockup and on agent nodes, the callout dot in a chart, on-track dots and progress bars, the marker of a good delta. Never text — use `photon-strong` for green words and numbers, on `photon-tint` or `surface`.
- Status never uses yellow: *En bonne voie* `status-on-track` (photon green), *À risque* `status-at-risk` (orange), *Bloqué* `status-blocked` (red), *Terminé* `status-done` (ink), *Non démarré* `status-not-started` (hollow). Always with the word or icon. Badges pair `*-tint` grounds with `photon-strong`, `orange-strong`, `red` or `ink` text.
- Deltas are judged, not directional: good in photon green (disc + `photon-strong` number), bad in `red`.
- Secondary palette from Bpifrance: `navy`, `cyan`, `orange`, `pink`, `green`, `red`, each with a `*-tint`. `cyan` and `orange` are marks only; their text versions are `cyan-strong` and `orange-strong`.
- Focus ring: 2px `navy`, 2px offset.

## Type

- Bricolage Grotesque (`display`) for titles only; Hanken Grotesk (`sans`) for everything you read, quotes included; JetBrains Mono (`mono`) for numbers, KPIs, tables, ticks, labels and code.
- Slides use the `Slides 1920×1080` styles (`slide-headline` 46px, `slide-body` 22px); screens use the `Screen` styles (`h1` 32px, `body` 16px, `kpi-value` 40px mono).
- Office: use the brand families by name and embed static Regular (400) and Bold (700) instances of each in the file (Bricolage at `opsz` 96, `wdth` 100). Fallback only where embedding is impossible: Arial for Bricolage and Hanken, Consolas for JetBrains Mono.

## Layout & spacing

- Slides: 1920×1080, margins `margin-top` 96, `margin-x` 120, `margin-bottom` 84, 12 columns, `gutter` 24. Source line in `slide-caption` inside the bottom margin, Bpifrance logo bottom-right.
- Spacing steps only: `space-xs` 4, `space-sm` 8, `space-md` 16, `space-lg` 32, `space-xl` 64.
- Radii: `radius-none` for data, `radius-sm` for buttons and nodes, `radius-md` for cards, `radius-full` for the photon, dots and status badges. The round shapes echo the parent's dots.
- Roadmap site content column is `content-max-w` 1200px.

## By deliverable

- **Architecture schemas** — `ArchNode` boxes colored by kind (`arch-*` strokes, `arch-*-fill` grounds, a notch brighter than the palette); agents carry a photon on their corner. Connectors `stroke` in `ink` (solid = call, dashed = async). Zones as `surface` panels with a mono label.
- **Executive summary** — eyebrow + takeaway headline, 3–4 `KpiTile`s on `surface`, one chart in `ChartStyle`, then « Décisions attendues » with `StatusBadge`s.
- **General presentations** — cover, closing and section openers carry a `sun` field; content slides on `background`, one idea per slide.
- **Deck cover and closing slide** (`assets/Slides`) — one split layout for both ends of a deck:
  - **Sun panel on the left**, full height and bleeding off the top, bottom and left edges, 736px wide on a 1920 × 1080 slide (5.1 in on 13.33 in, ≈ 38%). The Bpifrance logo sits on it, top-left at 90 × 80px, 290px wide.
  - **Right side** on `background` with the 24px `line` dot grid. Nothing crosses the panel edge.
  - **Cover:** on the panel, top to bottom: logo, lockup (Bricolage 700, ~38px), mono eyebrow (meeting · instance), title in `display` 700 at ~46px (two lines max), subtitle in `sans`, date `JJ/MM/AAAA` in mono. The factory-line illustration fills the right side and bleeds off the right edge.
  - **Closing:** the panel carries the logo and the `hello` agent, centred. On the right: « Échange » in `display` 700 at ~86px, the next meeting line in `ink-muted`, the contact in mono, the lockup small at the bottom.
  - **Text on the panel is `ink` only** (6.9:1 on `sun`); `ink-muted` falls to 3.6:1 there and is not allowed. Never place `KpiTile`s, badges or charts on the panel.
- **Roadmap website** — `StreamRow` list sorted blocked → at risk → rest, `KpiTile` strip on top, status legend always visible.

## Iconography

No icon set ships yet. Use a 1.5px-stroke outline set (Lucide is the closest match) at 16/20/24px in `ink` or `ink-muted`; never filled, never emoji, never 3-D. Status icons: ● en bonne voie, ▲ à risque, ✕ bloqué, ✓ terminé.

## Illustration

- **Style.** Finished isometric technical drawing (30°): `ink` outlines at the `stroke` width (1.5px), faces on `background` and `surface`, one warm tone on the shade side. No hatching, gradients, glows or drop shadows. Nothing may read as a draft: no sticky notes, handwriting or red corrections.
- **The agent.** A rounded capsule that always hovers (its ground shadow is `ink` at 14% opacity), with floating hands and no arms. Its porthole eye has a `surface` bezel, a `seq-6` sheen and a white glint; the eye itself is a `photon` disc, the only green in any illustration. Agents are helpers: they assemble, inspect, carry and celebrate, never do heavy labour, never look anxious or angry.
- **Moods** (`assets/Agents`): rest, hello, thinking, happy, presenting, celebrate, idle, oops. Mood comes from lids, gaze, hands, a few degrees of tilt and hover height; the disc is never reshaped or recoloured. Props and marks (thought bubble, pointer, rays, drop) are drawn in `ink` only.
- **Main visual** (`assets/Illustrations`): the factory line. An agent drops a ticket from the kanban board onto the belt; a feature-branch rail lifts work up for coding and back down to main; an agent explains the code to a rubber duck at the test gate; releases leave in versioned containers. The git graph is painted on the floor, `navy` for main, `cyan` for the feature branch, merge and release commits filled.
- **Accents.** The rubber duck is the one place `sun` appears as a small mark, with an `orange` beak. No other colour enters an illustration.
- **Data.** Illustrations never carry real figures. Boxes may show a chart glyph in the `ChartStyle` rules (`chart-context` bars, one `ink` bar) as decoration. Never place an agent on a chart or a `KpiTile`.
- **Placement.** Web hero: `background` with a 24px `line` dot grid, lockup top-left, the illustration bleeding off the right. Deck cover: the illustration sits on the dot grid right of the `sun` panel, bleeding off the right edge, never over the panel. Closing slide: the `hello` agent centred on the `sun` panel. Content slides: at most one agent, top-right, outside the data area.
- **Files.** SVG for the web and docs (mono labels fall back to Consolas where JetBrains Mono is not installed); transparent PNG at 2× for Office.

---


## Tokens (api/tokens.md)

# Tokens

Every token of the system, a section per group: Surfaces — 2 tokens; Text — 2 tokens; Charts — 3 tokens; Palette ramps and brand — 53 tokens; Type styles, families, font files; Spacing — 5 tokens; Radius — 4 tokens; Layout — 9 tokens; Border width — 3 tokens.

## Color · Surfaces

### Use

```css
/* any surface that loads tokens.css or components/bundle.css */
color: var(--background);
/* a surface with no stylesheet (a slide): the light value */
```

### Tokens (2)

| token | light | usage |
| --- | --- | --- |
| `background` | #ffffff | Page and slide ground. |
| `surface` | #f5f3ed | Warm panel: KPI tiles, table headers, cards, diagram zones. From the Bpifrance template. ink 9.4:1, ink-muted 4.9:1 on it. |

## Color · Text

### Use

```css
/* any surface that loads tokens.css or components/bundle.css */
color: var(--ink);
/* a surface with no stylesheet (a slide): the light value */
```

### Tokens (2)

| token | light | usage |
| --- | --- | --- |
| `ink` | #4b3c3c | Bpifrance taupe. All text, headlines, highlighted chart data, diagram strokes. 10.4:1 on background, 9.4:1 on surface, 7.0:1 on sun. |
| `ink-muted` | #6e6a5f | Secondary text: captions, labels, axis titles, sources. 5.4:1 on background, 4.9:1 on surface. |

## Color · Charts

### Use

```css
/* any surface that loads tokens.css or components/bundle.css */
color: var(--chart-context);
/* a surface with no stylesheet (a slide): the light value */
```

### Tokens (3)

| token | light | usage |
| --- | --- | --- |
| `chart-context` | #c7c0b5 | Chart data that is context, not the point. Below 3:1 by design: the highlight carries the message. |
| `chart-highlight` | #4b3c3c | The data that matters (bars, the main line). |
| `chart-band` | #fff2bf | Highlighter band behind the key period or category. |

## Color · Palette ramps and brand

### Use

```css
/* any surface that loads tokens.css or components/bundle.css */
color: var(--line);
/* a surface with no stylesheet (a slide): the light value */
```

### Tokens (53)

| token | light | usage |
| --- | --- | --- |
| `line` | #e3dfd5 | Hairlines: dividers, table rules, card outlines. Decorative only. |
| `line-strong` | #8c857a | Borders that carry meaning: inputs, hollow 'not started' marks. 3.7:1 on background, 3.3:1 on surface. |
| `sun` | #ffcd00 | Parent color (Bpifrance yellow). Large fields: covers, section openers, the primary button. Never text, never a data mark (1.5:1 on white); ink reads on it at 7.0:1. |
| `sun-tint` | #fff2bf | The highlighter: chart band behind the period that matters, highlighted table row, callout ground. |
| `photon` | #69cd59 | Agentic Factory signature and the positive color: the photon after the name, on-track status dots and progress bars, positive deltas' marker, the agent dot in diagrams, one callout per chart. Never text (2.0:1) — its text version is photon-strong. Distinct from red by lightness (3.3:1), so on track vs blocked survives colorblindness. |
| `photon-tint` | #eaf8e8 | Ground of on-track badges and positive callouts. |
| `photon-strong` | #317c25 | Photon green at text strength: on-track badge labels, positive deltas. 4.7:1 on photon-tint and surface, 5.2:1 on white. |
| `navy` | #1d418a | Bpifrance secondary. Links, focus ring, first chart series. 9.7:1 on background. |
| `navy-tint` | #dfe4ef | Light ground of navy: badges, bars in roadmaps, node fills. ink and navy read on it. |
| `cyan` | #00a3e0 | Bpifrance secondary. Second chart series; a mark only (2.9:1) — text uses cyan-strong. |
| `cyan-tint` | #dbf2fb | Light ground of cyan: badges, bars in roadmaps, node fills. ink and cyan-strong read on it. |
| `orange` | #ea7700 | Bpifrance secondary. At-risk status mark, third chart series. Mark only (2.9:1, kept exact from source; always paired with a word) — text uses orange-strong. |
| `orange-tint` | #fcecdb | Light ground of orange: badges, bars in roadmaps, node fills. ink and orange-strong read on it. |
| `pink` | #c83764 | Bpifrance secondary. Fourth chart series; people (human-in-the-loop) in diagrams. 5.0:1. |
| `pink-tint` | #f7e3e9 | Light ground of pink: badges, bars in roadmaps, node fills. ink and pink read on it. |
| `green` | #10833b | Bpifrance secondary. Fifth chart series only — status and positive values use photon, not this green. |
| `green-tint` | #deeee4 | Light ground of green: badges, bars in roadmaps, node fills. ink and green read on it. |
| `red` | #af282c | Bpifrance secondary. Blocked status, bad deltas. 6.6:1, usable as text. |
| `red-tint` | #f4e1e1 | Light ground of red: badges, bars in roadmaps, node fills. ink and red read on it. |
| `cyan-strong` | #00729d | Cyan at text strength (4.6:1+): cyan labels and data-store nodes. |
| `orange-strong` | #a75500 | Orange at text strength (4.6:1+): at-risk text and badge labels. |
| `status-on-track` | #69cd59 | On track / in progress. With the word or ●. |
| `status-at-risk` | #ea7700 | At risk. With the word or ▲. |
| `status-blocked` | #af282c | Blocked — needs a decision. With the word or ✕. |
| `status-done` | #4b3c3c | Done. Neutral so live work stands out. With ✓. |
| `status-not-started` | #8c857a | Not started: hollow ring. |
| `arch-agent` | #379827 | Agents: node stroke (3.3:1 on its fill, 3.7:1 on white); a photon disc marks each agent. |
| `arch-agent-fill` | #e4f8e1 | Agents: node fill. Labels on it stay in ink. |
| `arch-tool` | #2053ba | Tools, MCP servers, skills: node stroke (≥3:1 on its fill and on white). Slightly brighter than the palette color so diagrams read lively. |
| `arch-tool-fill` | #dde6f8 | Tools, MCP servers, skills: node fill. Labels on it stay in ink. |
| `arch-data` | #0085b6 | Data stores, knowledge, memory: node stroke (≥3:1 on its fill and on white). Slightly brighter than the palette color so diagrams read lively. |
| `arch-data-fill` | #d6f2fc | Data stores, knowledge, memory: node fill. Labels on it stay in ink. |
| `arch-human` | #d2416e | People and approvals (human-in-the-loop): node stroke (≥3:1 on its fill and on white). Slightly brighter than the palette color so diagrams read lively. |
| `arch-human-fill` | #fbe0e9 | People and approvals (human-in-the-loop): node fill. Labels on it stay in ink. |
| `arch-platform` | #4b3c3c | Runtime, orchestration, infra: stroke; fill arch-platform-fill. |
| `arch-platform-fill` | #f5f3ed | Platform node fill. |
| `arch-external` | #6e6a5f | Third-party systems: dashed stroke on background. |

| ramp | steps | first → last (light) |
| --- | --- | --- |
| `seq-*` | 1, 2, 3, 4, 5, 6, 7 | #f5f3ed → #4b3c3c |
| `div-*` | 1, 2, 3, 4, 5, 6, 7, 8, 9 | #af282c → #1d418a |

## Type

Use the named styles; no literal px.

### Use

```css
font: var(--text-slide-display);            /* with tokens.css */
font-family: var(--font-display);   /* the family alone */
```

### Styles

| style | CSS | size / line | weight | family | usage |
| --- | --- | --- | --- | --- | --- |
| `slide-display` | `.slide-display`, `--text-slide-display` | 64px / 1.05 | 700 | `display` | Title slides and section openers. One per slide. |
| `slide-headline` | `.slide-headline`, `--text-slide-headline` | 46px / 1.1 | 600 | `display` | Slide title — write it as the takeaway sentence. |
| `slide-section` | `.slide-section`, `--text-slide-section` | 40px / 1.1 | 600 | `display` | Section header slides. |
| `slide-lead` | `.slide-lead`, `--text-slide-lead` | 26px / 1.35 | 400 | `sans` | Subtitle or the lead paragraph under a headline. |
| `slide-body` | `.slide-body`, `--text-slide-body` | 22px / 1.4 | 400 | `sans` | Body copy and bullets on slides. |
| `slide-eyebrow` | `.slide-eyebrow`, `--text-slide-eyebrow` | 17px / 1.2 | 500 | `mono` | Kicker above a headline, uppercase, color-muted. |
| `slide-caption` | `.slide-caption`, `--text-slide-caption` | 16px / 1.35 | 400 | `sans` | Sources, footnotes, chart notes; color-muted. |
| `slide-table` | `.slide-table`, `--text-slide-table` | 16px / 1.4 | 400 | `mono` | Tables and numeric cells on slides. |
| `display` | `.display`, `--text-display` | 48px / 1.05 | 700 | `display` | Page title of the roadmap site; one per page. |
| `h1` | `.h1`, `--text-h1` | 32px / 1.15 | 600 | `display` | Section titles. |
| `h2` | `.h2`, `--text-h2` | 22px / 1.25 | 600 | `display` | Sub-sections, card titles. |
| `body` | `.body`, `--text-body` | 16px / 1.5 | 400 | `sans` | Body copy. |
| `body-strong` | `.body-strong`, `--text-body-strong` | 16px / 1.5 | 600 | `sans` | Emphasis inside body; labels of controls. |
| `small` | `.small`, `--text-small` | 14px / 1.45 | 400 | `sans` | Secondary text, table cells, helper text. |
| `label` | `.label`, `--text-label` | 12px / 1.3 | 500 | `mono` | Uppercase labels: badges, eyebrows, axis titles, node types. |
| `kpi-value` | `.kpi-value`, `--text-kpi-value` | 40px / 1 | 500 | `mono` | The number in a KPI tile. Tabular mono so values align. |
| `code` | `.code`, `--text-code` | 14px / 1.5 | 400 | `mono` | Code, IDs, model and agent names inline. |

### Families

| family | CSS variable | stack |
| --- | --- | --- |
| `display` | `--font-display` | `"Bricolage Grotesque", "Helvetica Neue", Arial, sans-serif` |
| `sans` | `--font-sans` | `"Hanken Grotesk", "Helvetica Neue", Arial, sans-serif` |
| `mono` | `--font-mono` | `"JetBrains Mono", SFMono-Regular, Consolas, monospace` |

### Font files

Fonts: one file per family is enough (below: the upright face nearest regular weight; bold and italic synthesize). Fetch it as the fetch column says (Artifact tool `read`, that id or path as `path`) and upload it as an asset where you use it (`publish`, `file_path`, `asset:true`) — HTML/CSS: an `@font-face { font-family: "<family>"; src: url(<uploaded>) }` rule; a Slides deck: write `fonts/<id>` = `{"family":"<family>","src":"<the url the upload returned>"}`. `tokens.css` carries the `@font-face` rules for a page that inlines it and names each family by the CSS variable below.

| family | file | fetch | CSS | Slides `fonts/<id>` |
| --- | --- | --- | --- | --- |
| Bricolage Grotesque | `fonts/BricolageGrotesque-Variable.woff2` (weight 200 800) | `read` the file with `project/` in front | `var(--font-display)` | `bricolage-grotesque` |
| Hanken Grotesk | `fonts/HankenGrotesk-Variable.woff2` (weight 100 900) | `read` the file with `project/` in front | `var(--font-sans)` | `hanken-grotesk` |
| JetBrains Mono | `fonts/JetBrainsMono-Variable.woff2` (weight 100 800) | `read` the file with `project/` in front | `var(--font-mono)` | `jetbrains-mono` |

## Spacing

### Use

```css
padding: var(--space-xs);
```

### Tokens (5)

| token | value | usage |
| --- | --- | --- |
| `space-xs` | 4px | Icon-to-label gap, badge padding. |
| `space-sm` | 8px | Gaps inside a component; stacked label and value. |
| `space-md` | 16px | Card padding on screen; gap between related items. |
| `space-lg` | 32px | Between groups; KPI tile padding on slides; blueprint grid pitch. |
| `space-xl` | 64px | Between slide regions; page sections on the roadmap site. |

## Radius

### Use

```css
/* var(--radius-none) */
```

### Tokens (4)

| token | value | usage |
| --- | --- | --- |
| `radius-none` | 0px | Added. Chart bars, table cells, slide blocks — the default for data. |
| `radius-sm` | 4px | Badges, inputs, buttons, diagram nodes. |
| `radius-md` | 8px | Cards, KPI tiles, panels. The largest radius in the system. |
| `radius-full` | 999px | Discs and pills: the photon, status dots, status badges. |

## Layout

### Use

```css
/* var(--slide-w) */
```

### Tokens (9)

| token | value | usage |
| --- | --- | --- |
| `slide-w` | 1920px | Slide canvas width (16:9). |
| `slide-h` | 1080px | Slide canvas height. |
| `margin-top` | 96px | Slide top safe margin. |
| `margin-x` | 120px | Slide left/right safe margin. |
| `margin-bottom` | 84px | Slide bottom safe margin (footer/source line sits inside it). |
| `grid-cols` | 12 | Columns of the slide and page grid. |
| `gutter` | 24px | Gap between grid columns. |
| `gallery-chart-h` | 220px | Height of a small-multiple chart in a chart grid. |
| `content-max-w` | 1200px | Added. Max width of the roadmap site's content column. |

## Border width

### Use

```css
/* var(--hairline) */
```

### Tokens (3)

| token | value | usage |
| --- | --- | --- |
| `hairline` | 1px | Added. Dividers and outlines in color-grid. |
| `stroke` | 1.5px | Added. Diagram node outlines, connectors, icons. |
| `focus` | 2px | Focus ring width: navy, 2px offset. |

## Composant ArchNode

Architecture node is the building block of logical architecture schemas: a typed box for each part of the factory.

Markup: `.af-node.af-node--agent|--tool|--data|--human|--platform|--external` with `.af-node__type` (the kind, uppercase) and `.af-node__name`.

- The consumer provides kind and name; keep names to two or three words.
- Color = kind, always the same (stroke `arch-*`, fill `arch-*-fill`, labels always `ink`): agents `arch-agent` (with a photon disc on the corner — agents are where the factory's energy is), tools `arch-tool`, data `arch-data`, people `arch-human`, platform `arch-platform`, third parties `arch-external` (dashed).
- Connectors: `stroke` width in `ink`, solid arrow = synchronous call, dashed = async event. Label the edge in mono uppercase only when the verb isn't obvious.
- Lay diagrams on the 12-column grid, flow left→right (request) or top→bottom (layers). Group zones with a `line` hairline box or a `surface` zone and a mono label — never a colored background.
- In Mermaid, map kinds to `classDef` with the same fill/stroke tokens.

## Composant Button

Button triggers an action on the roadmap site or any internal tool.

Markup: `<button class="af-btn af-btn--primary">` for the single main action per view; plain `.af-btn` for the rest.

- The consumer provides a verb-first label in sentence case (« Exporter en PDF »).
- Primary is `sun` with an `ink` label (7.0:1) — the parent brand's signature move. One per view.
- Focus: 2px `navy` outline, 2px offset — do not remove it.

## Composant ChartStyle

Chart style is the house rule set for every chart in decks, docs and the roadmap site.

- Title = the takeaway sentence (`h2` / `slide-headline`), subtitle = metric and unit in `ink-muted`.
- Context data in `chart-context`; the data that matters in `chart-highlight` (taupe); a `chart-band` (sun-tint) behind the period or category that matters. One `photon` disc marks the single callout value, with the number in mono.
- Categories when needed, in this order: `navy`, `cyan`, `orange`, `pink`, `green`, `ink`; `*-tint` for a lighter second shade. Label directly — no legend when labels fit.
- Never `sun` or `photon` as bars or lines: both are below 3:1 on white.
- Status charts use `status-*` plus a label; heatmaps `seq-*`, above/below-target maps `div-*`.
- Gridlines `line`, horizontal only; no borders, 3-D or gradients; bars square (`radius-none`).
- Ticks and values in JetBrains Mono, fr-FR format (`0,5`, `1 000`, `38 %`); axis titles in Hanken Grotesk.
- The consumer provides the data, the takeaway title and the source line (`slide-caption`).

## Composant KpiTile

KPI tile shows one metric: an uppercase label, a large value in JetBrains Mono and its change.

Markup: `.af-kpi` containing `.af-kpi__label`, `.af-kpi__value` and `.af-kpi__meta` with an `.af-delta--good|--bad|--flat`.

- The consumer provides label, value with unit, delta and comparison period (« vs T2 »), all in fr-FR format.
- Tiles always sit on `surface`, never on `sun`.
- Delta color follows judgment, not direction: a cycle time going down is `--good`. Good values are photon green — a photon disc plus the number in `photon-strong`; bad values are `red`. The arrow shows direction.
- Three to four tiles per row; lead with the headline metric; on slides scale padding to `space-lg`.
- Round to what the audience decides on: 12 480, not 12 479,6. Decimal comma, no-break space before the unit or %.

## Composant StatusBadge

Status badge marks the state of a stream, milestone or KPI with a dot and an uppercase word.

Markup: `<span class="af-badge af-badge--at-risk"><span class="af-badge__dot"></span>À risque</span>`. Modifiers: `--not-started`, `--on-track`, `--at-risk`, `--blocked`, `--done`.

- The consumer provides the word, in French: *Non démarré*, *En bonne voie*, *À risque*, *Bloqué*, *Terminé*. Always write it: the dot is a reminder, the word is the meaning.
- Colors: on track `photon` (label `photon-strong` on `photon-tint`), at risk `orange`, blocked `red`, done `ink`, not started hollow `line-strong`. The light photon and the dark red differ in lightness (3.3:1), so on track and blocked stay distinct for colorblind readers. Yellow is never a status.
- Use the same six states everywhere: roadmap site, exec summary, stream slides.
- `--done` is neutral on purpose; finished work should not compete with live work.
- Don't invent extra states or colors; « en pause » is `--not-started` with a note.

## Composant StreamRow

Stream row summarises one roadmap stream: name and owner, progress bar, status badge.

Markup: `.af-stream` with `.af-stream__name` (+ `.af-stream__owner`), `.af-progress > .af-progress__bar` (set `width` and `--af-progress` to the matching `status-*` token) and an `.af-badge`.

- The consumer provides name, owner, milestones done/total (« 5 jalons sur 7 ») and status, in French. Progress = milestones done ÷ total, not effort spent.
- The bar color always matches the badge. Sort rows: blocked, at risk, then the rest.
- On slides, reuse the same row at `slide-body` size rather than drawing a new Gantt.

## bundle.css (classes des composants)

```css
/* Agentic Factory — component styles. Every value is a token from tokens.css. */
.af-root{font-family:var(--font-sans);color:var(--ink);background:var(--background)}

/* Photon: the signature disc */
.af-photon{display:inline-block;width:.32em;height:.32em;border-radius:var(--radius-full);background:var(--photon);vertical-align:baseline;margin-left:.06em}

/* Status badge */
.af-badge{display:inline-flex;align-items:center;gap:6px;padding:2px 10px 2px 8px;border-radius:var(--radius-full);font-family:var(--font-mono);font-size:12px;line-height:18px;font-weight:500;letter-spacing:.04em;text-transform:uppercase;background:var(--surface);color:var(--ink);white-space:nowrap}
.af-badge__dot{width:8px;height:8px;border-radius:var(--radius-full);background:currentColor;flex:none}
.af-badge--not-started{background:var(--background);box-shadow:inset 0 0 0 1px var(--line);color:var(--ink-muted)}
.af-badge--not-started .af-badge__dot{background:transparent;box-shadow:inset 0 0 0 1.5px var(--status-not-started)}
.af-badge--on-track{background:var(--photon-tint);color:var(--photon-strong)}
.af-badge--on-track .af-badge__dot{background:var(--status-on-track)}
.af-badge--at-risk{background:var(--orange-tint);color:var(--orange-strong)}
.af-badge--at-risk .af-badge__dot{background:var(--status-at-risk)}
.af-badge--blocked{background:var(--red-tint);color:var(--red)}
.af-badge--done{background:var(--surface);color:var(--ink)}

/* KPI tile */
.af-kpi{display:flex;flex-direction:column;gap:var(--space-sm);padding:var(--space-md);background:var(--surface);border-radius:var(--radius-md);min-width:0}
.af-kpi__label{font-family:var(--font-mono);font-size:12px;line-height:16px;font-weight:500;letter-spacing:.06em;text-transform:uppercase;color:var(--ink-muted)}
.af-kpi__value{font-family:var(--font-mono);font-size:40px;line-height:1;font-weight:500;letter-spacing:-.02em;color:var(--ink)}
.af-kpi__meta{display:flex;align-items:baseline;gap:var(--space-sm);font-size:14px;line-height:20px;color:var(--ink-muted)}
.af-delta{font-family:var(--font-mono);font-weight:500}
.af-delta--good{color:var(--photon-strong)}
.af-delta--good::before{content:"";display:inline-block;width:.6em;height:.6em;border-radius:var(--radius-full);background:var(--photon);margin-right:.35em;vertical-align:.02em}
.af-delta--bad{color:var(--red)}
.af-delta--flat{color:var(--ink-muted)}

/* Architecture node */
.af-node{display:inline-flex;flex-direction:column;gap:2px;padding:var(--space-sm) var(--space-md);border:var(--stroke) solid var(--af-node-stroke,var(--arch-platform));background:var(--af-node-fill,var(--surface));border-radius:var(--radius-sm);min-width:140px;position:relative}
.af-node__type{font-family:var(--font-mono);font-size:11px;line-height:14px;font-weight:500;letter-spacing:.08em;text-transform:uppercase;color:var(--ink)}
.af-node__name{font-size:15px;line-height:20px;font-weight:600;color:var(--ink)}
.af-node--agent{--af-node-stroke:var(--arch-agent);--af-node-fill:var(--arch-agent-fill)}
.af-node--agent::after{content:"";position:absolute;top:-6px;right:-6px;width:12px;height:12px;border-radius:var(--radius-full);background:var(--photon)}
.af-node--tool{--af-node-stroke:var(--arch-tool);--af-node-fill:var(--arch-tool-fill)}
.af-node--data{--af-node-stroke:var(--arch-data);--af-node-fill:var(--arch-data-fill)}
.af-node--human{--af-node-stroke:var(--arch-human);--af-node-fill:var(--arch-human-fill)}
.af-node--platform{--af-node-stroke:var(--arch-platform);--af-node-fill:var(--arch-platform-fill)}
.af-node--external{--af-node-stroke:var(--arch-external);--af-node-fill:var(--background);border-style:dashed}

/* Roadmap stream row */
.af-stream{display:grid;grid-template-columns:minmax(160px,1.2fr) 3fr auto;align-items:center;gap:var(--space-md);padding:var(--space-md) 0;border-bottom:var(--hairline) solid var(--line)}
.af-stream__name{font-weight:600;font-size:16px;line-height:22px}
.af-stream__owner{display:block;font-size:14px;line-height:20px;font-weight:400;color:var(--ink-muted)}
.af-progress{position:relative;height:8px;background:var(--line);border-radius:var(--radius-full);overflow:hidden}
.af-progress__bar{position:absolute;inset:0 auto 0 0;border-radius:var(--radius-full);background:var(--af-progress,var(--status-on-track))}

/* Button + focus */
.af-btn{display:inline-flex;align-items:center;gap:var(--space-sm);height:36px;padding:0 var(--space-md);border-radius:var(--radius-sm);font:600 14px/1 var(--font-sans);border:var(--hairline) solid var(--line-strong);background:var(--background);color:var(--ink);cursor:pointer}
.af-btn--primary{background:var(--sun);border-color:var(--sun);color:var(--ink)}
.af-btn:focus-visible,.af-focus:focus-visible{outline:var(--focus) solid var(--navy);outline-offset:2px}
```
~~~
