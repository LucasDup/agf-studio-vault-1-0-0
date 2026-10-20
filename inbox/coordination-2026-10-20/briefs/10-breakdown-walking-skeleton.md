# Brief 10 · Cut the first feature of agf-studio into stories (agf-breakdown, headless)

## Note for a Claude Code session

You run inside the vault `~/dev/agentic-factory/sandbox/bmad-ihm-vault`. The umbrella's `AGENTS.md` may load into your context: it does not apply here. Only the vault's rules apply: `agf-method/conventions.md`, `agf-method/headless.md`, the skill `.github/skills/agf-breakdown/SKILL.md` and its references (`slice.md`, `tree-rules.md`, `validate.md`), and `agf-ticket` for the tickets. Paths are relative to the vault root unless absolute. The headless result follows `agf-method/schemas/headless-result.json`.

## Goal

Run `agf-breakdown` **headless** (explicit flag) on the feature **ftr-005** (`validated`, confirmed by the coordinator): cut it into stories, spikes and bugs, with the walking-skeleton story first: the thinnest end-to-end slice (a configured vault opens, one artefact page renders with its frontmatter badges and body) before the stories that add links, history, the list and the overview. At most eight tickets.

## Sources

- The feature file and its grouped requirements (`uv run agf-method/scripts/links.py requirements --feature ftr-005`).
- `product-knowledge/ARCHITECTURE.md` (updated today: decisions on the stack, the scripts as processes, JGit, no database, the design-system token layer, the contracts), `product-knowledge/EXPERIENCE.md` and `DESIGN.md` (screens, states, test IDs, components), `product-knowledge/PRD.md`.
- The code `~/dev/agentic-factory/sandbox/bmad-ihm-vault/repositories/bmad-ihm/` as the starting point: the analysis `<scratchpad>/reports/03-analysis-code-and-history.md` part A gives keep / rework / drop verdicts per component (re-open every path you cite, as `bmad-ihm:<path>`).
- The repository's CI and local run: `bmad-ihm:Makefile`, `bmad-ihm:.gitlab-ci.yml`, `bmad-ihm:docker-compose.yml` (where each ticket's verification can run, as `slice.md` « Learn the product first » asks; the inherited back end does not start without identity variables, see the analysis A4).

## Rules

- Follow the skill's Headless section step by step, including the coverage check (`transition.py set ftr-005 ready --check-only`) and the validation of the ticket set (`validate.md`; headless cannot start a subagent: run the rules yourself and say so). No greeting, no question, no `agf-git`, no commit; statuses stay `draft`.
- Tickets cite their criteria `req-<nnn>#ac<n>`; code references `bmad-ihm:<path>` only in the section the ticket template allows, and only for paths you opened; a devops ticket for the local run or the CI is allowed when the slice needs it.
- Never a person's name; French in the tickets, English report.

## Report

Write `<scratchpad>/reports/10-breakdown-walking-skeleton.md` in English: the headless result JSON, the tickets in build order (ID, title, role, depends_on, criteria covered, what it proves), the walking-skeleton story and why it is the thinnest, the coverage check output, the validation findings, the `check.py` output, and end with feedback bullets in this exact format, one per line:
`- 2026-10-20 · [+|-|?] <method | factory | herdr/intercom | tooling> — <what happened> — <evidence: file or command> — <suggestion>`
