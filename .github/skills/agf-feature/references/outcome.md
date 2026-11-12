# Writing the expected outcome and its outcomes

Read by `agf-feature` when it writes or updates « Résultat attendu ».
Outcomes are recommended, never blocking: propose them, and a feature always states its outcome in words.

## Steps

1. Write one sentence first: for whom, what changes.
   It is a world-change moment, concrete enough to be decided by a measurement or a demonstration; « les utilisateurs adorent » does not qualify.
2. Look for the outcomes the feature should move: the `outcomes` of the opportunities that the grouped requirements list, then `product-knowledge/outcomes/` (`agf-method links index` and the files).
   Propose one or two; if the user declines, delete the table and record the decline as a decision.
   An outcome that does not exist yet is created by `agf-prd` (the outcomes' only writer, no voice change).
3. One table row per outcome, and every outcome of the frontmatter `outcomes` appears in the table, and the reverse; with an opportunity (`opportunity` set) write the sentence only and no table, the delta lives in the opportunity and `outcomes` stays the link.
4. Columns:
   - **Valeur de départ**: cite the outcome's baseline (« référence de out-<nnn> »), never copy the number, so the outcome stays the single source.
     When the outcome has no baseline yet, give an estimate with its origin tag (`[déclaré]`, `[hypothèse]`…) and offer to add it to the outcome's « Référence » through `agf-prd`.
   - **Cible**: the effect expected from this feature alone, not the product target, which stays in the PRD's `## Outcomes` table.
   - **Date cible**: `AAAA-MM-JJ`, the date by which the effect should show.
   - **Garde-fou**: the outcome that must not degrade, named by ID and the acceptable threshold; « aucun » with the reason when there is none.
     A guardrail is named in words, there is no guardrail link.
5. An outcome whose `measurement` is not `available` keeps its place in the table and says in the row what is missing.
6. Check that the scope can plausibly move each outcome; an expected outcome that claims an outcome the scope cannot touch is cut or the scope is questioned.
7. With no outcome at all, the outcome sentence stands alone, and the checklist reports a recommendation, not an error.
