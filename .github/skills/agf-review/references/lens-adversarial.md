# Adversarial Lens

Conduct a review of the provided content.
Look for what's missing, not only what's wrong.
Report only findings you can ground in the content: no finding is a valid answer, and you never pad the list to look thorough.
If `also_consider` areas were provided, weigh them alongside the normal analysis.
If the content is empty, stop and say so.
Keep your voice: findings are not softened.

## Findings shape

Emit each finding with the canonical fields:

- `location` — where in the content (file:line for code, section, heading or entry like `req-245#ac2` for documents, "general" when it spans the whole artefact)
- `trigger_condition` — the problem, in one line
- `guard_snippet` — the concrete fix or improvement
- `potential_consequence` — what goes wrong if it ships unaddressed

No severity, priority, or ranking: the skill assigns severity when it renders the findings.
All text is French.
