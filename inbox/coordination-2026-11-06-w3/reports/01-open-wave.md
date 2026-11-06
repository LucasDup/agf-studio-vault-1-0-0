# Report 01-open-wave (wave 3)

Analyst / architect / UX designer under the product owner's delegation. Vault `main`, base `00bc681`.

## Outcome
sty-142 to sty-146 exist in `product-delivery/backlog/` and are `in-progress` (via `ready`). ftr-004#q18 is answered. req-066 carries d2 but stays `proposed` (gate blocks, quoted below). design#d35 is written. `agf-method check` on the four paths: 0 errors, 38 warnings, 36 info. Saved at commit `8d07a48`; `git status --short` then shows only the untracked `inbox/coordination-2026-11-06-w3/`, so no second save.

## Per story (paths under `~/dev/work/agentic-factory/sandbox/agf-studio-vault/product-delivery/backlog/`)
| id | file | requirements | transitions |
|---|---|---|---|
| sty-142 | `sty-142-lier-un-repository-declare-clone-un-repository-de-code.md` | req-066, req-046 | ready, in-progress |
| sty-143 | `sty-143-les-repositories-lies-sont-relus-nettoyes-au-demarrage.md` | req-066, req-046 | ready, in-progress |
| sty-144 | `sty-144-l-etape-des-repositories-lies-propose-lier-et-delier.md` | req-066, req-046 | ready, in-progress |
| sty-145 | `sty-145-finitions-back-de-la-vague-2.md` | req-046, req-023 | ready, in-progress |
| sty-146 | `sty-146-finitions-front-de-la-vague-2.md` | req-046 | ready, in-progress |

Reserved ids were used as given (files written directly, as in wave 2; `ids next` only previews and now answers sty-147). Every `--check-only` returned no findings and an empty `script_failed`; I confirmed the six `to_confirm` lines verbatim with `--confirm -`, `by: analyst (délégation du product owner, 2026-11-06)`. Order: 142, 144, 143, 145, 146. Criteria are the brief's, verbatim, in numbered Gherkin form `sty-nnn#cN`; Limites sit under "À ne pas modifier"; sty-142 c1 to c10, sty-143 c1 to c5, sty-144 c1 to c7, sty-145 c1 to c5, sty-146 c1 to c4.

## q18 and the decision ids
- The `entries answer` command needs a decision to point at, so the q18 answer is its own decision. The brief gave the tranche decision the id d37 and the stories cite `ftr-004#d37` for it, so: **ftr-004#d37** = second tranche `[hypothèse]` (as written in the brief); **ftr-004#d38** = the q18 answer text, `by` architect (délégation du product owner, 2026-11-06); `entries answer ftr-004 q18 --decision ftr-004#d38 --by architect` moved q18 to `product-delivery/history/ftr-004.md` as answered. q17 untouched.
- **req-066#d2** `[hypothèse]` written (two hypotheses, product owner's « JSON file per space like the guide skip »).
- **design#d35** `[hypothèse]` written, `by` ux designer.

## req-066: left `proposed`
`transition set req-066 active --check-only` returns 14 errors, rule `activation`, one per criterion: « req-066#acN is cited by no `done` ticket: a requirement is active once all its criteria are » (ac1 to ac14), and `script_failed` « Every acceptance criterion … is cited by a `done` ticket ». I cannot hold that now: it becomes possible only when sty-142, sty-143 and sty-144 are `done`. d2 says « passe à active » while the status is still `proposed`; the coordinator should transition at the close of the wave (or amend d2's wording).
req-046 (also proposed) would need the same: not transitioned, no suggestion from the check.

## Warnings left (38)
glossary-avoid 18, ticket-cites-replaced-adr 11, criterion-text-changed 7, criterion-unparsed 1, size 1 (DESIGN.md 395 lines). New this wave: 2 criterion-text-changed on sty-142 and sty-144, `req-066#ac14` cited as « Deux « Lier » en même temps »: the false positive on nested guillemets (the check truncates the title at the inner `»`); the citation text is the criterion's exact title. Info: template-outdated 32, feature-no-kpi 3, interface-operation-unchecked 1.

## Feedback
- A brief that gives a decision id to two different texts (here d37) should say whether the q18 answer needs its own decision: `entries answer` requires one.
- The activation gate for a requirement needs all its criteria cited by `done` tickets, so « req-066 → active » cannot be part of an opening brief.

Outcome: answered
