# KPI validation checklist

Findings are reported in French. Structure is deterministic (mirrored in `artefact.toml`); Content is judgment; Gates apply when the status changes.

## Structure

- [ ] Frontmatter has `id` (`kpi-<nnn>`, lowercase), `type: kpi`, `title`, `status`, `template_version`, `scope`, in that order, then `contributes_to`.
- [ ] `status` is one of `draft`, `not-measurable`, `active`, `retired`, and a change follows an allowed transition (retired is final).
- [ ] `scope` is `product` alone, or a list of existing capability IDs.
- [ ] `contributes_to` is empty or one existing KPI ID, not itself, and its chain has no cycle.
- [ ] Links use IDs, never paths; no reverse link is stored (features and opportunities pointing here are computed).
- [ ] Sections `Résultat attendu`, `Formule`, `Cible` are present; `Mesurabilité` exists only when `not-measurable`.
- [ ] No placeholder, no `<!-- -->` comment left; no personal name, no date or reading in the frontmatter.

## Content

- [ ] **Outcome, not activity.** The KPI validates the product's thesis for a named beneficiary; a vanity or activity count that moves without the user being better off is challenged.
- [ ] **Computable by anyone.** Two people applying `Formule` to the same data get the same value: numerator, denominator, zero-denominator and missing-data rules are stated.
- [ ] **Population and period are explicit:** inclusions, exclusions, deduplication, window, time zone, late data.
- [ ] **Unit, precision and better direction** are stated, and the direction matches the outcome.
- [ ] **Source is exact** (dataset, query or dashboard) and the data owner is a role in an organisation, not a person.
- [ ] **Counter-metric named** when optimising the KPI could be gamed: `Cible` says which KPI must not degrade and why.
- [ ] **Baseline is honest:** it has a value, unit, period and an origin tag (`conventions.md`); nothing is invented to fill the field.
- [ ] **Target is judgeable:** a value and a date a reviewer can later check, with a one-line rationale; the ambition is plausible against the baseline.
- [ ] **Scope fits:** a capability list covering more than half of the capabilities is a warning; consider `product`.
- [ ] **Lean:** no readings, current value, health or owner field; no sentence that repeats another.
- [ ] The product glossary's terms are used verbatim.

## Gates

- [ ] **draft:** `Résultat attendu` and `scope` are filled; unknown formula lines say `à préciser`.
- [ ] **not-measurable:** a concrete blocker, who unblocks it and the next review date; no baseline invented.
- [ ] **active:** every `Formule` line is filled and unambiguous; baseline (with origin), target and target date are set; source is reachable and the data owner is named by role.
- [ ] **retired:** no feature that is `draft`, `validated`, `ready` or `in-progress` still has it as an expected outcome; `contributes_to` links from active KPIs are moved or removed in the same change.
- [ ] KPIs are recommended, never blocking: the PRD becomes `active` and a feature `validated` or `ready` without one.
