# Brief 09d · Write the contract file of ftr-005 (agf-architecture, headless)

## Note for a Claude Code session

You run inside the vault `~/dev/agentic-factory/sandbox/bmad-ihm-vault`. The umbrella's `AGENTS.md` may load into your context: it does not apply here. Only the vault's rules apply: `agf-method/conventions.md`, `agf-method/headless.md`, the skill `.github/skills/agf-architecture/SKILL.md` and what it says about a feature's `contracts/` folder. Paths are relative to the vault root unless absolute. Never `cd`.

## Goal

The feature `ftr-005` (`product-delivery/features/ftr-005-lire-un-artefact-du-vault-de-son-produit-avec-ses-liens/`) lists five contract rows whose file `openapi.yaml` must sit in the feature's `contracts/` folder (`check.py` rule `contract-file`, five errors today). `adr-026` says the HTTP contract is an OpenAPI file written before the controllers. Reconcile the two the method's way: run `agf-architecture` **headless** to write the contract change of this feature in its `contracts/` folder, as the skill does for a feature that creates or changes an interface contract.

1. Write `product-delivery/features/ftr-005-…/contracts/openapi.yaml`: an OpenAPI 3.1 document describing the five routes the feature creates (`vaults`, `artifact-list`, `artifact`, `artifact-links`, `artifact-history`), with their paths as the architecture's « Contrats » table gives them (`/api/v1/vaults`, `/api/v1/vaults/{vault}/artifacts?type=&status=`, `/api/v1/vaults/{vault}/artifacts/{key}`, `…/links`, `…/history`), the response envelope and error shape the architecture's conventions fix (`{ data }`, `problem+json`), the schemas named in `adr-026` for the artefact (key, type, title, status, family, source path, typed frontmatter fields, rendered or raw body: say which, per `adr-018` and the experience), the links (outgoing and incoming items with key, title, status, field; a missing target marked), the history (commits with id, date, author, subject; the non-git case), and the error states the requirements name (`req-016#ac2`, `req-020#ac3`, `req-020#ac4`, `req-021#ac4`, `req-028#ac3`, `req-028#ac5`). Every field name in English, every description in French. Nothing the requirements or the architecture do not state: an open point goes in a `description` as « à préciser » with the question ID.
2. If the skill's references say the folder holds one file per contract rather than one shared file, follow the skill and adjust the feature's table through `agf-feature` (headless, Update) so each row names its file; otherwise keep the single `openapi.yaml` and leave the table.
3. Say in the architecture whether this file is the OpenAPI file of `adr-026` or its source: the coordinator's proposal is that the feature's `contracts/openapi.yaml` is the source, copied into the code repository by the first story (`bmad-ihm:contracts/openapi.yaml`), and that each later feature changing routes writes its own `contracts/` file. Record it through `entries.py` as the skill allows (a new adr replacing adr-026 if the rule changes, else a question), and tag it `[déclaré]` by this brief as a coordinator proposal.
4. `check.py --paths` on the feature folder: zero error expected.

## Rules

- Follow the skill's Headless section; `check.py --paths` after every write; closing events. No greeting, no question, no `agf-git`, no commit. Touch only the feature's `contracts/` folder, the feature file if step 2 requires it, and `ARCHITECTURE.md` with its history for step 3.
- Never invent a code reference; never a person's name; English report.

## Report

Write `<scratchpad>/reports/09d-feature-contract-file.md` in English: the headless result JSON, the file(s) written and their size, the open points left as « à préciser », the entry written in the architecture, the `check.py` output, and end with feedback bullets in this exact format, one per line:
`- 2026-10-20 · [+|-|?] <method | factory | herdr/intercom | tooling> — <what happened> — <evidence: file or command> — <suggestion>`
