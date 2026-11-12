# Outcome validation checklist

Findings are reported in French. Structure is deterministic (mirrored in `artefact.toml`); Content is judgment; Gates apply when the status changes.

## Structure

- [ ] Frontmatter has `id` (`out-<nnn>`, lowercase), `type: outcome`, `title`, `status`, `template_version`, `measurement`, in that order, then `capabilities`.
- [ ] `status` is one of `draft`, `active`, `retired`, and a change follows an allowed transition (retired is final).
- [ ] `measurement` is one of `available`, `to-instrument`, `to-define` (`agf-method check` reports another value).
- [ ] `capabilities` is empty or a list of existing capability IDs.
- [ ] Links use IDs, never paths; no reverse link is stored (features, opportunities and the PRD's `## Outcomes` rows pointing here are computed).
- [ ] Sections `Changement visé`, `Contribution`, `Indicateur`, `Référence`, `Effets pervers` are present, in that order.
- [ ] `Indicateur` is a table with the columns Version, Formule, Population, Période, Unité, Sens d'amélioration, Source, Depuis, one row per version (`v1`, `v2`…), the current one last.
- [ ] `Référence` is a table with the columns Indicateur, Valeur de départ, Date, Origine, or one line saying what is missing while `measurement` is not `available`.
- [ ] No target, target date, role or better-direction field: they are a row of the PRD's `## Outcomes` table.
- [ ] No placeholder, no `<!-- -->` comment left; no personal name, no date or reading in the frontmatter.

## Content

- [ ] **A change, not an activity.** The outcome names a segment and a change in its behaviour or perception that creates value; a vanity or activity count that moves without anyone being better off is challenged.
- [ ] **The product can influence it**, and `Contribution` says what else moves it, so a reading is not credited to the product alone.
- [ ] **Not a feature signal or a health metric.** The signal that one feature works is in that feature's expected outcome; uptime or error rates are not outcomes.
- [ ] **Computable by anyone.** Two people applying the current `Indicateur` row to the same data get the same value: numerator, denominator, zero-denominator and missing-data rules are stated.
- [ ] **Population and period are explicit:** inclusions, exclusions, deduplication, window, time zone, late data.
- [ ] **Unit and better direction** are stated, and the direction matches the change.
- [ ] **Source is exact** (dataset, query or dashboard) and the role that answers for the data is named, not a person.
- [ ] **Versions are honest:** a changed formula, population, period, unit or source is a new row with a decision; no past row was rewritten.
- [ ] **Baseline is honest:** each row of `Référence` has a value, a date and an origin tag (`conventions.md`); nothing is invented to fill it.
- [ ] **`measurement` matches the text:** `available` only when the current version can be read today.
- [ ] **Perverse effects named** when optimising the indicator could be gamed, with what must not degrade.
- [ ] **Lean:** no readings, current value, target, health or owner field; no sentence that repeats another.
- [ ] The product glossary's terms are used verbatim.

## Gates

- [ ] **draft:** `Changement visé` is filled; unknown indicator cells say `à préciser`; `measurement` is `to-define` until the indicator is settled.
- [ ] **active:** the change is named and the product can influence it; the current `Indicateur` row is filled and unambiguous; with `measurement: available`, the baseline of the current version is in `Référence` with its date and origin; `Effets pervers` is filled or says why not.
- [ ] **retired:** no feature that is `draft`, `validated`, `ready` or `in-progress` and no live opportunity still lists it in `outcomes`; the PRD's `## Outcomes` row is removed or changed in the same move.
- [ ] Outcomes are recommended, never blocking: the PRD becomes `active` and a feature `validated` or `ready` without one.
