# Brief 09b · Turn the two high review findings of ftr-005 into requirement criteria (agf-capability then agf-feature, headless)

## Note for a Claude Code session

You run inside the vault `~/dev/agentic-factory/sandbox/bmad-ihm-vault`. The umbrella's `AGENTS.md` may load into your context: it does not apply here. Only the vault's rules apply: `agf-method/conventions.md`, `agf-method/headless.md`, the skills `.github/skills/agf-capability/SKILL.md` and `.github/skills/agf-feature/SKILL.md`. Paths are relative to the vault root unless absolute. Never `cd`.

## Goal

The `edge-case-hunter` review of `ftr-005` (decision `ftr-005#d1`, report `<scratchpad>/reports/09-feature-walking-skeleton.md`) found two high findings that are requirement gaps, not feature questions. The coordinator decided to close them in the requirements before the breakdown, then answer the feature's questions.

1. **agf-capability, headless, Update** on `req-018` (`product-knowledge/capabilities/cap-consultation/`): add a criterion: the rendered body is sanitised, so HTML or script carried by the markdown is never executed nor rendered as active content (an `Étant donné un artefact dont le corps contient une balise de script` … `Alors` the page shows the text or strips it and nothing executes), citing the company standard `ck:7-securite#7-5-securite-frontend-typescript` by pin (verify with `uv run agf-method/scripts/company_knowledge.py get 7-securite#7-5-securite-frontend-typescript --pin 43cd2ce --no-text`) as `[document]`; the statement gains the word « assaini » if the EARS sentence needs it.
2. **agf-capability, headless, Update** on `req-028`, `req-020` and `req-021`: one criterion each (or on `req-028` alone if you judge the behaviour product-wide, saying so): when a script of agf-method fails or exceeds its time limit while a page is built, the page shows what it could read and says which part is unavailable (the links, the list, the overview), never a blank page nor a silent omission; the time limit is a `[hypothèse]` figure to confirm by the product owner (propose 10 seconds, tag it).
3. **agf-feature, headless, Update** on `ftr-005`: answer `ftr-005#q3` and `ftr-005#q4` with `entries.py answer`, each pointing to the new criteria (`req-018#ac<n>`, …); then add the new criteria to the « Terminé quand » checks that cover them (check 4 for the body, checks 1 and 5 for the scripts), keeping 3 to 6 checks; then `transition.py set ftr-005 validated --check-only` and paste its output. Do not confirm the gate: the coordinator does.

## Rules

- Follow each skill's Headless section; scripts only for IDs, entries and statuses; `check.py --paths` after every write; closing events. No greeting, no question, no `agf-git`, no commit.
- Never invent a code reference; never a person's name; French in the artefacts, English report. Touch only the four requirements and the feature.

## Report

Write `<scratchpad>/reports/09b-requirements-review-findings.md` in English: the headless results, the criteria added (IDs and one line each), the answers written, the updated checks, the `--check-only` output, the `check.py` output, and end with feedback bullets in this exact format, one per line:
`- 2026-10-20 · [+|-|?] <method | factory | herdr/intercom | tooling> — <what happened> — <evidence: file or command> — <suggestion>`
