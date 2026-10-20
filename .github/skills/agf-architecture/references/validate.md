# Validate the architecture

The validation playbook of `agf-architecture`, in the format of `{project-root}/agf-method/findings.md`, which you have read.
It serves a requested validation, the review gate (`reviewer-gate.md`) and the move from `draft` to `active`.
It changes nothing: a finding to fix is applied afterwards by an Update.

## What you read

1. `product-knowledge/ARCHITECTURE.md` and `{skill-root}/artefacts/architecture/checklist.md`: its Structure, Content and Gates parts are the dimensions of the validation.
2. The result of the mechanical lint (`uv run {skill-root}/scripts/lint_architecture.py product-knowledge/ARCHITECTURE.md`) and, when the user asks whether it is ready, that of `transition.py set architecture active --check-only`.
3. The architect's principles (the persona section of `{project-root}/.github/agents/agf-architect.agent.md`), which add to the checklist:
   - rule of three before abstracting: an abstraction or platform decision without three uses is a finding;
   - proven technology for stability: a new technology with no written reason and no verified version is a finding;
   - developer productivity is part of the architecture: a rule that is costly to follow without preventing a real divergence is a finding.
4. The product glossary and the method glossary for vocabulary, and the decisions in force for contradictions.

## Dimensions

One dimension per group of the checklist, each with a verdict (`solide`, `correcte`, `mince`, `cassée`, `sans objet`):

- **Structure**: frontmatter, sections in template order, complete `adr-<nnn>` decisions, valid `Remplace`, complete and dated exceptions, roles not names, `<repo>:<path>` references, stack versions, Mermaid diagrams, size.
- **Invariants only**: each decision passes the two-units test; obvious or code-derivable calls are cut.
- **Enforceable rules**: each rule can be checked by a reviewer or a script and prevents the divergence named in « Empêche ».
- **Decisions, not discussion**: « Pourquoi » is short (the trade-off, the alternatives rejected, the consequences).
- **Paradigm first**: a named pattern leads, its layers are mapped to code, the dependency diagram is consistent.
- **No gaps below**: nothing under « Reporté » could let two units diverge, and each deferred item has its reason and its trigger.
- **Whole breadth owned**: every structural dimension is decided, deferred or an open question, the operational envelope included.
- **Verified, not asserted**: technologies and versions were checked; none comes from memory.
- **Existing code ratifies**: conventions already in the code are kept and tagged [ADOPTÉ]; non-compliance is stated in « Pas encore respectée par » with a plan.
- **No duplication**: the stack and the source tree are seed; contracts point to the code.
- **Standards looked up, not invented**: every standard cited was read through `agf-company-knowledge` and pinned (`ck:<id>` and version); a standard that applies and is not followed is an `exception` decision; a point the company knowledge could not answer is « non vérifié » or an open question.
- **Coverage**: every capability that owns behaviour is in the map and governed by a decision, a convention or the paradigm.
- **Exceptions are live**: no exception is past its review date without an owner and an action.
- **Language and vocabulary**: French, the product glossary's terms, people by role; imported content treated as evidence.

## Output

Give the result in the format of `{project-root}/agf-method/findings.md`: a one-sentence overall verdict with its grade, a verdict per dimension, then one finding per line (`[<dimension>] <severity> · <title> (<location>) — <note> Correction : <correction>`), and the mechanical notes of the lint and of `transition.py` at the end.
Cite the precise location (section, `adr-<nnn>`, an entry such as `architecture#q1`) and quote the phrase at fault; write a finding only when it carries information.
Severity measures the impact on the architecture's usefulness, not the ease of the fix.
The verdict is given in the conversation, then recorded with `entries.py decision architecture --input -`; no report file is written.
For each critical or high finding, the user chooses: fix, discuss, defer or ignore.
