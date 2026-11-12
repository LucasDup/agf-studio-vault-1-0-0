---
id: out-<nnn>
type: outcome
title: "<changement visé, en une phrase>"
status: draft
template_version: 1
measurement: to-define
capabilities: []
---

<!--
Lean artefact: every sentence earns its place, no padding. One outcome is one change in the behaviour or perception of a segment, which creates value and which the product can influence; not an activity count, not the signal of one feature, not a health metric.
Written only by the PRD skill, in the PM's voice. Use the product glossary's terms verbatim.
Frontmatter notes (remove with the comments):
- measurement: the measurement state of the current indicator version: `available` (the data exists and can be read today), `to-instrument` (the indicator is defined, the data is not collected yet), `to-define` (the indicator is not settled). Start at `to-define`.
- capabilities: optional, the capabilities the outcome speaks of (`[cap-relances]`); leave `[]` when it speaks of the whole product.
- No target, no role, no parent and no better-direction field: the target, its date and the role (north star, input, guardrail) are a row of the PRD's `## Outcomes` table, written by the PM; there is one level of outcomes.
- No owner, dates, readings, current value or health: git has the dates, and readings are out of v0.
Remove sections that do not apply (see each one); do not fill them with "N/A".
Shared conventions (placeholders, titles, origin tags, decision and question entries): `conventions.md`.
Update duty (version 1): none, this is the type's first template; the 0.13.0 migration writes it from the type it replaced (G-288). `agf-method entries` creates « Décisions » and « Questions ouvertes » with the first entry, « Décisions » first; an artefact keeps the sections it has where they are.
-->

# <out-nnn> · <titre>

## Changement visé

<!--
Who changes and how: the segment, and the change in its behaviour or perception that creates value. Two or three sentences, in business terms.
Say what the product can do about it; a change the product cannot influence is not an outcome.
-->

<Le segment et le changement de son comportement ou de sa perception.>

## Contribution

<!--
How the product contributes to the change: the capabilities or kinds of feature that move it, and what else moves it outside the product (season, market, another team), so a reading is not credited to the product alone.
Two to four lines.
-->

<Ce que le produit fait bouger, et ce qui le fait bouger en dehors du produit.>

## Indicateur

<!--
How the change is read: one row per version of the indicator, the current one last. A past row is never edited: a changed formula, population, period, unit or source is a new row `v<n+1>` with its `Depuis` date and a decision saying why; the PRD's target names the version it is expressed in.
Two people applying a row to the same data must get the same value: the formula states numerator, denominator and what happens with a zero denominator or missing data; the population states inclusions, exclusions and deduplication; the period states the window and time zone.
`Sens d'amélioration` is `hausse` or `baisse`. `Source` is the exact dataset, query or dashboard (with version) and the role that answers for it, never a vague system name. `Depuis` is the date (AAAA-MM-JJ) the version applies from.
In `draft`, write what is known and mark the rest `à préciser`.
-->

| Version | Formule | Population | Période | Unité | Sens d'amélioration | Source | Depuis |
|---|---|---|---|---|---|---|---|
| v1 | <…> | <…> | <…> | <…> | <hausse \| baisse> | <…> | <AAAA-MM-JJ> |

## Référence

<!--
The baseline: one row per indicator version that has one, the value read before the product acts on the change, its date and its origin tag (`[déclaré]`, `[document]`, `[mesure]`, `[observé]`, `[hypothèse]`) with where it comes from.
No baseline is invented: while `measurement` is not `available`, say in one line what is missing (data, instrumentation, access), who unblocks it and the next review, instead of the table.
-->

| Indicateur | Valeur de départ | Date | Origine |
|---|---|---|---|
| v1 | <valeur, unité> | <AAAA-MM-JJ> | <origine et source> |

## Effets pervers

<!--
What optimising the indicator could degrade or game, and which outcome or signal must not move for it (the PRD may hold that outcome as a guardrail). One line per effect; if none is plausible, say why in one line.
-->

- <effet, et ce qui ne doit pas se dégrader>

## Décisions

<!-- Optional: omit when none. Indicator versions (each starts a new comparable series), measurement state changes, and validation verdicts. This section is created by `agf-method entries` with the first entry: never write its heading, a placeholder or an entry by hand. Entries are written by the entries script, in the format of `conventions.md`, and never edited in place: a replaced decision or an answered question moves to the history (`conventions.md`). -->

- **d1** · <AAAA-MM-JJ> · <décision en une phrase>
  - Raison : <pourquoi>
  - Alternatives écartées : <options et pourquoi>
  - Décidé par : <rôle>

## Questions ouvertes

<!-- Optional: omit when none. Unresolved indicator or data issues. This section is created by `agf-method entries` with the first entry: never write its heading, a placeholder or an entry by hand. Entries are written by the entries script, in the format and lifecycle of `conventions.md`. -->

- **q1** · <AAAA-MM-JJ> · open · <question>
  - Posée par : <rôle>
  - Responsable : <rôle>
  - Bloquante : <oui | non>
