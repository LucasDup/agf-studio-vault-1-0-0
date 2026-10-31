# Writing the expected outcome and its KPIs

Read by `agf-feature` when it writes or updates « Résultat attendu ».
The KPIs are recommended, never blocking: propose them, and a feature always states its outcome in words.

## Steps

1. Write one sentence first: for whom, what changes.
   It is a world-change moment, concrete enough to be decided by a measurement or a demonstration; « les utilisateurs adorent » does not qualify.
2. Look for the KPIs the feature should move: the `kpis` of the opportunities that the grouped requirements list, then `product-knowledge/kpis/` (`agf-method links index` and the files).
   Propose one or two; if the user declines, delete the table and record the decline as a decision.
   A KPI that does not exist yet is created by `agf-prd` (the KPIs' only writer, no voice change).
3. One table row per KPI, and every KPI of the frontmatter `kpis` appears in the table, and the reverse.
4. Columns:
   - **Valeur de départ**: cite the KPI's baseline (« référence de kpi-<nnn> »), never copy the number, so the KPI stays the single source.
     When the KPI has no baseline yet, give an estimate with its origin tag (`[déclaré]`, `[hypothèse]`…) and offer to add it to the KPI through `agf-prd`.
   - **Cible**: the effect expected from this feature alone, not the product target, which stays in the KPI.
   - **Date cible**: `AAAA-MM-JJ`, the date by which the effect should show.
   - **Garde-fou**: the KPI that must not degrade, named by ID and the acceptable threshold; « aucun » with the reason when there is none.
     A guardrail is named in words, there is no guardrail link.
5. A `not-measurable` KPI keeps its place in the table and names its blocker in the row.
6. Check that the scope can plausibly move each KPI; an outcome that claims a KPI the scope cannot touch is cut or the scope is questioned.
7. With no KPI at all, the outcome sentence stands alone, and the checklist reports a recommendation, not an error.
