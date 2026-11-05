# Report 08-open-wave-2

Brief: 08-open-wave-2 (analyst). Save hash: `ca12146`.

## Results per artefact
- sty-126, sty-127, sty-128, sty-130: `ready` -> `in-progress`. `to_confirm` was empty (prerequisites `done`), so no `--confirm`, no decision.
- sty-131: `ready` -> `in-progress`. The check-only run first refused it (`depends-on: sty-130 is ready`); once sty-130 was `in-progress` the transition passed, `to_confirm` empty. [observé]
- req-106, req-108: `proposed` -> `active`. Done-citation rule passed; the two conditional `to_confirm` lines (`replaces` set / `provenance.verified` false) do not apply (both fields `null`) and were confirmed with `by: analyst`. No follow-ups, no decision id.
- bug-007: stays `draft`. Check-only towards `ready` returned:
  - error findings (script): `placeholder left: <false>` and `<true>` at line 26 (the quoted test message in Reproduction). Fixing needs a text edit with no command for it; left for the owner of the ticket.
  - `to_confirm` lines not honestly confirmable by me: (1) cause hypothesis "names where the defect likely lives" (the ticket says explicitly it has none); (2) `requirements` lists the broken requirement(s) or the description says the behaviour is not documented (empty list, description silent); (3) reproduction followable by someone outside the conversation; (4) `severity` P3 with a one-line reason (present, ticket's own proposal); (5) criteria runnable, including both required criteria (present).
  - Product-owner/analyst to decide: severity P3 confirmation, and whether bug-007 breaks a documented requirement; plus wrap `<false>`/`<true>` in backticks or rephrase.

## Verification
- ftr-028 stories: `5 status: done`, `5 status: in-progress`. req-106 and req-108: `active`.
- `agf-method check --paths product-delivery product-knowledge/capabilities`: 0 errors, 37 warnings (including the expected sty-126 `criterion-text-changed`; not touched).
- `git status --short`: nothing under `product-delivery/` or `product-knowledge/`. Remaining: `inbox/.../briefs/annex-builders.md` (modified) and the brief itself (untracked), outside my scope.

## Limitations / feedback
- `--confirm -` needs a JSON object `{confirmed:[...], by:...}`, not `[]`.
- A `[review]` line can be conditional ("If `replaces` is set"); confirming it verbatim is the only way through.

Outcome: answered
