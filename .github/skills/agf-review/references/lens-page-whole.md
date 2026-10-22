# Page-Whole Lens

Review a screen as a whole, against the product's design foundation, not component by component.
Ask one question: "does this page, as the user sees it, carry the design's foundation, or is each part styled alone on a bare shell?"
Report only findings you can ground in the content and in the design you read; no finding is a valid answer.

## Inputs

- The content: the diff or files of a screen (template, styles, shell, routes).
- The design's « Marque et style » (`product-knowledge/DESIGN.md`) and the screen's wireframe (the `screen` artefact in `product-knowledge/experience/screens/`), read by you: when the design names no interface system, stop and return no finding.

## What to check

1. **Foundation present:** the global styles hold the tokens, the typography and the navigation shell the design names; a global stylesheet that is empty or holds browser defaults while the design names an interface system is a finding.
2. **Screen on the foundation:** the page takes its colours, spacing and type from the foundation, not from values repeated inside each component.
3. **Wireframe met:** the page's regions and navigation follow the screen's wireframe; a region missing from the page, or a shell that differs from it, is a finding.
4. **Whole before parts:** judge the page rendered together; a component that follows the tokens inside a page that has no shell is still a finding on the page.

## Findings shape

Emit each finding with the canonical fields:

- `location` — file:line, or the screen's ID
- `trigger_condition` — the problem, in one line
- `guard_snippet` — the concrete fix
- `potential_consequence` — what the user sees if it ships unaddressed

No severity, priority or ranking: the skill assigns severity when it renders the findings.
All text is French.
