# KPI

Read only when a KPI operation runs: create, update, review, retire, or propose the north star.
Definition and gates: `{skill-root}/artefacts/kpi/` (`artefact.toml`, `template.md`, `checklist.md`, `example.md`).
Spoken in the PM's voice; use the product glossary's terms verbatim.

## Principles

- One KPI measures one business outcome, not an activity: it validates the product's thesis for a named beneficiary.
  A figure that moves without the user being better off is challenged.
- KPIs are recommended, never blocking: the PRD becomes `active` and a feature `validated` or `ready` without one.
  A team may start with a single KPI; `contributes_to` is optional.
- No guardrail link, no readings, no current value, no health, no owner field.
- Facts quoted as evidence (baseline, source) carry their origin tag.
  People are never named: the data owner is a role in an organisation.

## Create

1. Find the outcome: who benefits and what changes for them (« Résultat attendu »), in two or three sentences, and which decisions the KPI drives.
   Elicit it from the user; do not write it for them.
2. Choose the scope: `product` alone, or a list of existing capability IDs.
   A list covering more than half of the capabilities is a warning: suggest `product`.
   The north star is a product KPI; propose one when the PRD has none (a recommendation, never blocking).
3. Fill « Formule » so that two people applying it to the same data get the same value: calcul (numerator, denominator, zero-denominator and missing-data rule), population, période, unité, sens favorable (`hausse` or `baisse`), source (the exact dataset, query or dashboard), responsable des données (a role).
   What is not known yet is `à préciser` while the KPI is `draft`; never invent it.
4. Fill « Cible »: baseline with unit, period and origin tag (say so, and why, when unknown; never invent one), target, target date, one line of justification.
   When optimising the KPI could be gamed, say in « Cible » which KPI must not degrade and why (the counter-metric, named in words).
5. Get the ID: `agf-method ids next kpi --input '{"title": "…"}'` returns `{id, slug, file, path}` and creates nothing; write the template right after, with `status: draft`.
   Then `agf-method check --paths <file>`; fix the errors.
6. Ask whether this KPI feeds another one (`contributes_to`, no self-reference, no cycle); leave `null` otherwise.

## Update

- Change only what the user asks and keep the history: a formula change starts a new comparable series, so record it as a decision (`agf-method entries decision <kpi-id> --input '<json>'`) or, if the meaning changes, create a new KPI that cites the old one in a decision.
- A target change is a decision too (with its reason).
- Unresolved formula or data issues are questions of the KPI (`agf-method entries question`), never written by hand.

## Not measurable

When the KPI cannot be measured yet, set it to `not-measurable` rather than drop it: features can still target it.
The « Mesurabilité » section states a concrete blocker (missing data, instrumentation or access), the role who unblocks it and the next review date.
No baseline or reading is invented; baseline and target may be `inconnue` with the decision needed.
Set the status with `agf-method transition set <id> not-measurable`; confirm with the user what it returns as `to_confirm`.
Remove the section when the status leaves `not-measurable`.

## Review

Run the Validate playbook (`{skill-root}/references/validate.md`) on the KPI.
The checklist dimensions: outcome not activity, computable by anyone, population and period, unit and direction, exact source, counter-metric named, honest baseline, judgeable target, scope fit, lean.
A KPI that is only an activity count, a vague source or a missing counter-metric are the usual findings.

## Activate and retire

- `active`: every « Formule » line is filled and unambiguous, baseline (with its origin), target and target date are set, the source is reachable and the data owner is named by role.
  Use `agf-method transition set <id> active` and confirm the `to_confirm` part with the user.
- `retired` (final): no feature that is `draft`, `validated`, `ready` or `in-progress` still lists it as an expected outcome, and active KPIs that point to it through `contributes_to` are changed in the same move.
  To revive a retired KPI, create a new one that cites the old one.
- The PM approves an activation, including when the skill runs during onboarding.

## Close

Log the outcome (`agf-method logs event`, type `outcome`, the KPI's ID as `artefact`) and name the next step: features that target the KPI (`agf-feature`).
