# Report 08-close-wave

Brief 08-close-wave (analyst, and UX designer for one design decision, under the product owner's delegation). Vault `main`, base `16007b6`.

## Outcome
bug-008, sty-133, sty-134, sty-135 and sty-136 are `done`, each with a proof decision. `design#d32` is written. `agf-method check --paths product-delivery product-knowledge/DESIGN.md`: 0 errors, 36 warnings, 36 infos. Saved at `250ec2f`. After the save, `git status --short` shows only the untracked `Bn` and `inbox/coordination-2026-11-06/`; no second save was needed.

## Per ticket
Order: bug-008, sty-133, sty-134, sty-136, sty-135. Each `--check-only` returned no findings and `script_failed` empty; I confirmed every `to_confirm` line verbatim with `--confirm -` (`by` = analyst, délégation du product owner, 2026-11-06); each returned `written: true`.

| id | final status | proof decision | confirmed lines |
|---|---|---|---|
| bug-008 | done | bug-008#d5 (replaces d3) | "Either criteria 1 and 2 hold, or criterion 3 holds with its evidence recorded as a decision." |
| sty-133 | done | sty-133#d3 | "Every cited criterion and every story-only check has been verified, or an accepted exception is recorded as a decision."; "The story is never reshaped to a newer template once `done`." |
| sty-134 | done | sty-134#d3 | same two lines |
| sty-136 | done | sty-136#d3 | same two lines |
| sty-135 | done | sty-135#d3 | same two lines |

Decision ids are not d2 as the brief said: each ticket already had d2 (the `ready` transition record), so the tool assigned the next number.

## Decisions written
bug-008#d5, sty-133#d3, sty-134#d3, sty-136#d3, sty-135#d3, design#d32 (UX designer, `[hypothèse]`). All carry the proofs, hashes, gate figures and `[hypothèse]` follow-ups from the brief and launch message.

## Deviation: bug-008#d3 replaced by d5
My first bug-008 decision (d3) quoted the report path `inbox/coordination-2026-11-06/reports/02-bug-008.md`, as the brief says. After the `done` transition, `check` raised one error, `evidence-in-inbox` (an inbox file is not kept; the fix is `inbox.py promote`, which creates a source artefact, out of scope). Decision text cannot be corrected once the ticket is not draft, so I wrote d5 with `replaces: bug-008#d3`, naming the report only as "le rapport 02-bug-008 de la coordination du 2026-11-06, section « Font sizes moved to the type scale »". d3 went to `product-delivery/history/bug-008.md` (saved). Check went from 1 error to 0.

## Warnings left
36 warnings, same count as report 01 (glossary-avoid, ticket-cites-replaced-adr, criterion-text-changed, criterion-unparsed, size on DESIGN.md which is now at about 390 lines vs a target of 300). None was introduced by this brief.

## Feedback
- The `sty-135` `done` check returned a follow-up: `req-023` to `active` ("every acceptance criterion is cited by a done ticket"). I did not apply it: req-023#ac8 (rights) is not delivered by this slice. For the coordinator/product owner to decide.
- The brief asks decisions to cite the `reports/02-bug-008.md` path, which `evidence-in-inbox` rejects; promote the report to a source first, or never quote inbox paths in decisions.
- Decision numbers in the brief (`#d2`) were stale: the transition records already take d2.

Outcome: answered
