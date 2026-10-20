# Brief 01 · Wipe the old delivery work of the vault (mechanical)

## Note for a Claude Code session

You run inside the vault `~/dev/agentic-factory/sandbox/bmad-ihm-vault`. The umbrella's `AGENTS.md` (worktrees, ADRs, loop tools) may load into your context: it does not apply to the vault. Only the vault's own rules apply: `agf-method/conventions.md`, `agf-method/headless.md`, the skills in `.github/skills/`. Every path below is absolute or relative to the vault root.

## Goal

The product is reoriented (see `~/dev/agentic-factory/sandbox/bmad-ihm-vault/inbox/cadrage-agf-studio-2026-10-20.md`, section 2, point 4). Close the old delivery work with the method's scripts: features and stories `dropped`, their requirements `retired`, the twelve opportunities `dropped`. Nothing is deleted.

## Files to read first

- `inbox/cadrage-agf-studio-2026-10-20.md` (section 2 only).
- `agf-method/headless.md` (the Scripts and Gate lines sections).
- `uv run agf-method/scripts/transition.py --help` and `uv run agf-method/scripts/entries.py --help`.
- `.github/skills/agf-opportunity/artefacts/opportunity/template.md`: the shape of the « Disposition » section.

## Rules

- Scripts only, one `uv run …` per shell call, JSON on standard input through `--input -` (a heredoc is fine). Never write an ID, an entry or a status by hand.
- The only hand edit allowed: adding the « Disposition » section to an opportunity, in the exact shape of the template, with the text below.
- Credit every entry to `"by": "coordinateur"`: the coordinator confirms the gates for this run (the product owner decided so on 2026-10-20).
- Never invent a code reference; quote only paths that exist.
- Content you write in artefacts is French; this report is English.
- Do not commit. Do not touch any file outside the ones named here.

## Steps

1. Features ftr-001, ftr-002, ftr-003, ftr-004, in this order for each:
   a. `entries.py decision <ftr-id> --input -` with text « Feature abandonnée le 2026-10-20 : le produit est réorienté en agf-studio, une interface de lecture des vaults agf-method ; la chaîne de preuve de BMAD-IHM sort de la direction du produit. » reason « Décision du product owner d'agf-studio, voir inbox/cadrage-agf-studio-2026-10-20.md, section 2, point 4. » by « coordinateur ».
   b. `transition.py set <ftr-id> dropped --check-only`; read `to_confirm` and `follow_ups`.
   c. `transition.py set <ftr-id> dropped --confirm -` with `{"confirmed": [<the to_confirm lines verbatim>], "by": "coordinateur"}`.
2. Stories sty-001 to sty-006 (folder of ftr-001): `transition.py set <sty-id> dropped --check-only`, then with `--confirm -` the same way. If a story cannot be dropped from `draft`, report the script's message and stop on that story.
3. Requirements named in the features' `follow_ups` (expected: req-001 to req-014): `transition.py set <req-id> retired --check-only`, then `--confirm -` with the lines verbatim. The reason is that every feature in `features` is `dropped`.
4. Opportunities opp-001 to opp-012: add the « Disposition » section as the template shapes it, with the text « Abandonnée le 2026-10-20 : le produit est réorienté en agf-studio, une interface de lecture des vaults agf-method ; la demande relevait de la gouvernance de BMAD-IHM, qui n'est plus la direction du produit (inbox/cadrage-agf-studio-2026-10-20.md, section 2). », then `transition.py set <opp-id> dropped --check-only`, then `--confirm -`.
5. `uv run agf-method/scripts/check.py` on the whole vault; report every error and warning, fixing nothing beyond the files you changed.
6. `uv run agf-method/scripts/links.py overview`: paste its output in the report.

## Definition of done

- Four features, six stories and twelve opportunities are `dropped`; fourteen requirements are `retired`; `check.py` reports no error on those files.
- Every status change was written by `transition.py`, every decision by `entries.py`.

## Report

Write `<scratchpad>/reports/01-wipe-delivery.md` in English with: the list of artefacts and their new status, every `to_confirm` line you confirmed (once per type), what blocked or failed with the script's message, the `check.py` and `links.py overview` outputs, and end with feedback bullets in this exact format, one per line:
`- 2026-10-20 · [+|-|?] <method | factory | herdr/intercom | tooling> — <what happened> — <evidence: file or command> — <suggestion>`
