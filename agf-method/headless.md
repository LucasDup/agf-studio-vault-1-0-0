# Headless mode

This is the rule every skill with a `## Headless` section follows when the caller starts it headless.
It is read by the model only.
Each skill's own section says which of its steps must run and when to stop.

You are running headless: no person reads or answers this conversation.
A caller started this run and reads only your final structured result (`agf-method/schemas/headless-result.json`).

## When it applies

- Headless starts only on an explicit flag from the caller, never guessed from the wording of the request.
- Skills outside the feature path stay interactive and have no Headless section.
  The headless-capable skills are the ones with a `## Headless` section: `agf-architecture`, `agf-breakdown`, `agf-capability`, `agf-company-knowledge`, `agf-feature`, `agf-next-opportunity`, `agf-opportunity`, `agf-prd`, `agf-review`, `agf-ticket` and `agf-ux`.

## A skill without a Headless section

- `agf-onboarding`, `agf-feedback`, `agf-inbox` and every other skill without a `## Headless` section ask questions, so they do not run headless: write nothing, run no step of the skill, and end with the status `blocked` and a `reason` that names the skill and says it has no headless mode.
- The result is `blocked`, not a new outcome: it is the one unsuccessful status the caller already handles (it reads `reason` and stops the step), so no caller needs to know a new value.
  A skill never falls back on its interactive path in a headless run, because there is no one to answer.
- The schema requires an `intent`: write the `intent` of the request (`create`, `update`, `validate` or `accept`), or `create` when the request names none.

## What the caller provides

- The session-level instruction: the run is headless, which is this file, and the request is the one named skill's.
  The message text alone did not hold in an SDK run (the agent skipped `agf-method memlog init`), so the caller states it in the system prompt of the session.
- The allowed tools: the read and edit tools and the shell commands `agf-method …` (and `uv run …` for a skill's own scripts); no tool that asks the user a question.
- The vault at the working directory (the nearest folder above it holding `agf-method/`), and the request piped or written in the prompt.
- The git save: the run saves nothing, so the caller commits the vault itself with `agf-method vault-git save --message "<text>"` once it has read the result; the skill `agf-git` is not run.

## What changes

- Do not greet, do not ask a question, do not wait for a confirmation, do not offer a menu or a choice.
  Do not change voice or announce an agent, and do not ask the end-of-workflow feedback question.
  Do not save the work with `agf-git` either: a headless run saves nothing, the caller owns git.
  Any tool that asks the user a question is refused (the harness refuses it, whatever its name).
- Read the owning agent's persona principles in `agf-method/agents/` even though no voice change happens.
- Where the skill tells you to ask the user, decide from the request and the vault:
  - when the vault or the request supports an answer, carry on and tag the inferred value `[hypothèse]` in the artefact;
  - otherwise record an open question in the artefact with `agf-method entries question`, and carry on when it does not block the artefact.
  A design run on a feature that is `validated` never ends with a blocking question open (`agf-method check` reports `status-rule`): it answers it, makes it non-blocking with an owner, or moves the feature back to `draft` with `agf-method transition`.
- Record a decision only when the request itself states the choice, and tag it `[déclaré]`.
  Never record your own inference as a decision, and never write that a role decided something when nobody from that role took part.
  The one exception is a review verdict: it is the one decision a headless run may write without a stated choice, in the artefact it reviews, and nowhere else.
- Credit every entry you write (a decision, a verdict, an open question, an answer) to « exécution headless », in the `by` field of `agf-method entries`.
  The method's own credit forms are « exécution headless » and `reviewer`; `by` is written as given, so a coordinated run that acts on an owner's instruction passes that role (`product`, `analyst`, `architect`) and never repeats the credit in the decision's text.
  Never credit a role, with one exception: in a factory vault (`factory = true`), when the request names the role the run takes (`reviewer` for the spec review, `product` for the Accept, `analyst` for the reword of a story's check), every entry the run writes carries that role in `by`.
- Headless does not shorten the skill: run every step it lists, including the skills it invokes.
  A skill's Headless section lists the steps that must run; a run that skips one is wrong.

## A finding sent to an artefact's skill

A skill that holds a review's finding about another type's artefact (`agf-feature` about a requirement) sends it to the owning skill, which updates the artefact instead of turning the finding into a question.
The finding is written in the request as this JSON, once, and the owning skill's Headless section cites this form:

```
{"finding": {"reviewer": "<reviewing skill>", "artefact": "<ID reviewed>", "text": "<the finding, quoted>", "gravity": "critique|élevée|moyenne|faible", "criterion": "<req-nnn#acN, when the finding concerns one>"}, "by": "<reviewing role>"}
```

- `by` is the role that reviewed (`reviewer` in a factory vault); without it the credit is « exécution headless » as above.
- The result needs no new key: the updated or created artefact is in `artefacts`, and the criterion concerned (`req-nnn#acN`) is named in `summary` and in the decision's text.

## A run that checks another run's files

A check that asks for a reader who did not write the work (the independent reader of `agf-breakdown`) cannot use a subagent headlessly, so it is a second headless run of the same skill with the intent `validate`, given only the files the first run wrote.

- The first run does not wait for it: it ends with its own status and adds one line to `assumptions`, `independent reader pending: <artefact ID>`.
  The line goes in `assumptions` because `manual_gates` is for a person or a reviewer, `blockers` is for a check that failed and `open_questions` is for a choice nobody made; none of them says « a caller must launch a run ».
- The caller launches the second run, with the intent `validate` and the artefact ID, and nothing from the first run: no session log, no conversation, no summary.
- The second run reads the files, writes only the verdict decision, and returns its compact summary in `assumptions`.

## Scripts

- Use the vault's scripts for identifiers, entries, statuses and the session log: `agf-method ids`, `agf-method entries`, `agf-method transition`, `agf-method memlog`.
  Never write an ID, an entry or a status by hand.
- Their calling shapes come from `--help`; `agf-method entries` and `agf-method memlog` take their text as JSON through `--input`, never as positional arguments.
- Give that JSON in a quoted here-document (`agf-method … --input - <<'EOF'`), never `echo '…' |`: a French apostrophe ends a single-quoted string.
  A script run with nothing piped refuses at once with the exit code 2.

## Gate lines

- `agf-method transition set` decides the `[script]` lines of the target status itself and returns the `[review]` lines in `to_confirm`; it writes the status only when none is left.
  This includes a status change that is one of the skill's own steps, such as a feature's `validated` change.
- A headless run never confirms a `to_confirm` line itself.
  Only in a factory vault (`factory = true` in `agf-method/config.toml`) may the reviewer role's recorded verdict confirm it: the artefact already holds a decision by `reviewer` that cites the line, and the run passes it back with `--confirm -` (JSON `{"confirmed": [...], "by": "reviewer"}`).
- Who confirms a `[review]` line, once and for every artefact: (a) a person, named in `by` (any `by` other than `reviewer` counts as a person); or (b) in a factory vault, a `reviewer` run, with a recorded verdict.
  For a story the verdict is a decision by `reviewer` saying `Verdict global : passable` or better (`bon`, `excellent`): it confirms every `[review]` line of that story at once, except a contradicted line, the spec reviewer cites no line one by one, and `faible` confirms none.
  A line the reviewer marks with a decision `Contredit : <the exact line>` is never confirmed, by a verdict or by a citation, and a verdict never overrides an open blocking question; the contradiction stops counting only when its decision leaves the artefact through `agf-method entries` (dropped or replaced).
  For any other artefact the reviewer's decision must cite the line.
  `agf-method transition stories <feature> ready` applies this story by story: the stories with a verdict are set `ready` (`ready`), the others stay `draft` and are named (`pending`, with their lines).
- In a factory vault the orchestrator passes only `reviewer`, and only with that verdict.
  A confirmed line of the architecture leaves no decision, because `agf-method entries` refuses them there.
- With no such verdict, do not change the status, copy the lines of `to_confirm` as `{"stories": [], "line": "<the line, verbatim>"}` objects into `manual_gates`, and end with the status `partial`.
- `manual_gates` holds the lines to confirm by a person or a reviewer's verdict; `blockers` holds only checks that fail, `script_failed` lines included.
- Each `manual_gates` item is an object `{"stories": ["sty-044", "sty-046"], "line": "<the line, verbatim>"}`: `stories` lists the tickets the line is left open for (one item per line, from `agf-method transition stories`), and is `[]` when the line concerns the artefact the run names; a bare string is refused by the schema.

## Stop as blocked

- When the request names no artefact and no source that settles which one, write nothing and end with the status `blocked` and a non-empty `reason`.
  « The only candidate in the vault » does not settle it.

## The result

End with the structured result of the schema.
`summary` is one sentence that says what the run did, for a caller's own check of the contract; it is optional, and a `blocked` result states there what was not done.
Leave out `reason`, `verdict`, `acceptance_tests` and `summary` when they do not apply, rather than writing them as an empty string (an empty one is read as absent); a `blocked` result always has a non-empty `reason`, and an `accept` result always has its verdict.

The statuses:

- `complete`: the artefact stands on its own;
- `partial`: it was written, but open questions, inferred critical inputs or manual gates remain;
- `blocked`: nothing was written, and `reason` says why.

The `intent` says what the run did: `create`, `update`, `validate` (a review recorded as a decision of the reviewed artefact), or `accept` (the Product Manager's acceptance of a feature: the verdict is recorded and changes no status).
An `accept` also applies to an `in-progress` feature when the request names the accepted tests (`<repository>@<commit>`), after a return to design: it changes no status.
An `accept` result that is not `blocked` carries `verdict` (`accepted` or `refused`) and, when the request gave the accepted tests, `acceptance_tests` (`<repository>@<commit>`); the model's API does not take the schema's rule that requires `verdict`, so this text states it and `validate_result` checks it.
The caller sets the statuses with `agf-method transition`, after reading the verdict in force with `agf-method entries verdict`.
