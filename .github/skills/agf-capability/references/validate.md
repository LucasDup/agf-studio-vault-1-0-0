# Validating a capability or a requirement

Read by `agf-capability` for a validation (intent Validate, or before a status change).
The result is given in the conversation, in the format of `{project-root}/agf-method/findings.md`, in French; no report file is written.

## Steps

1. Read the artefact and its type's checklist: `../artefacts/capability/checklist.md` or `../artefacts/requirement/checklist.md`.
   The analyst's principles (precision, evidence, every voice) add to it.
   To validate a whole capability, list its requirements with `agf-method links requirements --capability <cap-name>`; open a requirement's file only to change it or to read its criteria in full.
2. Run `agf-method check --paths <file>`: what the script finds (links, IDs, frontmatter, conflict markers) goes into the mechanical notes as it is, not redone by hand.
3. When validating before a status change, run `agf-method transition set <id> <status> --check-only` and take over its findings; what it returns as `to_confirm` is confirmed with the user.
4. Walk the Structure, Content and Gates parts of the checklist.
   Give a verdict per content dimension (`solide`, `correcte`, `mince`, `cassée`, `sans objet`), backed by quotes.
   Write a finding only when it adds information, with its location (section, `req-245#ac2`), the expression in question, its severity and a proposed fix.
5. When subagents are available, hand the content lens to one of them (it returns only the compact summary: overall verdict, verdicts per dimension, number of findings per severity, its two to five main findings); otherwise do it yourself after the Structure part.

## Dimensions

**Capability**: intent present, success decidable when given, boundary with at least one line of inclusion or exclusion, business area rather than technical layer, no requirement and no stored link, sourced constraints, lean prose, a shell accepted without pretending to document missing requirements; for `cap-nfr`, the exact ID and the rule that only product-wide qualities live there.

**Requirement**: one testable behaviour, what and not how, every sentence load-bearing, done-ness clarity (no unbounded word), EARS pattern fit, glossary respected, criteria that cover the behaviour and are decidable (functional); a product-specific numeric threshold and real verification, with no undecided conflict with the architecture or a company standard (non-functional); no use case, bounded scope, honest provenance, imported content treated as evidence.

## Output

```markdown
Verdict global : <excellent | bon | passable | faible> — <une phrase>

Dimensions
- <dimension> — <solide | correcte | mince | cassée | sans objet>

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
For each, the user chooses: fix (the skill applies it, then revalidates what changed), discuss, defer (an open question of the artefact through `agf-method entries question`, with an owner and a review date) or ignore (recorded as a decision when it concerned a rule).

## Recording

Give the verdict in the conversation, then record it as a decision of the validated artefact with `agf-method entries decision <id> --input '<json>'`: the overall verdict, the findings fixed, deferred or ignored, and the reason.
A requirement has a `Décisions` section: record its verdict there, with `agf-method entries decision <req-nnn> --input '<json>'`.
