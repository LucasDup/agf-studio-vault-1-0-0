# Outcome

Read only when an outcome operation runs: create, update, add an indicator version, review, retire, or propose the north star.
Definition and gates: `{skill-root}/artefacts/outcome/` (`artefact.toml`, `template.md`, `checklist.md`, `example.md`).
Spoken in the PM's voice; use the product glossary's terms verbatim.

## Principles

- One outcome is one change in the behaviour or perception of a segment, which creates value and which the product can influence.
  An activity count that moves without anyone being better off is challenged; the signal of one feature stays in that feature's expected outcome, and a health metric (uptime, error rate) is not an outcome.
- Outcomes are recommended, never blocking: the PRD becomes `active` and a feature `validated` or `ready` without one.
  A team may start with a single outcome.
- An outcome holds no target, no role and no parent: the target, its date and the role (`north star`, `entrée`, `garde-fou`) are a row of the PRD's `## Outcomes` table (`| Outcome | Rôle | Indicateur | Cible | Échéance |`), one row per outcome the PM steers, the outcome cited as `out-<nnn> « <titre> »` and the indicator as its version and unit (`v1 · part des factures, %`).
  The PM chooses the Rôle of each row: one `north star` and at least one `garde-fou`; the four `prd-` warnings of `agf-method check` are fixed in that table, never by rewriting the outcome.
- No readings, no current value, no health, no owner field.
- Facts quoted as evidence (baseline, source) carry their origin tag.
  People are never named: the role that answers for the data is written in the `Source` cell.

## Create

1. Find the change: the segment and the change in its behaviour or perception (« Changement visé »), in two or three sentences, and what the product can do about it.
   Elicit it from the user; do not write it for them.
2. « Contribution »: what in the product moves it (capabilities, kinds of feature) and what moves it outside the product, so a reading is not credited to the product alone.
   List in `capabilities` the capabilities it speaks of, or leave `[]`.
3. « `Indicateur` »: the first row `v1`, filled so that two people applying it to the same data get the same value: Formule (numerator, denominator, zero-denominator and missing-data rule), Population, Période, Unité, Sens d'amélioration (`hausse` or `baisse`), Source (the exact dataset, query or dashboard, and the role that answers for it), Depuis (the date the version applies from).
   What is not known yet is `à préciser` while the outcome is `draft`; never invent it.
4. `measurement`: `available` when the current version can be read today, `to-instrument` when the indicator is settled but the data is not collected yet, `to-define` while the indicator itself is not settled (the template's default).
5. « Référence »: one row per indicator version that has a baseline (value, date, origin tag and where it comes from).
   While `measurement` is not `available`, write one line instead: what is missing (data, instrumentation, access), the role who unblocks it and the next review; never invent a baseline.
6. « Effets pervers »: what optimising the indicator could degrade or game, and which outcome must not move for it; or one line saying why nothing plausible does.
7. Get the ID: `agf-method ids next outcome --input '{"title": "…"}'` returns `{id, slug, file, path}` and creates nothing; write the template right after, with `status: draft`.
   Then `agf-method check --paths <file>`; fix the errors (`outcome-measurement` is a value outside the three).
8. When the PM steers it, add its row to the PRD's `## Outcomes` table in the same change (the target and the date as the PM gives them, never invented, and the Rôle the PM chooses: `north star`, `entrée` or `garde-fou`); propose the north star when the table has none, as a recommendation.

## Update

- Change only what the user asks and keep the history.
- A changed formula, population, period, unit or source is a new indicator version: add a row `v<n+1>` with its `Depuis` date, never edit a past row, record why as a decision (`agf-method entries decision <out-id> --input '<json>'`), add the new version's baseline to « Référence » when it is known, and tell the user that the PRD row's target is expressed in the old version until the PM restates it.
- A change of `measurement` is recorded as a decision when it changes what the PRD can read.
- A target change is a change of the PRD's row, recorded as a decision of the PRD.
- Unresolved indicator or data issues are questions of the outcome (`agf-method entries question`), never written by hand.

## Review

Run the Validate playbook (`{skill-root}/references/validate.md`) on the outcome.
The checklist dimensions: a change not an activity, influence and contribution, not a feature signal or a health metric, computable by anyone, population and period, unit and direction, exact source, honest versions, honest baseline, measurement state matching the text, perverse effects named, lean.
An outcome that is only an activity count, a vague source, an edited past version or a missing perverse effect are the usual findings.

## Activate and retire

- `active`: the change is named and the product can influence it, the current « `Indicateur` » row is filled and unambiguous, and with `measurement: available` the baseline of the current version is in « Référence » with its date and origin.
  Use `agf-method transition set <id> active` and confirm the `to_confirm` part with the user.
- `retired` (final): no feature that is `draft`, `validated`, `ready` or `in-progress` and no live opportunity still lists it in `outcomes`, and the PRD's row is removed or changed in the same move.
  To revive a retired outcome, create a new one that cites the old one.
- The PM approves an activation, including when the skill runs during onboarding.

## Close

Log the outcome event (`agf-method logs event`, type `outcome`, the outcome's ID as `artefact`) and name the next step: features that target the outcome (`agf-feature`).
