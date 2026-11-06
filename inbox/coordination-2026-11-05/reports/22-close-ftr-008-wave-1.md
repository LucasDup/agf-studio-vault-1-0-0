# Report 22-close-ftr-008-wave-1

- Brief: 22-close-ftr-008-wave-1
- Outcome: answered
- Save hashes on vault `main`: `8698ef4` ("Clôt sty-108, sty-109, sty-111, sty-115 et sty-117 de ftr-008 avec leurs preuves (agf-ticket)", the ftr-008 folder) and `8e99c5e` (the history files of the replaced decisions, `product-delivery/history/sty-108.md`, `sty-115.md`, `sty-117.md`, which the first save did not cover).

## Per story

| Story | Decision in force | Transition |
|---|---|---|
| sty-108 | sty-108#d3 (replaces d2) | in-progress -> done, written |
| sty-117 | sty-117#d4 (replaces d3) | in-progress -> done, written |
| sty-115 | sty-115#d5 (replaces d4); d6 replaces d2 as a pointer | ready -> in-progress, then in-progress -> done, written |
| sty-109 | sty-109#d3 | ready -> in-progress, then in-progress -> done, written |
| sty-111 | sty-111#d3 | ready -> in-progress (after sty-109 done), then -> done, written |
| ftr-008 | ftr-008#d38 (Architect follow-ups, 6 items; Analyst items named) | none, feature unchanged |

All `done` transitions used `--confirm -` with the two `to_confirm` lines, `by: analyst (délégation du product owner, 2026-11-06)`. The decisions quote the coordinator's `[observé]` gate lines (sty-111 `804a165`, 1908 / 1 failure; sty-109 `905d853`, 1917 / 1 failure, bug-007 only; `ci/build` rc=0).

## Verification

- `grep -h '^status:' <ftr-008 folder>/sty-*.md | sort | uniq -c`: `5 status: done`, `6 status: ready`.
- `agf-method check --paths <ftr-008 folder>`: 0 errors, 4 warnings, 1 info.
- `git status --short` shows nothing under `product-delivery/` (only `inbox/`).

## Warnings left

- `ticket-cites-replaced-adr` on feature.md, sty-112, sty-118 (sty-109, sty-111, sty-117 no longer warn, being done). `criterion-unparsed` on sty-116. `feature-no-kpi` info. All named in ftr-008#d38 for the Analyst.

## Limitations

- sty-115 and sty-109 were `ready`, not `in-progress` as the brief implied, and `ready -> done` is refused; I applied `ready -> in-progress` on both (no confirmation lines, prerequisites satisfied) before `done`. The brief's step 3 named this only for sty-111.
- ftr-008 is `ready`, not `in-progress` as the brief says; I did not change it (no brief instruction to transition it, and the brief's own goal says it "stays").
- Slips of mine: the first sty-108 and sty-117 decisions contained a wording slip (a garbled class name, "sonde" typo), and while drafting sty-115 I wrote two throw-away test decisions by mistake (d2, d3, then d4). All were replaced (sty-115#d2, d3, d4 replaced; only d5 carries the proofs, d6 is a one-line pointer replacing d2). The replaced texts remain visible in `product-delivery/history/sty-115.md`; the sty-115 file in force is clean but its history holds junk placeholder wording.
- In ftr-008#d38 I tagged the Analyst items `[hypothèse]`; they are known warnings, not hypotheses, so the tag is slightly off.

## Feedback

- `entries decision --replaces` accepts one id only; replacing several in-force decisions takes one new decision each.
- `vault-git save --paths <folder>` does not include `product-delivery/history/` files created by replacements; they need a second save.

Outcome: answered
