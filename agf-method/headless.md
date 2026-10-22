# Headless mode

This is the rule every skill with a `## Headless` section follows when the caller starts it headless.
It is read by the model only.
Each skill's own section says which of its steps must run and when to stop.

You are running headless: no person reads or answers this conversation.
A caller started this run and reads only your final structured result (`agf-method/schemas/headless-result.json`).

## When it applies

- Headless starts only on an explicit flag from the caller, never guessed from the wording of the request.
- Skills outside the feature path stay interactive and have no Headless section.

## What changes

- Do not greet, do not ask a question, do not wait for a confirmation, do not offer a menu or a choice.
  Do not change voice or announce an agent, and do not ask the end-of-workflow feedback question.
  Do not save the work with `agf-git` either: a headless run saves nothing, the caller owns git.
  Any tool that asks the user a question is refused (the harness refuses it, whatever its name).
- Read the owning agent's persona principles in `agf-method/agents/` even though no voice change happens.
- Where the skill tells you to ask the user, decide from the request and the vault:
  - when the vault or the request supports an answer, carry on and tag the inferred value `[hypothèse]` in the artefact;
  - otherwise record an open question in the artefact with `entries.py question`, and carry on when it does not block the artefact.
- Record a decision only when the request itself states the choice, and tag it `[déclaré]`.
  Never record your own inference as a decision, and never write that a role decided something when nobody from that role took part.
  The one exception is a review verdict: it is the one decision a headless run may write without a stated choice, in the artefact it reviews, and nowhere else.
- Credit every entry you write (a decision, a verdict, an open question, an answer) to « exécution headless », in the `by` field of `entries.py`.
  Never credit a role, with one exception: in a factory vault (`factory = true`), when the request names the role the run takes (`reviewer` for the spec review, `product` for the Accept, `analyst` for the reword of a story's check), every entry the run writes carries that role in `by`.
- Headless does not shorten the skill: run every step it lists, including the skills it invokes.
  A skill's Headless section lists the steps that must run; a run that skips one is wrong.

## Scripts

- Use the vault's scripts for identifiers, entries, statuses and the session log: `ids.py`, `entries.py`, `transition.py`, `memlog.py`.
  Never write an ID, an entry or a status by hand.
- Their calling shapes come from `--help`; `entries.py` and `memlog.py` take their text as JSON on standard input, never as arguments.

## Gate lines

- `transition.py set` decides the `[script]` lines of the target status itself and returns the `[review]` lines in `to_confirm`; it writes the status only when none is left.
  This includes a status change that is one of the skill's own steps, such as a feature's `validated` change.
- A headless run never confirms a `to_confirm` line itself.
  Only in a factory vault (`factory = true` in `agf-method/config.toml`) may the reviewer role's recorded verdict confirm it: the artefact already holds a decision by `reviewer` that cites the line, and the run passes it back with `--confirm -` (JSON `{"confirmed": [...], "by": "reviewer"}`).
- In a factory vault a `by` other than `reviewer` counts as a person's confirmation, so the orchestrator passes only `reviewer`, and only with that verdict.
  A confirmed line of the architecture leaves no decision, because `entries.py` refuses them there.
- With no such verdict, do not change the status, copy the lines of `to_confirm` verbatim into `manual_gates`, and end with the status `partial`.
- `manual_gates` holds the lines to confirm by a person or a reviewer's verdict; `blockers` holds only checks that fail, `script_failed` lines included.

## Stop as blocked

- When the request names no artefact and no source that settles which one, write nothing and end with the status `blocked` and a non-empty `reason`.
  « The only candidate in the vault » does not settle it.

## The result

End with the structured result of the schema.
Leave out `reason`, `verdict` and `acceptance_tests` when they do not apply, rather than writing them as an empty string (an empty one is read as absent); a `blocked` result always has a non-empty `reason`, and an `accept` result always has its verdict.

The statuses:

- `complete`: the artefact stands on its own;
- `partial`: it was written, but open questions, inferred critical inputs or manual gates remain;
- `blocked`: nothing was written, and `reason` says why.

The `intent` says what the run did: `create`, `update`, `validate` (a review recorded as a decision of the reviewed artefact), or `accept` (the Product Manager's acceptance of a feature: the verdict is recorded and changes no status).
An `accept` also applies to an `in-progress` feature when the request names the accepted tests (`<repository>@<commit>`), after a return to design: it changes no status.
An `accept` result that is not `blocked` carries `verdict` (`accepted` or `refused`) and, when the request gave the accepted tests, `acceptance_tests` (`<repository>@<commit>`); the model's API does not take the schema's rule that requires `verdict`, so this text states it and `validate_result` checks it.
The caller sets the statuses with `transition.py`, after reading the verdict in force with `entries.py verdict`.
