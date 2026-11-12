# Valider

The Validate playbook of `agf-prd`: critique an existing PRD, outcome or product glossary without changing it.
Forked from `bmad-prd/references/validate.md`, without the synthesis pipeline, the HTML report and the markdown twin: the result is given inline in the format of `{project-root}/agf-method/findings.md`, which you have read, and no report file is written.

## 1. Orient

Read the object and its checklist: `{skill-root}/artefacts/<type>/checklist.md`, where `<type>` is `prd`, `outcome` or `product-glossary`.
Its dimensions are the verdict dimensions of the report.
The PM's principles add to the checklist (read them from the persona section of `{project-root}/.github/agents/agf-pm.agent.md`).
Extract against the session log, the original inputs and the artefact itself; delegate to subagents, the parent assembles from the extracts.
Calibrate depth to the agreed stakes and the product's shape.
Run `agf-method check --paths <file>` for the mechanical part and keep its output as « Notes mécaniques ».
When the user only asks whether it can go on, run `agf-method transition set <id> <status> --check-only` and tell the `to_confirm` part in French.

## 2. Reviewer gate

Assemble the menu: the checklist walker, plus ad-hoc reviewers the artefact warrants (an adversarial lens for a launch PRD; one lens for the outcomes' indicators).
Stakes-calibrated: a hobby or internal tool may run the walker quietly; higher stakes get the explicit all, subset or skip choice.
Dispatch them as parallel subagents with this prompt for the walker:

> You are validating a `<type>` against the checklist at `{skill-root}/artefacts/<type>/checklist.md`.
> Read the whole checklist first, then the artefact.
> Form a judgment per dimension (`solide`, `correcte`, `mince`, `cassée`, `sans objet`) and write findings only where they add information.
> Cite specific locations (section, entry such as `prd#d2`) and quote the phrase in cause.
> Severity (`critique`, `élevée`, `moyenne`, `faible`) ranks the impact on the artefact's usefulness, not the ease of the fix.
> Return ONLY a compact summary in the format of `findings.md`: overall verdict, dimension verdicts, finding counts by severity, and the 2 to 5 main findings.

Without subagents, run them one after the other and log each review with `agf-method memlog append` before the next.
An adversarial lens keeps its voice: its findings are not softened.

## 3. Dimensions to hold in mind

- **PRD**: decision-readiness, substance over theatre (persona, innovation and boilerplate theatre), strategic coherence, scope honesty, clarity of purpose and users, high level held (no requirement, indicator formula or technology), downstream usability, shape fit and length, standing decisions, evidence, existing product, north star recommendation.
- **Outcome**: a change not an activity, influence and contribution, not a feature signal or a health metric, computable by anyone, explicit population and period, unit and direction, exact source, honest versions, honest baseline, measurement state matching the text, perverse effects named, lean.
- **Product glossary**: domain fit, definition quality, one word per concept, load-bearing selection, relationships, drift against the vault, prose, safety.
- Mechanical notes: glossary drift, IDs cited that do not resolve, placeholders left, size above the cap.

Dimensions that do not apply are `sans objet` with one line.
The north star (the PRD's `## Outcomes` row whose Rôle is `north star`) is a recommendation, never blocking.

## 4. Present

Present in French: the overall verdict in one sentence, then critical and high findings one by one, then medium and low as a single tail line (« et N autres »).
Per finding the user chooses: **corriger** (invoke the update of this skill, then revalidate what changed), **discuter**, **reporter** (a question of the artefact through `agf-method entries question`, with an owner and `À revoir le`) or **ignorer** (recorded as a decision when the finding was about a rule).

## 5. Record

Record the overall verdict, the findings fixed, deferred or ignored and the reason as one decision of the validated artefact: `agf-method entries decision <prd|out-nnn> --input '<json>'`.
The glossary has a `Décisions` section too: record its verdict with `agf-method entries decision product-glossary --input '<json>'`.
Log the outcome (`agf-method logs event`, type `validation`) and offer to roll the findings into an Update.
Validation ends here; it does not run Finalize.
