# Brief 07 · Journeys, design and experience of agf-studio (agf-ux, headless)

## Note for a Claude Code session

You run inside the vault `~/dev/agentic-factory/sandbox/bmad-ihm-vault`. The umbrella's `AGENTS.md` may load into your context: it does not apply here. Only the vault's rules apply: `agf-method/conventions.md`, `agf-method/headless.md`, the skill `.github/skills/agf-ux/SKILL.md` and its references. Paths are relative to the vault root unless absolute.

## Goal

Run `agf-ux` **headless** (explicit flag) for agf-studio. Read first: `product-knowledge/PRD.md`, `product-knowledge/PRODUCT-GLOSSARY.md`, `inbox/cadrage-agf-studio-2026-10-20.md`, the capabilities under `product-knowledge/capabilities/` (those not `retired`) and their `proposed` requirements, and `inbox/design-system-agentic-factory.md` (the design system the product owner chose, decision 8 of the framing note).

1. **Journeys.** Retire the six journeys of the previous direction (jrn-001 to jrn-006): `transition.py set <jrn> retired --check-only`, then `--confirm -` with the lines verbatim and `"by": "coordinateur"`. Then create, `draft`, with `ids.py next journey --input -`, the journeys of agf-studio, protagonists as roles: a product owner opens the vault of their product and reads a feature with its linked requirements and stories; a business analyst reads a requirement, follows its links both ways and sees who changed it and when, then reads the decisions that shaped it; a product owner looks at what exists, what is in progress and what is planned from the overview and the global graph; a product owner checks which repositories are linked to the vault. Each step cites the capability or requirement it relies on, has a visible result, and each journey has a highlight and a failure path (a vault that does not open, a broken link, an artefact with no history).
2. **Design.** Rewrite `product-knowledge/DESIGN.md` from the template on the Agentic Factory design system as copied in `inbox/design-system-agentic-factory.md`: brand and style, colours (the tokens with their values and usage, including the status colours and the rule « never yellow for a status »), type (Bricolage Grotesque for titles, Hanken Grotesk for text, JetBrains Mono for IDs, labels and numbers), spacing, radii, borders not shadows, the components (`StatusBadge`, `ArchNode`, `Button`, `KpiTile`, `StreamRow`, `ChartStyle`) and how agf-studio maps the method's statuses to badges (the method's statuses are lifecycle states, neutral labels: say how they map to the design system's six badge states or to neutral tags, and record a question when the design system gives no rule). Cite the copy as `[document]`. Record the exception to the company standard: answer `design#q1` through `entries.py` (the product owner decided on 2026-10-20 to use the Agentic Factory design system instead of the company's, as an exception; `"by": "exécution headless"`, the decision text says « décision du product owner, [déclaré] »), and record a decision for it. Drop or answer the other design questions that concerned the old code (q2 to q4 and following) with a reason; the inherited tokens of the code are no longer the design.
3. **Experience.** Rewrite `product-knowledge/EXPERIENCE.md` from the template: foundations (web application on a desktop browser, French interface), information architecture (the screens: the vault home with the overview, the artefact list by type and status, the artefact page with the rendered frontmatter and body and the side panel for links and the local graph, the history view of an artefact with the readable diff, the decision log view, the global graph, the linked repositories, later the side chat), the states (loading, empty vault, artefact not found, broken link, no history), the wording rules (no git or markdown words in the interface, summaries before detail, every item shows its source, as the earlier draft `inbox/prd-suggestion.md` section 7 asks), the accessibility baseline, cross-checked with the journeys by ID. Nothing the sources do not carry: an open question instead.

## Analysis to use (read it whole before the design)

`<scratchpad>/reports/07a-analysis-design-system-fit.md`: how the design system fits the inherited Angular front. Take from it, as the coordinator's proposals to record `[hypothèse]` or as open questions where you judge so: the status-badge mapping of its section 4 (six neutral families À venir, Prêt, Actif, Bloqué, Terminé, Retiré, the one health colour kept for `blocked`, the word always written); the markdown element to type-style mapping of its section 6; the components the design system lacks (section 5: tag for a frontmatter field, side panel, graph node and edge, diff colours, timeline, list or tree) with the tokens it proposes for each; and its list « What the UX designer should record as open questions », each becoming an open question on the design or the experience unless a source settles it. The icon set is Lucide-like outline icons, as the design system's own rule says.

## Rules

- Follow the skill's Headless section step by step (resolve, persona principles, session log, the references `journey.md`, `design.md`, `experience.md`, `validate.md` cross-checks, `check.py --paths` after every write, the review lenses and the closing events). No greeting, no question, no `agf-git`, no commit.
- Scripts only for IDs, entries and statuses; one `uv run …` per shell call; JSON through `--input -`.
- Company standards through `agf-company-knowledge` as the skill says; the design system exception is recorded, not hidden.
- Never invent a code reference; the inherited code is no longer the design's source, cite it only in « D'où vient » lines if the template has a place for it. Never a person's name.
- French in the artefacts (per `agf-method/glossary.md`); English report.
- Do not touch any other file.

## Definition of done

- Six journeys `retired`, four new journeys `draft`; DESIGN and EXPERIENCE rewritten, `draft`, with `design#q1` answered and a decision recording the exception.
- `check.py --paths` on every file written reports no error; the experience's cross-checks run and their findings are listed.

## Report

Write `<scratchpad>/reports/07-ux-agf-studio.md` in English: the headless result JSON, the journeys (ID, title, capabilities cited), the decisions and questions written, the status mapping you chose for badges, the cross-check findings, the `check.py` output, and end with feedback bullets in this exact format, one per line:
`- 2026-10-20 · [+|-|?] <method | factory | herdr/intercom | tooling> — <what happened> — <evidence: file or command> — <suggestion>`
