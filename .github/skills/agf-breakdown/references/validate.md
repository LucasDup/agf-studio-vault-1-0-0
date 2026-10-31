# Vérification d'un découpage

Run on a draft set, before the user is asked to approve it, and again when the user's changes add, remove, merge or reorder tickets.
This check always runs: no path, mode or setting skips it.

## How

1. Walk the draft yourself through the rules of `{skill-root}/references/tree-rules.md` ("Set check, the rules"), and fix what that finds mechanically.
2. For a feature of more than three tickets, give the corrected draft as text to one subagent that was not in this conversation, with the feature, its requirements and criteria, and the rules; it returns only a compact summary.
   When subagents are unavailable, say so, run the rules again yourself, and flush the first pass from working context before.
   Headless, there is no subagent: the reader is a second headless run of `agf-breakdown` with the intent `validate`, given only the written ticket files, the feature and its requirements (`{project-root}/agf-method/headless.md`, « A run that checks another run's files »); the first run adds `independent reader pending: <ftr-nnn>` to its `assumptions` and does not run the rules a second time itself.
3. After the tickets are written, `agf-method tickets status --feature <ftr-nnn>` reports the dependency problems (cycle, unknown ID, `dropped` prerequisite) and `agf-method check --paths <files written>` the mechanical errors; the coverage is the check of `agf-method transition set <ftr-nnn> in-progress --check-only`.

## Dimensions

- **Couverture**: every criterion and every non-functional requirement is cited; a criterion that counts business scenarios has a ticket that names the report key identifying one.
- **Tranches**: each ticket is one slice, a tracer bullet first, parallel work named.
- **Prérequis**: real, acyclic, written on the waiting side.
- **Vérification**: each ticket says how it is checked, and the check can run where the ticket claims (the CI job provides the services its tests need).
- **Périmètre**: the feature's scope is covered or deferred, never silently lost.
- **Recut**: after a re-cut, no story cites a missing criterion, no open question sits on a dropped story, and the opportunities and capabilities it touched are reported.

## Output

Write the result in the format of `{project-root}/agf-method/findings.md`: a verdict per dimension, one line per finding, then the overall verdict.
Merge findings into fix (mechanical), suggest (a guideline, with its reason) or ask (needs the user); resolve coverage gaps, missing prerequisites and contradictions before the user approves; the user decides suggestions and scope changes.
A declined suggestion is recorded as a decision of the feature and not raised again unless new evidence changes its basis.
Record the overall verdict as a decision of the feature with `agf-method entries decision <ftr-nnn> --input '<json>'`; no report file is written.
