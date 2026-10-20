# Brief 09c · Apply the architect's verdict to ftr-005 (agf-feature, headless, Update)

## Note for a Claude Code session

You run inside the vault `~/dev/agentic-factory/sandbox/bmad-ihm-vault`. The umbrella's `AGENTS.md` may load into your context: it does not apply here. Only the vault's rules apply: `agf-method/conventions.md`, `agf-method/headless.md`, the skill `.github/skills/agf-feature/SKILL.md`. Paths are relative to the vault root unless absolute. Never `cd`.

## Goal

Run `agf-feature` **headless**, intent **Update**, on `ftr-005` (`product-delivery/features/ftr-005-lire-un-artefact-du-vault-de-son-produit-avec-ses-liens/feature.md`) to apply the architect's verdict `ftr-005#d3` (read it in the feature's Décisions, and the decisions adr-026 to adr-035 of `product-knowledge/ARCHITECTURE.md`):

1. Constraints: cite `adr-027` in place of `adr-014` (freshness: the cache is re-checked at every open) and `adr-034` where the decision log is mentioned; add `adr-032` (the stack exception, review 2026-11-15) and `adr-033` (validated IDs and vault keys, bounded processes, `127.0.0.1`); say « usage local » only, no « d'une seule équipe ».
2. Hypothèses: « dossier local ou clone complet » becomes « dossier local » only (adr-027; the clone is deferred).
3. Hors périmètre: the sentence on the cache citing `adr-023` is reworded on `adr-027` and `adr-023` together (the vault is re-read at each open and on « actualiser »).
4. Évolutions de contrat: replace « Aucune » by the table row(s) the template expects: the routes `vaults`, `artifact-list`, `artifact`, `artifact-links`, `artifact-history` created by this feature, located in the OpenAPI file of `adr-026` (`bmad-ihm:contracts/openapi.yaml`, to be written before the controllers: `[hypothèse]`, it does not exist yet); then answer `ftr-005#q2` with a decision that says the contract is the OpenAPI file of adr-026, `"by": "exécution headless"`.
5. Add one check or extend check 1 so that the validation of `{vault}` and `{key}` and the local binding of adr-033 are observable (a request with a key that is not an ID is refused with a message; the application answers only on the local address), or, if no criterion of the grouped requirements covers it, record it as a constraint and an open question for the business analyst (a requirement is missing), saying which you did.
6. Note the provisional reads of `adr-018` the feature relies on (the list of all artefacts, the outgoing links, the history) in the constraints, one sentence.
7. `transition.py set ftr-005 validated --check-only`: paste the output; do not confirm.

## Rules

- Follow the skill's Headless section for an Update; entries through `entries.py`; `check.py --paths` after every write; closing events. No greeting, no question, no `agf-git`, no commit. Touch only the feature file and its history.
- Never invent a code reference; never a person's name; French in the artefact, English report.

## Report

Write `<scratchpad>/reports/09c-feature-architect-verdict.md` in English: the headless result JSON, each item done / not applicable and why, the entries written, the `--check-only` output, the `check.py` output, and end with feedback bullets in this exact format, one per line:
`- 2026-10-20 · [+|-|?] <method | factory | herdr/intercom | tooling> — <what happened> — <evidence: file or command> — <suggestion>`
