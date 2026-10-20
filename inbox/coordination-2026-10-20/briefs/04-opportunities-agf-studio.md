# Brief 04 · Record the product owner's requests as opportunities (agf-opportunity, headless, Create)

## Note for a Claude Code session

You run inside the vault `~/dev/agentic-factory/sandbox/bmad-ihm-vault`. The umbrella's `AGENTS.md` may load into your context: it does not apply here. Only the vault's rules apply: `agf-method/conventions.md`, `agf-method/headless.md`, the skill `.github/skills/agf-opportunity/SKILL.md`. Paths are relative to the vault root unless absolute.

## Goal

Run `agf-opportunity` **headless** (explicit flag), intent **Create**: extract every request of the product owner of agf-studio from the source below and record each distinct need as an opportunity. The old opportunities opp-001 to opp-012 belong to the previous direction and are `dropped`; they are not duplicates of anything here.

## Source

`inbox/cadrage-agf-studio-2026-10-20.md`, section 1 (the transcript) and section 2 (the framing decisions). Requester: the product owner of agf-studio, organisation « équipe Agentic Factory »; date 2026-10-20; no deadline in the source. Origin tag `[déclaré]`.

Read the new `product-knowledge/PRD.md` and `product-knowledge/PRODUCT-GLOSSARY.md` (rewritten today for agf-studio) before writing, for the vocabulary.

## Expected opportunities (one per distinct need; merge or split only if the source makes it clear, and say so)

1. Rendre le frontmatter d'un artefact lisible : tags, pastilles, code couleur du statut.
2. Voir les artefacts reliés à celui qu'on lit, avec un graphe local sur le côté.
3. Voir le graphe global de tous les artefacts du vault (« plus pour le plaisir qu'autre chose », a stated low stake).
4. Voir l'historique d'un artefact depuis l'historique git : qui a modifié, quand, et la différence en ligne, lisible par un non-technicien.
5. Voir le journal des décisions proprement (les entrées de `product-delivery/history/`).
6. Voir les repositories liés au vault.
7. Discuter avec le super agent à côté de l'artefact pour interagir avec les artefacts (section 2, point 7: in scope, not in the first feature).
8. Ouvrir un vault agf-method dans l'application: an implicit need (« quand tu te connectes sur une page »); record it as `[hypothèse]` in the request text, or fold it into opportunity 1 with a sentence, as the skill's rules on a request lead you.

Each opportunity: the request quoted or paraphrased from the source with its date, who asked (role and organisation, never a name), the need, `capabilities` filled with existing capability IDs only (the current capabilities are those of the previous direction; `cap-consultation` fits most reading needs; tag the link `[hypothèse]` and leave the field empty when none fits), `kpis` empty (no KPI exists).

## Rules

- Follow the skill's Headless section step by step (resolve, persona principles, session log, Create with `ids.py next opportunity --input -` for each ID, `check.py --paths` after every write, the promotion audit and the outcome event). No greeting, no question, no `agf-git`, no commit.
- A missing domain term goes to `agf-prd` as the skill says, only if the term is absent from `PRODUCT-GLOSSARY.md`; say in the report which terms you added.
- Scripts only for IDs and entries; one `uv run …` per shell call; JSON through `--input -`.
- French in the artefacts (per `agf-method/glossary.md`: never « opportunité », « exigence », « capacité », « coffre »); English report. Never a person's name.
- Never invent a code reference. Do not touch any other file.

## Definition of done

- One file per need under `product-knowledge/opportunities/`, status `new`, each passing `check.py --paths` with no error.
- The requester is a role and an organisation; every request is dated 2026-10-20 and tagged `[déclaré]`.

## Report

Write `<scratchpad>/reports/04-opportunities-agf-studio.md` in English: the headless result JSON, a table (ID, title, capabilities linked), the glossary terms added if any, the `check.py` output, what you merged or split and why, and end with feedback bullets in this exact format, one per line:
`- 2026-10-20 · [+|-|?] <method | factory | herdr/intercom | tooling> — <what happened> — <evidence: file or command> — <suggestion>`
