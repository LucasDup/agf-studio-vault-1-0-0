# Brief 07r · Review the design, the experience and the four journeys of agf-studio

## Note for a Claude Code session

You run inside the vault `~/dev/agentic-factory/sandbox/bmad-ihm-vault`. The umbrella's `AGENTS.md` may load into your context: it does not apply here. This is a **review**: change nothing; your output is the report file.

## Goal

Review `product-knowledge/DESIGN.md`, `product-knowledge/EXPERIENCE.md` and the journeys jrn-007 to jrn-010 under `product-knowledge/journeys/`, written today by a headless `agf-ux` run for agf-studio. Findings in the format of `agf-method/findings.md`.

## Sources to compare with

- `inbox/design-system-agentic-factory.md` (the design system the product owner chose by exception): every token value, type style, radius, spacing and component rule the design cites must match it exactly; anything the design adds that the system does not carry must be tagged `[hypothèse]` or be an open question.
- The analysis `<scratchpad>/reports/07a-analysis-design-system-fit.md` (the coordinator's input to the UX run; its proposals were not binding).
- `product-knowledge/PRD.md`, `PRODUCT-GLOSSARY.md`, `inbox/cadrage-agf-studio-2026-10-20.md`, the live capabilities and `proposed` requirements (req-015 to req-029), `inbox/prd-suggestion.md` section 7 (the wording rules).
- The checklists under `.github/skills/agf-ux/artefacts/*/checklist.md` and `references/validate.md`; `agf-method/glossary.md`.

## What to check

1. Design: tokens match the system's values; the status-badge mapping (cp1) is coherent and uses no health colour but red for `blocked`; every component row has what a builder needs (ground, text, border, radius, spacing, states) or an open question; no shadow, no yellow status, no emoji; `design#q1` is answered and `design#d1` records the exception with the product owner as the one who decided, `[déclaré]`.
2. Experience: every screen is reached by a journey or has an open question; every state has a treatment; the wording rules (no git or markdown words, summaries before detail, every item shows its source) are respected by the screen descriptions themselves; the test IDs are consistent; the accessibility floor is honest about the missing level; the fr-FR rules of the design system (dates, numbers, spaces) are either applied or questioned.
3. Journeys: protagonists are roles; every step cites a requirement or capability that exists and is not `retired`; a climax and a failure path; the journeys together cover the PRD's scope for the first release (reading, links, history, overview, repositories).
4. Consistency between the three: component names identical in design and experience; screens named identically in experience and journeys; nothing in a journey that no screen offers.
5. Vocabulary and people: glossary terms as written; none of the avoid words (« opportunité », « exigence », « capacité », « coffre », « référentiel produit », « fonctionnalité », « mode intégré », « assistant », « chatbot »); no person's name.
6. `uv run agf-method/scripts/check.py --paths` on the six files and `links.py testids`: paste both.

## Rules

- Read with the read tool, search with the search tool; shell only for the scripts above and a bounded `grep -rn` for names. Change nothing. English report.

## Report

Write `<scratchpad>/reports/07r-review-ux.md`: a verdict (accept / accept with corrections / reject), the findings by severity with file and line, the token mismatches as a table if any, the script outputs, and end with feedback bullets in this exact format, one per line:
`- 2026-10-20 · [+|-|?] <method | factory | herdr/intercom | tooling> — <what happened> — <evidence: file or command> — <suggestion>`
