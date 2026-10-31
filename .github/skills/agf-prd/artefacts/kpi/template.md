---
id: kpi-<nnn>
type: kpi
title: "<résultat mesuré, en une phrase>"
status: draft
template_version: 3
scope: product
contributes_to: null
---

<!--
Lean artefact: every sentence earns its place, no padding. One KPI measures one business outcome, not an activity.
Written only by the PRD skill, in the PM's voice. Use the product glossary's terms verbatim.
Frontmatter notes (remove with the comments):
- scope: `product`, or a list of capability IDs (`[cap-facturation]`). `product` alone means a product KPI; the north star is a product KPI. Warn if the list covers more than half of the capabilities: consider `product`.
- contributes_to: optional, one KPI ID this one feeds (no self-reference, no cycle). Leave `null` for a team starting with one KPI.
- No guardrail link: when optimising this KPI could be gamed, say in `Cible` which KPI must not degrade; each feature that targets it names that KPI in its outcome table.
- No owner, dates, readings, current value or health: git has the dates, and readings are out of v0.
Remove sections that do not apply (see each one); do not fill them with "N/A".
Shared conventions (placeholders, titles, origin tags, decision and question entries): `conventions.md`.
Update duty (version 3): none for the content of an older artefact. `agf-method entries` creates « Décisions » and « Questions ouvertes » with the first entry, « Décisions » first; an artefact keeps the sections it has where they are.
-->

# <kpi-nnn> · <titre>

## Résultat attendu

<!--
Who benefits and what changes for them, in business terms. An outcome, not an activity count: a good KPI validates the product's thesis (DAU when the thesis is about quality of use is the tell of a metric that only measures activity).
Two or three sentences. Say what this KPI is for, and which decisions it drives.
-->

<Qui en bénéficie et ce qui change pour lui.>

## Formule

<!--
Two people applying this section to the same data must get the same value. Every line is mandatory once the KPI is `active`; in `draft`, write what is known and mark the rest `à préciser`.
- Calcul: unambiguous arithmetic, numerator, denominator, aggregation, and what happens when the denominator is zero or data is missing.
- Population: inclusions, exclusions, deduplication, cohort.
- Période: window, time zone, calendar or rolling, late-arrival rule.
- Unité: unit and precision.
- Sens favorable: `hausse` or `baisse`.
- Source: the exact dataset, query or dashboard (with version), not a vague system name. Tag a quoted figure with its origin (`[déclaré]`, `[document]`, `[mesure]`, `[observé]`, `[hypothèse]`).
- Responsable des données: a role (never a name) accountable for availability and quality of the source.
A changed definition is a new comparable series: record the change in a decision below, or create a new KPI if the meaning changes.
-->

- **Calcul :** <…>
- **Population :** <…>
- **Période :** <…>
- **Unité :** <…>
- **Sens favorable :** <hausse | baisse>
- **Source :** <…>
- **Responsable des données :** <rôle, organisation>

## Cible

<!--
Baseline: the starting value, with unit, period and origin tag. If it is not known, say so and why: do not invent it.
Target and target date: a value and a date (YYYY-MM-DD) that a reviewer can later judge. One line of rationale: why this change matters.
In `not-measurable` these may be `inconnue` with the decision needed.
-->

- **Référence :** <valeur, unité, période, origine>
- **Cible :** <valeur, unité>
- **Date cible :** <AAAA-MM-JJ>
- **Justification :** <pourquoi ce changement compte>

## Mesurabilité

<!--
Only when status is `not-measurable`; omit the section otherwise.
Concrete blocker (missing data, instrumentation or access), role who unblocks it, next review date. A KPI that cannot be measured yet is still worth keeping: features can target it with this blocker.
-->

<Blocage, qui le lève, prochaine revue.>

## Décisions

<!-- Optional: omit when none. Formula changes (each starts a new comparable series), target changes, and validation verdicts. This section is created by `agf-method entries` with the first entry: never write its heading, a placeholder or an entry by hand. Entries are written by the entries script, in the format of `conventions.md`, and never edited in place: a replaced decision or an answered question moves to the history (`conventions.md`). -->

- **d1** · <AAAA-MM-JJ> · <décision en une phrase>
  - Raison : <pourquoi>
  - Alternatives écartées : <options et pourquoi>
  - Décidé par : <rôle>

## Questions ouvertes

<!-- Optional: omit when none. Unresolved formula or data issues. This section is created by `agf-method entries` with the first entry: never write its heading, a placeholder or an entry by hand. Entries are written by the entries script, in the format and lifecycle of `conventions.md`. -->

- **q1** · <AAAA-MM-JJ> · open · <question>
  - Posée par : <rôle>
  - Responsable : <rôle>
  - Bloquante : <oui | non>
