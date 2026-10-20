# Brief 02 · Rewrite the PRD and the product glossary for agf-studio (agf-prd, headless, Update)

## Note for a Claude Code session

You run inside the vault `~/dev/agentic-factory/sandbox/bmad-ihm-vault`. The umbrella's `AGENTS.md` (worktrees, ADRs, loop tools) may load into your context: it does not apply to the vault. Only the vault's own rules apply: `agf-method/conventions.md`, `agf-method/headless.md`, the skill `.github/skills/agf-prd/SKILL.md`. Paths below are relative to the vault root unless absolute.

## Goal

Run the skill `agf-prd` **headless** (explicit flag: this request is headless), intent **Update**, on `product-knowledge/PRD.md` and `product-knowledge/PRODUCT-GLOSSARY.md`, so that the vault describes **agf-studio** instead of BMAD-IHM. The product owner reoriented the product on 2026-10-20; the sources below say how. The PRD stays `draft`.

## Sources, in order of authority

1. `inbox/cadrage-agf-studio-2026-10-20.md`: the product owner's transcript and the ten framing decisions. Tag `[déclaré]`. Everything in its section 2 that states a choice is a decision of the product owner, to be recorded with `[déclaré]`.
2. `inbox/prd-suggestion.md`: an earlier draft of the same vision by the same product owner, written for a different kit. Tag `[document]`; ignore its kit-specific parts (counts of agents and workflows, `kit.toml`, Team and Guide views) and keep its intent (read-only view of a product's knowledge and delivery, items listed by title, type and status, links both ways, every item shows its source).
3. What an agf-method vault is: `README.md` of the vault (the method's own README, sections « Les artefacts » and « Les types d'artefacts »), `agf-method/help/artefacts.md`, `agf-method/help/cycles-de-vie.md`, `agf-method/help/code.md`, `agf-method/conventions.md`. agf-studio displays these artefacts, so the PRD must name the artefact types, the two folders, the living documents, the IDs, the links by ID, the decisions and questions as entries, and the history files `product-delivery/history/<name>.md`. Tag `[document]`.
4. The scripts a vault offers: `uv run agf-method/scripts/links.py --help`, `resolve.py --help`, `vault_git.py --help`, `catalogue.py --help`. The PRD states the constraint (decision 6 of the framing note) that agf-studio reads a vault through these scripts.
5. The existing code, `repositories/bmad-ihm/` (absolute: `~/dev/agentic-factory/sandbox/bmad-ihm-vault/repositories/bmad-ihm/`): what exists today and is the starting point: Angular front (`frontend/src/app/features/artifacts`, the artefact page, the project list), Spring Boot back end (`backend/src/main/java/tech/bank/bmadihm/`), the Git indexing of a repository. Tag `[observé]` and cite as `bmad-ihm:<path>`, only paths you have opened. The current PRD already holds correct `[observé]` references: reuse them when they still describe the starting point.
6. The current `product-knowledge/PRD.md` and the old planning documents it cites (`bmad-ihm:_bmad-output/planning-artifacts/product-brief-ProjetBMADIHM.md`, `prd.md`): they describe the origin of the code, no longer the product's direction. Keep one short paragraph « D'où vient le code » with them as `[document]`.

## Expected output

- `product-knowledge/PRD.md`, title « agf-studio », `status: draft`, rewritten on the template:
  - Finalité: agf-studio is a web application for product owners and business analysts that reads an agf-method vault and renders its artefacts (frontmatter as badges and tags with a status colour code, body rendered, links to related artefacts with a local graph, a global graph, the git history of an artefact as a readable diff, who changed it and when, the decision log from `product-delivery/history/`, the linked repositories, later a side chat with the super agent).
  - « Ce que le produit fait aujourd'hui »: the inherited BMAD-IHM code as the starting point, `[observé]`.
  - « D'où vient le code »: one paragraph, `[document]`.
  - Utilisateurs: product owners and business analysts first; the other method roles (UX designer, architect, PM) as readers; the method's agents as writers through the super agent (later); non-users: auditors and regulators are no longer a target.
  - Périmètre, in and out, as the framing note says: in, the reading surface and the simplified governance (git history, decision log); out, the BMAD-IHM proof chain (WORM journal, forensic export, four-eyes approval, change requests), editing markdown by hand in the product, BMAD artefacts, Jira; the chat is in scope but not in the first feature.
  - Decisions, through `entries.py decision prd`: the reorientation (what it replaces: the current d1 verdict stays in history), the name `agf-studio` with the alternatives considered, the stack kept light (Angular and Spring Boot), reading through agf-method's scripts, the design system exception (as a PRD-level decision referencing `design#q1` for the UX designer to answer), the chat kept out of the first feature. All `[déclaré]`, `"by": "exécution headless"` as the headless rule says, with the reason naming the framing note.
  - Open questions: drop q1 to q7 (they concern the old direction; `entries.py` moves them to history with a reason), then ask the new ones you cannot settle: the north star KPI (the skill requires one as a question), which vaults agf-studio opens first (its own vault is the first, `[hypothèse]`), the runtime of the super agent chat, whether the product must run inside the bank's network.
- `product-knowledge/PRODUCT-GLOSSARY.md` updated: remove or replace the terms of the old direction that the new PRD no longer uses (keep a term only if the new PRD uses it), add the domain nouns of agf-studio (vault, artefact, frontmatter, lien, graphe, historique, journal des décisions, repository lié, super agent, product knowledge, product delivery...), one definition each, alphabetical, following the skill's glossary rules and `agf-method/glossary.md` (the method's words win for method words; « opportunité », « exigence », « capacité », « coffre » are never written).
- `check.py --paths` on both files with no error.

## Rules

- Follow the skill's Headless section step by step (resolve, persona principles, session log with `memlog.py`, Update, glossary, KPI question, Finalize with the checklist walker and lenses, `logs.py event`). Do not greet, ask or save with `agf-git`; do not commit.
- Scripts only for IDs, entries, statuses and the session log; one `uv run …` per shell call; JSON through `--input -`. Read files with the read tool and search with the search tool.
- Never invent a code reference: cite `bmad-ihm:<path>` only after opening the file. Never name a person: roles and organisations only (the product owner of agf-studio; the author of BMAD-IHM is « l'auteur initial du produit »).
- French for everything in the artefacts, per `agf-method/glossary.md`; English for this report.
- Do not touch any other file of the vault.

## Definition of done

- The PRD reads as the PRD of agf-studio; no sentence still presents the proof chain or the regulated bank as the product's direction except in « D'où vient le code » and « Hors périmètre ».
- Every claim carries its origin tag; every `bmad-ihm:` reference exists.
- The decisions and questions above exist as entries written by `entries.py`; q1 to q7 are in `product-delivery/history/prd.md`.
- `check.py --paths product-knowledge/PRD.md product-knowledge/PRODUCT-GLOSSARY.md` passes with no error; warnings are listed in the report.

## Report

Write `<scratchpad>/reports/02-prd-agf-studio.md` in English: the headless result JSON, the files written, the decisions and questions created (IDs and one line each), the `[hypothèse]` tags you placed, the `check.py` output, what you could not settle, and end with feedback bullets in this exact format, one per line:
`- 2026-10-20 · [+|-|?] <method | factory | herdr/intercom | tooling> — <what happened> — <evidence: file or command> — <suggestion>`
