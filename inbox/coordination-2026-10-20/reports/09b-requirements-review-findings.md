# Report 09b · Two high review findings of ftr-005 turned into requirement criteria

Run on 2026-10-20. No commit, no `agf-git`. Session log `2026-10-20-criteres-revue-ftr-005` closed with `captured`; outcome event logged. Files touched: `req-018`, `req-020`, `req-021`, `req-028` and `ftr-005` (plus the history file written by `entries.py answer`).

## Headless results

Not run through a validator. Two runs, one result each.

```json
{"status": "complete", "intent": "update",
 "artefacts": [{"id": "req-018", "action": "updated"}, {"id": "req-020", "action": "updated"}, {"id": "req-021", "action": "updated"}, {"id": "req-028", "action": "updated"}],
 "decisions": [], "assumptions": ["[hypothèse] délai de 10 secondes pour un script d'agf-method (req-020, req-021, req-028), à confirmer par le product owner"],
 "open_questions": [], "manual_gates": [], "blockers": []}
```
(agf-capability. The decision of the change is recorded on the feature, below.)

```json
{"status": "partial", "intent": "update",
 "artefacts": [{"id": "ftr-005", "action": "updated"}],
 "decisions": ["ftr-005#d2 : critères req-018#ac4, req-028#ac5, req-020#ac4, req-021#ac4"],
 "assumptions": ["[hypothèse] délai de 10 secondes"],
 "open_questions": ["ftr-005#q1", "ftr-005#q2", "ftr-005#q5"],
 "manual_gates": ["3 to 6 'done when' checks are written, each observable without opening a story.", "Scope has at least one entry under 'out'.", "The feature checklist passes.", "Every requirement that names this feature in its `features` passes the requirement checklist.", "The `edge-case-hunter` lens of `agf-review` has run on the feature and its requirements and its verdict is recorded in the decisions; the architect has also reviewed it if it touches the architecture.", "No open question blocks the breakdown into stories."],
 "blockers": []}
```

## Criteria added

- `req-018#ac4` · Du HTML ou un script dans le corps: a body with a `<script>` tag and a text « Besoin »; the instruction does not run, the script is shown as text or removed, « Besoin » shows. The EARS sentence gains « assaini ». The standard `ck:7-securite#7-5-securite-frontend-typescript` · `43cd2ce` is cited as `[document]` in « Hors périmètre » (pin verified with `--no-text`: `changed: false`).
- `req-028#ac5` · La lecture de la liste échoue ou dépasse le délai: the page says the list of that vault is unavailable, shows no artefact of another vault, and is not empty. New `Si … alors` sentence.
- `req-020#ac4` · La lecture des liens échoue ou dépasse le délai: body shown, outgoing links said unavailable, no false « aucun lien sortant ». New `Si … alors` sentence.
- `req-021#ac4` · Le calcul échoue ou dépasse le délai: same for incoming links, no false « aucun artefact ne pointe vers lui ». New `Si … alors` sentence.
The 10-second limit is tagged `[hypothèse]` in every sentence and scenario. I did not make `req-028` carry it alone: the list and the two link lists are built by different reads, so each needs a criterion a story can cite (decision `ftr-005#d2`). The note under `req-028#ac5` says the behaviour holds for any script-built screen, which slightly overstates `d2`; the overview (`req-030`) is out of the feature and has no criterion yet.

## Answers written

`ftr-005#d2` written first, then `ftr-005#q3` and `ftr-005#q4` answered with it (both now in `product-delivery/history/ftr-005.md`).

## Checks updated (still 6)

- Check 1 gains the unavailable list: `req-028#ac5`.
- Check 4 gains the script in the body: `req-018#ac4`.
- Check 5 gains the unavailable links: `req-020#ac4`, `req-021#ac4`.

## `transition.py set ftr-005 validated --check-only`

```json
{"id": "ftr-005", "type": "feature", "from": "draft", "to": "validated", "written": false, "findings": [],
 "script_passed": ["At least one requirement names this feature in its `features`."], "script_failed": [],
 "to_confirm": ["3 to 6 'done when' checks are written, each observable without opening a story.", "Scope has at least one entry under 'out'.", "The feature checklist passes.", "Every requirement that names this feature in its `features` passes the requirement checklist.", "The `edge-case-hunter` lens of `agf-review` has run on the feature and its requirements and its verdict is recorded in the decisions; the architect has also reviewed it if it touches the architecture.", "No open question blocks the breakdown into stories."],
 "validator_review": [], "follow_ups": []}
```
The gate is not confirmed; the feature stays `draft`. The architect's review (`ftr-005#d1` says it did not happen) is still open.

## `check.py`

`check.py --paths` on the feature and the four requirements: `{"findings": [], "counts": {"error": 0, "warning": 0, "info": 0}, "checked": 5}`.

## Feedback

- 2026-10-20 · - · method — Adding a criterion to a `proposed` requirement is a hand edit of the file, with no script and no decision on the requirement, so nothing records why a criterion appeared after the feature was written — `.github/skills/agf-capability/references/requirement.md` — say whether such a change is logged as a decision of the requirement, as for an `active` one.
- 2026-10-20 · ? · method — `entries.py answer` needs a decision written first on the same artefact, so answering two questions with one decision means a decision whose text is about the requirements, not the questions — `uv run agf-method/scripts/entries.py answer --help` — fine, but document that one decision may answer several questions.
- 2026-10-20 · - · method — The headless Update of a requirement from another skill's review has no named path: the capability skill's Headless steps cover creating and validating — `.github/skills/agf-capability/SKILL.md` — add an Update step for criteria added after a review.
