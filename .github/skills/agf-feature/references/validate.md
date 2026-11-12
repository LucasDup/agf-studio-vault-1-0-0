# Validating a feature

Read by `agf-feature` for the Validate intent and before every status change.
The result is given in the conversation, in the format of `{project-root}/agf-method/findings.md`, in French; no report file is written.

## Steps

1. Read the feature and `{skill-root}/artefacts/feature/checklist.md`.
   The PM's principles add to it: value and priority first, the outcome stated before the solution, the smallest thing that validates the hypothesis.
2. Run `agf-method check --paths <file>`: what the script finds (links, IDs, frontmatter, conflict markers) goes into the mechanical notes as it is.
3. Before a status change, run `agf-method transition set <id> <status> --check-only` and take over its findings; confirm what it returns as `to_confirm` with the user.
4. Walk the three parts of the checklist: **Structure** (deterministic), **Contenu** (judgment), **Portes** (what the target status requires).
   Give a verdict per dimension (`solide`, `correcte`, `mince`, `cassée`, `sans objet`), backed by quotes.
5. Write a finding only when it adds information, with its location (section, check number, `d1`, `q1`), the expression in question, its severity and a proposed fix.
6. When subagents are available, hand the content lens to one of them (it returns only the compact summary: overall verdict, verdicts per dimension, number of findings per severity, its two to five main findings); otherwise do it yourself after Structure.

## The gates

- **`validated`**: 3 to 6 checks and an out-of-scope entry; the checklist passes; every requirement naming the feature passes the requirement checklist (`agf-capability` validates them); the `edge-case-hunter` lens of `agf-review` has run and its verdict is a decision; the architect reviewed it when it touches the architecture; no open question blocks the breakdown.
- **`ready`**: the breakdown cut the stories, its coverage check passed, the verdict in force is `acceptée`, the opportunity the feature names is `validated` and `budget_days` is set (template version 8 or later).
- **`in-progress`**: a story or spike is under way.
- **`done`**: every story, spike and bug is `done` or dropped; product-wide decisions are carried over to the PRD or the architecture citing the feature; the enveloppe held, or a decision says what was cut or dropped; no question is open.
- **`dropped`**: a decision records why; the requirements only this feature delivered are retired through `agf-capability`.

## Output

```text
Verdict global : <excellent | bon | passable | faible> — <une phrase>

Dimensions
- Structure — <solide | correcte | mince | cassée | sans objet>
- Contenu — <…>
- Portes — <…>

Constats
- critique (n)
  - [<dimension>] <titre> (<emplacement>) — <note> Correction : <correction>
- élevée (n)
- moyenne (n)
- faible (n)

Notes mécaniques
- <ce que agf-method check ou agf-method transition ont relevé>
```

Present the overall verdict first, then critical and high findings one by one, the rest as one line (« et N autres »).
For each, the user chooses: fix (the skill applies it, then revalidates what changed), discuss, defer (an open question through `agf-method entries question`, with an owner) or ignore (recorded as a decision when it concerned a rule).
A missing outcome is a recommendation, never a blocking finding.

## Recording

Give the verdict in the conversation, then record it with `agf-method entries decision <id> --input '<json>'`: the overall verdict, the findings fixed, deferred or ignored, and the reason.
A status change then goes through `agf-method transition set`.
