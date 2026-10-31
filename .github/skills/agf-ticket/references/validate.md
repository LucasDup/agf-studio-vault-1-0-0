# Validating a ticket

Read by `agf-ticket` for a validation (intent Validate, or before a status change).
Forked from `bmad-ticket/references/validate.md`, reduced to the checks of one ticket and of its set.
The result is given in the conversation, in the format of `{project-root}/agf-method/findings.md`, in French; no report file is written.

## Steps

1. Read the ticket and its type's checklist: `../artefacts/story/checklist.md`, `../artefacts/spike/checklist.md` or `../artefacts/bug/checklist.md`.
   The analyst's principles (precision, evidence, every voice) add to it.
2. Run `agf-method check --paths <file>`: what the script finds (links, IDs, frontmatter, conflict markers) goes into the mechanical notes as it is, not redone by hand.
3. Before a status change, run `agf-method transition set <id> <status> --check-only` and take over its findings; what it returns as `to_confirm` is confirmed with the user.
4. Walk the Structure, Content and Gates parts of the checklist.
   Give a verdict per content dimension (`solide`, `correcte`, `mince`, `cassée`, `sans objet`), backed by quotes.
   Write a finding only when it adds information, with its location (section, `req-245#ac2`, `sty-014#c1`), the expression in question, its severity and a proposed fix.
5. When subagents are available, hand the content lens to one of them (fresh context, only the ticket, its feature, its requirements and the checklist): it returns only the compact summary (overall verdict, verdicts per dimension, number of findings per severity, its two to five main findings); otherwise (none available, or none can start, as in a headless run) do it yourself after the Structure part.

## The three checklists

- **Story**: the title says what exists or works when done; a one-sentence description; `requirements` filled or a stated reason; criteria cited from the requirements (resolving, none copied) or written as story-only checks; one slice for a working session; no source-code path outside « Références ».
- **Spike**: the question is named, with who waits on the answer and where it is recorded; a time box; the approach; the criteria say what answer is enough; material in the body.
- **Bug**: a reproduction someone who was not in the conversation can follow, with actual and expected values; a cause hypothesis that prescribes no fix; severity with its reason; the broken requirement cited; runnable criteria including the tests that cover the fix and the no-change-needed outcome.

For a set of tickets of one feature (on request), also check that every `depends_on` resolves, that none is `dropped` or part of a cycle (`agf-method tickets status` reports them as `problems`), and that no prerequisite is missing: a ticket that needs another one's result must list it.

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
For each, the user chooses: fix (the skill applies it, then revalidates what changed), discuss, defer (an open question of the ticket through `agf-method entries question`, with an owner and a review date) or ignore (recorded as a decision when it concerned a rule).

## Recording

Give the verdict in the conversation, then record it as a decision of the validated ticket with `agf-method entries decision <id> --input '<json>'`: the overall verdict, the findings fixed, deferred or ignored, and the reason.
