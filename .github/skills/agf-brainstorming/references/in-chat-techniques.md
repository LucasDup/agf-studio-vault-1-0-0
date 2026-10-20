# Choosing techniques in the conversation

You pick the batch in the conversation. **3 to 4 techniques is the sweet spot.**
Present the four ways below, in French (this is the one allowed menu), and wait for the user's pick.

- **Chosen by the facilitator (default).** From the goal and the `categories` map, name a batch of 3 to 4.
  Confirm exact names with a targeted `list --category` on only the categories you are drawing from; never enumerate the library to choose.
- **Browse.** The user names techniques they know or browses a category: show the index (name and gist) of that category with `list --category`, let them choose, and `show` gives the full method of each technique kept.
- **Category.** The user names one or more categories; `random --category` draws the batch from them.
  No listing needed.
- **Inventive flow.** Invent at least 3 techniques, announce the order before the first, touch no script.
  Log each one's name and description so you can offer to save a keeper to `{workflow.additional_techniques}` (through `agf-customize`) at wrap-up.

The library is large: never pull it whole into context.
The only way in is the script, always passing `--file {workflow.brain_methods}`.
Subcommands of `uv run {skill-root}/scripts/brain.py --file {workflow.brain_methods}`:

Every call prints one JSON object (`{"categories": [...]}` or `{"techniques": [...]}`).

- `categories`: names and counts; the cheap survey map.
- `list --category X [--category Y]`: the index (name and gist) for those categories.
  A bare `list` is refused by the script.
- `random --category X [...] -n 4`: draw a batch blind, listing nothing.
- `show "<name>"`: one technique's full method; call it only the moment it is about to run.

The catalogue is in French: names and categories are French, and the French name is a technique's key.
Treat `{workflow.additional_techniques}` as first-class entries (new categories included).
To include them in a command, first write the list as JSON (a list of `{category, technique_name, description}` objects) to `{project-root}/agf-method/sessions/<name>.extra-techniques.json`, then pass `--extra <that file>` before the subcommand.
The gist from `list` usually suffices to propose and run a technique; reach for `show` only for deeper mechanics.
