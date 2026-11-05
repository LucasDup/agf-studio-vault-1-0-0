# Report 14-close-wave-2

- Brief: 14-close-wave-2
- Outcome: answered, with two parts left (ftr-007 and ftr-027 blocked by `depends_on` ftr-015; bug-007 stays `draft`), see below.
- Save hash: `980ee46` on vault `main` ("Clôt ftr-028 : sty-126, sty-127, sty-128, sty-130 et sty-131 done avec leurs preuves (agf-ticket, agf-feature)"), paths `product-delivery product-knowledge/capabilities`.

## Per artefact

| Artefact | Decision | Transition |
|---|---|---|
| sty-126 | sty-126#d3 (replaces d2, see limitations) | in-progress -> done, written |
| sty-127 | sty-127#d2 | in-progress -> done, written |
| sty-128 | sty-128#d2 | in-progress -> done, written |
| sty-130 | sty-130#d2 | in-progress -> done, written |
| sty-131 | sty-131#d3 (replaces d2); quotes the wave gate 7e2132f (compact 1517/0, wide 13/0, lint 0, build 0, 1.01 MB, no worktree or unmerged branch, nothing pushed) | in-progress -> done, written (after sty-130) |
| req-105 | req-105#d3, `[hypothèse]` on ac5 (focus stays where the person clicked after an outside click; source to be updated by the Analyst); req-105 is `proposed`, text not rewritten | none |
| ftr-028 | ftr-028#d29 (proofs, the six hypotheses left for the PO / UX designer, follow-ups); verdict stays d27 | in-progress -> done, written |
| ftr-007, ftr-027 | none | not changed (blocked) |
| bug-007 | none | not changed, `draft` |

All story transitions used `--confirm -` with the two `to_confirm` lines, `by: analyst (délégation du product owner, 2026-11-06)`. The ftr-028 transition confirmed the single line "every product-wide decision has been carried over to the PRD" by `PM (délégation du product owner, 2026-11-06)`: I checked that the feature's product-wide decisions (d2/d13 method words, d3 order, d4 lone product owner) cite prd#d54 and prd#d55, which exist in `product-knowledge/PRD.md`.

## To leave for the product owner / coordinator

- ftr-007 and ftr-027: `set <id> in-progress --check-only` returns error `depends-on`: "depends_on: ftr-015 is in-progress, it must be done first". No `to_confirm` line; the only stop is ftr-015. Not applied.
- bug-007: I rewrote line 26 (no angle brackets: "attendu false, obtenu true") and added one sentence saying the broken behaviour is the test suite's own signal and no requirement is cited; `--check-only` then has 0 findings. It stays `draft`: the `to_confirm` line "The cause hypothesis names where the defect likely lives and prescribes no fix" cannot be confirmed honestly, because the ticket says no hypothesis is established, and the skill (`references/ticket.md`, `bug/checklist.md:21`) requires a bug to carry one. The command needs every line confirmed, so I confirmed none. Remaining lines I would confirm: reproduction followable, severity P3 with its reason, `requirements` empty with the new sentence, criteria present. To unblock: the analyst writes a `[hypothèse]` (for example "engine or test probe on macOS") or the product owner accepts the gap.
- Follow-ups to `agf-capability` (to become `active`, no voice change): req-047 (sty-130), req-102 (sty-126), req-103 (sty-131), req-104 (sty-128), req-105 and req-107 (sty-127). req-106 and req-108 are already `active`. Also req-105#ac5's text to update.

## Verification

- `grep -h '^status:' <ftr-028 folder>/sty-*.md | sort | uniq -c`: `10 status: done`; ftr-028 `feature.md`: `status: done`.
- `agf-method check --paths product-delivery product-knowledge/capabilities`: 0 errors, 39 warnings, 36 info. Warnings touching my files: the known sty-126 `criterion-text-changed` (nested guillemets), `glossary-avoid` ("workspace", from quoted file names) on the proof decisions of sty-126, sty-131 and sty-132; ftr-008/ftr-015 adr-024 warnings are the known ones.
- `git -C <vault> status --short`: nothing under `product-delivery/` or `product-knowledge/`; only `inbox/` untracked.

## Limitations

- My first sty-126#d2 and sty-131#d2 contained `<v>`, `<id>`, `<vault>` (route and key patterns), which the `placeholder` rule rejects at `done`. An in-progress story's wording can only change by replacement, so I wrote sty-126#d3 and sty-131#d3 with `replaces` and `{coffre}`-style names. d2 went to the history; the first versions stay visible there.
- sty-131 `done` required sty-130 `done` first (`depends-on`); applied in that order.
- The brief's "Write tool" for bug-007 was done with a small Python replacement of two strings; the rest of the file is unchanged (`git diff`: 2 insertions, 1 deletion).

## Feedback

- A decision's `<…>` placeholder check runs on the whole story body at `done`, including decisions written in history-bound entries: a decision that quotes a route pattern (`/vaults/<v>/…`) blocks the transition and can then only be replaced. Worth a gap in agf-method, or a warning at `entries decision` time.
- `transition set bug-007 ready` cannot confirm lines one by one; a bug without a hypothesis is blocked in one place, with no way to record the exception.

Outcome: answered
