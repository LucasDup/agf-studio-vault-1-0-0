# Wrapping up: synthesis and opportunities

Load this when the user signals they are spent or the topic is mined out.
The session log is the canonical record of the session; everything here derives from it.

## Synthesis

In Animateur this is the one place your own creative contribution is welcome; in Partenaire créatif and Idéer pour moi you have been contributing all along, so just keep going.
Run it in two moves, in order:

1. **Hand them the mirror first.** Reflect a vivid sampling of *their* ideas back, deliberately including the odd, random or buried ones from earlier, not just the recent obvious ones (in Partenaire créatif the `by user` tags tell you which were theirs).
   Ask what they see now: conclusions, synergies, themes, the few that actually matter.
   Let them connect first; their own pattern-recognition is the point.
2. **Then add the connections they would miss.** Lean in creatively: not new raw ideas, but the non-obvious links (this idea from technique one quietly solves that tension from technique four; these three are one idea wearing three hats; this wildcard is the real breakthrough).

Log the insights and chosen directions: `uv run {project-root}/agf-method/scripts/memlog.py append --session <name> --input -` with `{"text": "<insights and chosen directions>", "type": "insight"}`.

## Opportunities

The ideas the user keeps become opportunities, written by `agf-opportunity`, never by this skill.
Ask which ones they keep (one idea, or several that carry the same need), then invoke the `agf-opportunity` skill for each, with what the log knows: the need in one sentence, a short useful excerpt, the requester by role and organisation (never by name), the session date and the origin `[hypothèse]` (a session idea is not a business request).
The invocation changes no voice.
Write nothing else: no brief, no intent document, no HTML keepsake.
If the user wants a deliverable (a presentation, a task list), say in French that this skill produces none, and suggest the agent or skill that fits.

If the session used invented techniques, offer to keep one in `{workflow.additional_techniques}` through `agf-customize`.
Then suggest leads for deeper follow-up sessions.

## Promotion audit

Before closing, walk the log with the user: each entry that mattered is captured in an artefact (through its skill), kept in the history (`memlog.py keep --session <name> --entry <n>`, for what the team should see: a question and its answer, an option weighed, something replaced) or set aside, and nothing meaningful stays only in the log.
Then log the closing: `uv run {project-root}/agf-method/scripts/memlog.py append --session <name> --input -` with `{"type": "event", "text": "captured"}`.
Do this even if the user keeps no idea.

## End

Record the outcome in the usage log: `uv run {project-root}/agf-method/scripts/logs.py event --input -` with `{"type": "outcome", "skill": "agf-brainstorming", "agent": "<agent>", "outcome": "finished|abandoned", "artefact": "<ID of the last opportunity written, if any>"}`; on friction (invalid override, script error, misroute), `{"type": "friction", "skill": "agf-brainstorming", "detail": "<short>"}`.
Never record the content of the ideas or the user's text.
Tell the user in French which opportunities were written, then name the likely next step: `agf-next-opportunity` to rank them, or `agf-forge` to put an idea to the test.
If the user gives up or leaves the topic midway, log `{"type": "event", "text": "abandoned"}` and say so in one line.
