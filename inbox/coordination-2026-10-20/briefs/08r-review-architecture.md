# Brief 08r · Review the architecture of agf-studio

## Note for a Claude Code session

You run inside the vault `~/dev/agentic-factory/sandbox/bmad-ihm-vault`. The umbrella's `AGENTS.md` may load into your context: it does not apply here. This is a **review**: change nothing; your output is the report file.

## Goal

Review `product-knowledge/ARCHITECTURE.md`, updated today by a headless `agf-architecture` run for agf-studio (adr-013 to adr-025 new, adr-001 to adr-003 and adr-009 to adr-012 superseded, adr-005, 006, 008 kept as inherited). The run could not execute the skill's review lenses, so run them yourself: the good-architecture rubric, the verification lens (versions and fit checked, not asserted) and the adversarial lens (two units that obey every decision and still build incompatibly), as `.github/skills/agf-architecture/SKILL.md` and its references describe them. Findings in the format of `agf-method/findings.md`.

## Sources to compare with

- `inbox/cadrage-agf-studio-2026-10-20.md` section 2, `product-knowledge/PRD.md` (d4 to d7, q10, q11), the live capabilities and `proposed` requirements (`uv run agf-method/scripts/links.py requirements --status proposed`), `product-knowledge/EXPERIENCE.md` and `DESIGN.md`.
- The analyses `<scratchpad>/reports/03-analysis-code-and-history.md` and `07a-analysis-design-system-fit.md` in the same folder (the coordinator's inputs to the architect; their proposals were not binding).
- The code `~/dev/agentic-factory/sandbox/bmad-ihm-vault/repositories/bmad-ihm/`: open every `bmad-ihm:<path>` the architecture cites.
- The scripts' contracts: `uv run agf-method/scripts/links.py --help`, `resolve.py --config`, `resolve.py --artefact feature`, `vault_git.py --help`, `check.py --help`.
- Company standards cited by pin: verify each with `uv run agf-method/scripts/company_knowledge.py get <id> --pin <hash> --no-text`.

## What to check

1. Each adr has Binds, Prevents, Rule, Why, Since, Décidé par; the Why names the source (cadrage decision or the coordinator's proposal « à confirmer par le product owner ») and the `[déclaré]` tag is right; the superseded adrs are correctly pointed at by `Remplace`; the kept ones (adr-005, 006, 008) are consistent with a product that has no approval flow.
2. Contracts: does the REST surface cover every `proposed` requirement of the first release (list and overview, one artefact with frontmatter and body, links both ways, history list, diff, decision log, linked repositories, vaults)? Name a requirement with no contract, or a contract with no requirement.
3. Fit with the method's constraint « read through agf-method's scripts » (PRD d5): which contracts rely on the scripts, which on temporary file reads, and is each temporary read named as such with its feedback trace?
4. The adversarial lens: find at least two concrete incompatibilities (for example: the cache keyed by HEAD and a working tree with uncommitted changes; JGit on a vault that is a plain folder without `.git`; the scripts' 0.1 s start-up against a page that needs ten calls; the `uv` runtime in a shell-less image; URIs with artefact IDs against the company's UUID rule).
5. Versions: every technology named carries a version and the review says whether it is verified from the code (`package.json`, `pom.xml`) or asserted.
6. Size and readability: 490 lines against the 300 target; say what could move to history without losing a decision, and whether the « Carte capabilities → architecture » matches the seven live capabilities.
7. People, vocabulary: no name; glossary words as fixed; statuses as English values.
8. `uv run agf-method/scripts/check.py --paths product-knowledge/ARCHITECTURE.md` and `uv run .github/skills/agf-architecture/scripts/lint_architecture.py product-knowledge/ARCHITECTURE.md`: paste both.

## Rules

- Read with the read tool, search with the search tool; shell only for the scripts above and a bounded `grep -rn` for names; never `cd`. Change nothing. English report.

## Report

Write `<scratchpad>/reports/08r-review-architecture.md`: a verdict (accept / accept with corrections / reject), the findings by severity with line numbers, the requirement-to-contract table, the adversarial pairs, the versions table (verified / asserted), the script outputs, and end with feedback bullets in this exact format, one per line:
`- 2026-10-20 · [+|-|?] <method | factory | herdr/intercom | tooling> — <what happened> — <evidence: file or command> — <suggestion>`
