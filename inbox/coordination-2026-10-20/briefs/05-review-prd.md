# Brief 05 · Review the new PRD and glossary of agf-studio against their sources

## Note for a Claude Code session

You run inside the vault `~/dev/agentic-factory/sandbox/bmad-ihm-vault`. The umbrella's `AGENTS.md` may load into your context: it does not apply here. This is a **review**: you change nothing; your output is the report file.

## Goal

Read `product-knowledge/PRD.md` and `product-knowledge/PRODUCT-GLOSSARY.md`, rewritten today by a headless `agf-prd` run for the product agf-studio, and judge them against their sources and the method's rules. Findings in the format of `agf-method/findings.md` (severity, location, what, why, suggestion).

## Sources to compare with

- `inbox/cadrage-agf-studio-2026-10-20.md` (the product owner's transcript and ten decisions): every decision of its section 2 must appear in the PRD as a decision or a scope line, with `[déclaré]`.
- `inbox/prd-suggestion.md` (an earlier draft of the vision): used only as `[document]` evidence.
- The method: `README.md` of the vault (sections on artefacts), `agf-method/help/artefacts.md`, `agf-method/help/cycles-de-vie.md`, `agf-method/conventions.md`, `agf-method/glossary.md`.
- The code `repositories/bmad-ihm/`: open every `bmad-ihm:<path>` the PRD cites and confirm it exists and says what the PRD claims.
- The checklist `.github/skills/agf-prd/artefacts/prd/checklist.md` and the glossary rules in `.github/skills/agf-prd/SKILL.md`.

## What to check

1. Direction: no sentence still presents the proof chain, the regulated bank or auditors as the product's target, outside « D'où vient le code » and « Hors périmètre ».
2. Evidence: every claim has an origin tag; `[déclaré]` only for what the framing note says; `[observé]` only with an existing `bmad-ihm:` path; `[hypothèse]` where the run inferred.
3. Entries: decisions and questions were written by `entries.py` (shape `dN`, `qN`, « Raison », « Décidé par : exécution headless »); the old q1 to q7 are in `product-delivery/history/prd.md`.
4. Glossary: alphabetical, one definition each, no term of the old direction left unless the PRD uses it, no word of the method's avoid list (« opportunité », « exigence », « capacité », « coffre », « référentiel produit », « fonctionnalité », « mode intégré »), method words as `agf-method/glossary.md` fixes them.
5. People: no person's name anywhere (roles and organisations only).
6. `uv run agf-method/scripts/check.py --paths product-knowledge/PRD.md product-knowledge/PRODUCT-GLOSSARY.md`: paste the output.
7. Readability for a product owner: is the Finalité understandable in one read? Name at most three sentences to simplify.

## Rules

- Read with the read tool, search with the search tool; shell only for `check.py` and `grep -rn` of names. Change nothing.
- English report; quote French sentences as they are.

## Report

Write `<scratchpad>/reports/05-review-prd.md`: a verdict (accept / accept with corrections / reject), the findings by severity with the exact line, the `check.py` output, the list of `bmad-ihm:` references with exists / does not exist, and end with feedback bullets in this exact format, one per line:
`- 2026-10-20 · [+|-|?] <method | factory | herdr/intercom | tooling> — <what happened> — <evidence: file or command> — <suggestion>`
