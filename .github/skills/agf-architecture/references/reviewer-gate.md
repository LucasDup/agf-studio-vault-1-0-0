# Review gate

The architecture's pre-handoff review.
It runs at Finalize (after distilling and input reconciliation) and it *is* the Validate intent.
The difference is the ending: at Finalize you apply the clear fixes yourself; under Validate you report and do not change the architecture.
It runs per adr: each `proposed` adr is reviewed on its own, with the architecture document and the `accepted` adrs as context, and its verdict is recorded before it is accepted.
Forked from `bmad-architecture/references/reviewer-gate.md`, without the HTML report and the review files: results are given inline in the format of `{project-root}/agf-method/findings.md`, and no report file is written.

Cheap deterministic pass first: `uv run {skill-root}/scripts/lint_architecture.py product-knowledge/architecture/ARCHITECTURE.md` settles the mechanical misses of the document (unversioned stack rows, an empty or misplaced Mermaid diagram) and `uv run {skill-root}/scripts/lint_adr.py <adr file>` those of one decision (its kind, missing sections, dates, `supersedes`), so reviewers spend judgment on the semantic half.
Placeholders and size belong to `agf-method transition`.

## Assemble the menu

- A **checklist walker**, which judges the architecture against the dimensions of `validate.md`.
- The **verification lens**: every committed decision was reality-checked (on the web, in the existing code or through the company knowledge), not asserted from training data.
  Check current library and framework versions, that each named technology still exists and fits, and, for a new product, the live defaults of the starter it leans on.
  Flag anything that could be out of date and was not confirmed.
- The **adversarial lens**: attack the architecture as an adversary.
  Construct two units one level down that each obey every decision to the letter yet still build incompatibly: clashing shared-data shapes, two owners of one entity, conflicting state-mutation paths.
  Every pair you find is a hole to close with a new decision.
  Do not stop at an empty list out of politeness, and do not invent a hole to reach a number.
- **Ad-hoc lenses** as the stakes warrant: security or compliance for a regulated product, a seam reviewer across teams, a data-integrity lens for a heavy data model.

Scale whether and how heavily the gate runs to the stakes: a throwaway prototype may run it quietly; a critical or platform-level architecture earns more lenses and the explicit all / subset / skip menu (offered in French).
Once the gate runs, the checklist walker and the two named lenses always run; only the ad-hoc lenses are optional.

## Run the reviewers

Dispatch every entry as a parallel subagent against the architecture, in a fresh context: an independent reviewer finds the divergences the author talks past.
Each returns ONLY a compact summary in the format of `{project-root}/agf-method/findings.md` (overall verdict, verdict per dimension, number of findings per severity, its 2 to 5 main findings); the parent never holds a full review.
An inline self-check does not count.
Without subagents, run them one after the other and log each result in the session (`agf-method memlog append`) before the next.

## What to do with the findings

Give a one-sentence verdict, then the critical and high findings one by one; medium and low roll into one tail line (« et N autres »).
For each finding the user chooses: fix, discuss, defer (« Reporté » or an open question of the architecture) or ignore.
**At Finalize this is your own gate**: apply the clear fixes rather than handing over a list, and surface only what genuinely needs the user.
A hole found by the adversarial lens is closed with a new adr (`agf-method ids next adr`, then the adr template), never by editing an `accepted` or `superseded` one; a `proposed` adr under review is fixed in place.
Record the verdict with `agf-method entries decision architecture --input '<json>'`, one decision per adr, whose text names the `adr-<nnn>` and says accepted or refused: in a factory vault `agf-method transition set adr-<nnn> accepted` reads the reviewer's verdict there.

## Headless

A headless run has no user to pick lenses, and often no subagents and no web.
The checklist walker and the mechanical lints always run, inline.
A lens that needs a tool the run lacks (the verification lens needs the web or the code, the adversarial lens needs subagents or a fresh context) is not run quietly and not skipped silently: each becomes one non-blocking open question of the architecture (`agf-method entries question architecture --input '<json>'`) that names the lens and what it lacked, and the run ends `partial`.
A second headless pass, started where the tools exist and given those questions, runs the missing lens and answers each question with the verdict as a decision of the architecture.
