# Brief 06 · Recut the capability map for agf-studio and write its proposed requirements (agf-capability, headless)

## Note for a Claude Code session

You run inside the vault `~/dev/agentic-factory/sandbox/bmad-ihm-vault`. The umbrella's `AGENTS.md` may load into your context: it does not apply here. Only the vault's rules apply: `agf-method/conventions.md`, `agf-method/headless.md`, the skill `.github/skills/agf-capability/SKILL.md`. Paths are relative to the vault root unless absolute.

## Goal

Run `agf-capability` **headless** (explicit flag). The product is now agf-studio (read `product-knowledge/PRD.md`, `product-knowledge/PRODUCT-GLOSSARY.md` and `inbox/cadrage-agf-studio-2026-10-20.md` section 2 first). Three things:

1. **Retire** the capabilities of the previous direction that agf-studio no longer has: `cap-audit`, `cap-journal-preuve`, `cap-validation`, `cap-demandes-modification`, `cap-donnees-personnelles`. For each: `transition.py set <cap> retired --check-only`, then `--confirm -` with the `to_confirm` lines verbatim and `"by": "coordinateur"` (the coordinator confirms gates this run, product owner's decision 10). Their requirements are already `retired` and the old opportunities `dropped`. Add nothing to their files beyond what the transition writes.
2. **Update** the capabilities kept, through the skill's Update intent, so their intent, inclusions and exclusions describe agf-studio: `cap-consultation` (reading an artefact: frontmatter rendered as badges and tags with the status colour code, body rendered, every item shows its source path and type), `cap-acces` (opening the application and a vault; whether a login exists is an open question for the architect: record it), `cap-administration` (configuring the vaults the application opens and showing the repositories linked to a vault, read from `agf-method/config.toml`), `cap-nfr` (product-wide qualities of agf-studio: reads a vault only through agf-method's scripts, French interface, keyboard and screen-reader accessible, a page opens fast; keep thresholds as open questions when no source gives them). Record in each a decision through `entries.py decision` that says the capability was rewritten for agf-studio on 2026-10-20, reason the framing note, `"by": "exécution headless"`.
3. **Create** the capabilities agf-studio adds, `draft`, from the template with `ids.py next capability --input -`: `cap-navigation` (the links of an artefact both ways, the local graph beside the artefact, the global graph of the vault, the overview of what exists, what is in progress and what is planned), `cap-historique` (the git history of an artefact as a readable diff with who changed it and when, and the decision log read from the artefacts' entries and `product-delivery/history/`), `cap-assistant` (the side chat with the super agent to interact with the artefacts; in scope, later). Choose the French descriptive names as the skill's ID rule says (`cap-<nom-descriptif>`), these three are proposals.
4. **Requirements**, `proposed`, one file each with `ids.py next requirement --capability <cap> --input -`, each citing in `opportunities` the opportunity it answers (today's opportunities, status `new`, in `product-knowledge/opportunities/`; read them all first) and no `features` yet. Write the requirements of the first delivery, the thinnest end-to-end slice (open a vault, see its artefacts, read one with its frontmatter, links and history), and the ones the other opportunities need, so that each `new` opportunity has at least one requirement. Expected around twelve to fifteen requirements in total, in the capabilities: consultation (list the artefacts of a vault by type, title and status; render an artefact page; render the frontmatter as badges with the status colour code; render the body markdown; show the source path), navigation (outgoing links, incoming links computed, local graph, global graph), historique (list the commits that touched an artefact with date and author as the method records it; show the diff between two versions readably; show the entries of the decision log with their dates and roles), administration (list the linked repositories of a vault; open one of the configured vaults), assistant (one requirement for the chat, `proposed`, marked as later in the text). Each: a French EARS sentence and Gherkin criteria; the acceptance criteria name the observable result, never the implementation. Cite the method's definitions as `[document]` (`agf-method/help/artefacts.md`, `agf-method/conventions.md`) and the scripts' outputs only as the behaviour they expose (`links.py incoming`, `links.py overview`, `vault_git.py`), checked with `--help`.

## Rules

- Follow the skill's Headless section step by step (resolve, persona principles, session log, the writes, `check.py --paths` after every write, the closing events). No greeting, no question, no `agf-git`, no commit.
- Scripts only for IDs, entries and statuses; one `uv run …` per shell call; JSON through `--input -`.
- Never invent a code reference: cite `bmad-ihm:<path>` only after opening the file, and only where the current code already shows the behaviour (`[observé]`). A requirement about a future behaviour has no code reference.
- A missing domain term goes to `agf-prd` as the skill says, only when absent from the glossary; list the terms added.
- French in the artefacts (per `agf-method/glossary.md`); English report. Never a person's name.
- Where the sources are silent (thresholds, login, which vault opens first), record an open question on the capability with `entries.py question`, owner « product owner », never an invented value.
- Do not touch any other file.

## Definition of done

- Five capabilities `retired` by `transition.py`; four capabilities rewritten with a decision; three new capabilities `draft`; every `new` opportunity cited by at least one `proposed` requirement.
- `uv run agf-method/scripts/check.py` on the whole vault reports no error; `uv run agf-method/scripts/links.py overview` shows the counts.

## Report

Write `<scratchpad>/reports/06-capabilities-agf-studio.md` in English: the headless result JSON, a table of capabilities (ID, status, action), a table of requirements (ID, capability, title, opportunities), the open questions asked, the glossary terms added, the `check.py` and `links.py overview` outputs, and end with feedback bullets in this exact format, one per line:
`- 2026-10-20 · [+|-|?] <method | factory | herdr/intercom | tooling> — <what happened> — <evidence: file or command> — <suggestion>`
