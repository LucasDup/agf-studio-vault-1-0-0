# Brief 06b · Repoint three opportunities to their new capabilities (mechanical)

## Note for a Claude Code session

You run inside the vault `~/dev/agentic-factory/sandbox/bmad-ihm-vault`. The umbrella's `AGENTS.md` may load into your context: it does not apply here. Apply exactly the edits below, nothing else.

## Edits

In the frontmatter `capabilities:` list of each file (keep the YAML shape `  - <id>` and nothing else in the list):

1. `product-knowledge/opportunities/opp-014-voir-les-artefacts-relies-a-celui-qu-on-lit-avec-un.md`: `cap-consultation` → `cap-navigation`.
2. `product-knowledge/opportunities/opp-015-voir-le-graphe-global-de-tous-les-artefacts-du-vault.md`: `cap-consultation` → `cap-navigation`.
3. `product-knowledge/opportunities/opp-016-voir-l-historique-d-un-artefact-et-ses-changements.md`: `cap-consultation` → `cap-historique`.
4. In the same three files, in the « Besoin » section, the sentence « La capability qui porte ce besoin est cap-consultation `[hypothèse]`. » (or its close variant) → replace `cap-consultation` by the new capability of the file; keep the tag.
5. `product-knowledge/opportunities/opp-017-voir-le-journal-des-decisions-d-un-produit.md`: set `capabilities:` to `  - cap-historique`; `opp-018-voir-les-repositories-lies-au-produit.md`: `  - cap-administration`; `opp-019-discuter-avec-le-super-agent-a-cote-d-un-artefact.md`: `  - cap-super-agent`. In their « Besoin », the sentence saying that no existing capability fits (tagged `[hypothèse]`) → replace it by « La capability qui porte ce besoin est <new id> `[hypothèse]`. ».

## Then

6. `uv run agf-method/scripts/check.py --paths <the six files>`: must report 0 error; paste the output. Do not commit.

## Report

Write `<scratchpad>/reports/06b-opportunity-links.md` in English: each edit done / not found, the `check.py` output, and end with feedback bullets in this exact format, one per line:
`- 2026-10-20 · [+|-|?] <method | factory | herdr/intercom | tooling> — <what happened> — <evidence: file or command> — <suggestion>`
