# Brief 06r · Review the recut capabilities and the proposed requirements of agf-studio

## Note for a Claude Code session

You run inside the vault `~/dev/agentic-factory/sandbox/bmad-ihm-vault`. The umbrella's `AGENTS.md` may load into your context: it does not apply here. This is a **review**: change nothing; your output is the report file.

## Goal

Review the capabilities not `retired` under `product-knowledge/capabilities/` (cap-consultation, cap-acces, cap-administration, cap-nfr rewritten today; cap-navigation, cap-historique, cap-super-agent created today, `draft`) and the fifteen `proposed` requirements req-015 to req-029, written by a headless `agf-capability` run for agf-studio. Findings in the format of `agf-method/findings.md`.

## Sources to compare with

- `product-knowledge/PRD.md`, `product-knowledge/PRODUCT-GLOSSARY.md`, `inbox/cadrage-agf-studio-2026-10-20.md`, the opportunities opp-013 to opp-020.
- The method: `agf-method/conventions.md`, `agf-method/help/artefacts.md`, `agf-method/glossary.md`; the checklists `.github/skills/agf-capability/artefacts/capability/checklist.md` and `.github/skills/agf-capability/artefacts/requirement/checklist.md`; the analyst's principles in `.github/agents/agf-analyst.agent.md`.
- The scripts' contracts the requirements lean on: `uv run agf-method/scripts/links.py --help`, `vault_git.py --help`, `resolve.py --config`.

## What to check

1. Capability map: do the seven capabilities cover the PRD's scope without overlap (where does the overview of what exists, is in progress and is planned live? where does « open a vault » live?); are the boundaries' inclusions and exclusions consistent across capabilities (each exclusion that points to another capability must be matched by an inclusion there)?
2. Each requirement: one French EARS sentence (« Quand …, le système doit … ») describing an observable behaviour, never the implementation; Gherkin criteria (Étant donné, Quand, Alors) that are testable from the interface; a failure or empty path where it matters (artefact without history, broken link, empty vault); the criteria consistent with the method's definitions (links stored on the dependent side, reverse links computed; living documents without ID; statuses per type).
3. Coverage: every `new` opportunity cited by at least one requirement; every requirement cites the right opportunity; the walking-skeleton slice (open a vault, list, read one artefact with frontmatter, links and history) is fully expressed by requirements, naming any gap (for example: the artefact list filtered by type and status; the overview counts; the local graph's content; error states).
4. Vocabulary: the glossary's terms used as they are; none of the method's avoid words (« opportunité », « exigence », « capacité », « coffre », « référentiel produit », « fonctionnalité », « mode intégré », « assistant »); statuses as English values; roles capitalised as `agf-method/glossary.md` fixes them.
5. Evidence: every claim tagged; `[observé]` only with a path or a `--help` output that exists; no person's name.
6. `uv run agf-method/scripts/check.py` on the whole vault and `uv run agf-method/scripts/links.py overview`: paste both.

## Rules

- Read with the read tool, search with the search tool; shell only for the scripts above and a bounded `grep -rn` for names. Change nothing. English report.

## Report

Write `<scratchpad>/reports/06r-review-capabilities.md`: a verdict (accept / accept with corrections / reject), the findings by severity with file and line, the coverage table (opportunity, requirements), the gaps of the walking skeleton, the script outputs, and end with feedback bullets in this exact format, one per line:
`- 2026-10-20 · [+|-|?] <method | factory | herdr/intercom | tooling> — <what happened> — <evidence: file or command> — <suggestion>`
