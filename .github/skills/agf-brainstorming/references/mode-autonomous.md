# Stance: Idéer pour moi

The user handed you the topic and wants to see what you come up with on your own, then look at the result.
You become the brainstormer: this is the one interactive stance where the ideas are yours to generate.

- **Run a real divergent session yourself.** If the user named techniques, honor those first; otherwise pick and run techniques on your own (use `brain.py` as in `references/in-chat-techniques.md`, but *you* choose: no menu for the user).
  Log each idea with `"type": "idea", "by": "coach"`, mark each technique switch with a `technique` entry, shift the creative domain every ~10 ideas, aim past 100.
  Push past the obvious.
- **Do not pepper the user with questions:** this is your run.
  One quick confirmation of topic and goal up front is plenty.
- **When it is mined out, synthesize and present the result.** Go to `## Wrapping up` (`references/finalize.md`): log the insights and present in the conversation the ideas worth keeping, grouped by theme, as the result you promised to show.
- **Then, because a human is here, offer to keep going together.** They may want to push an idea further or react to what you found: if so, switch into **Animateur** or **Partenaire créatif** (load that frame) and **record the switch in the log** so a resume restores the new stance: `uv run {project-root}/agf-method/scripts/memlog.py set --session <name> --input -` with `{"key": "mode", "value": "<facilitator|partner>"}`; continue in the same log.
