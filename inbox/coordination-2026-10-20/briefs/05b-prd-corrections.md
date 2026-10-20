# Brief 05b · Apply the review corrections to the PRD and glossary (mechanical)

## Note for a Claude Code session

You run inside the vault `~/dev/agentic-factory/sandbox/bmad-ihm-vault`. The umbrella's `AGENTS.md` may load into your context: it does not apply here. Paths are relative to the vault root unless absolute. Apply exactly the edits below, nothing else; do not reformulate.

## Files

- `product-knowledge/PRD.md`
- `product-knowledge/PRODUCT-GLOSSARY.md`

## Edits by script (one `uv run …` per shell call, JSON through `--input -`, heredoc allowed)

1. `uv run agf-method/scripts/entries.py decision prd --input -` with:
   `{"text": "Le travail de delivery de l'ancienne direction est remis à plat : les features ftr-001 à ftr-004 et leurs stories sont dropped, leurs requirements retired, les opportunities opp-001 à opp-012 dropped ; aucun fichier n'est supprimé.", "reason": "Décision 4 du cadrage d'agf-studio [déclaré] (product owner d'agf-studio, 2026-10-20, inbox/cadrage-agf-studio-2026-10-20.md). Ce qu'on abandonne : livrer la chaîne de preuve de BMAD-IHM.", "by": "coordinateur"}`
2. `uv run agf-method/scripts/entries.py correct prd#q11 --input -` with the question's text rewritten as:
   `{"text": "agf-studio doit-il tourner dans le réseau de l'entreprise, ou peut-il être hébergé hors de ce réseau ? Le cadrage ne le dit pas [hypothèse], et la réponse décide de ce que le socle technique peut garder (accès aux repositories, runtime de l'agent).", "by": "coordinateur"}`
   Read `entries.py --help` first for the exact keys of `correct`; if `correct` refuses a question, report it and leave q11 as it is.

## Edits by hand (exact replacements; find the sentence, replace it, keep the evidence tag and citation that follow it)

In `product-knowledge/PRD.md`:

3. Finalité, the sentence beginning « Le frontmatter s'affiche en tags et en pastilles de statut à code couleur, et le corps de l'artefact est rendu ; les artefacts reliés … » up to « … à côté de l'artefact lu » → replace the whole sentence (keep its ` [déclaré] (même source).` ending) by: « Le frontmatter s'affiche en tags et en pastilles de statut, les artefacts reliés se voient en graphe, et l'historique d'un artefact se lit comme un diff en ligne ; le reste est dans le périmètre ».
4. « Il clone un repository git en lecture seule, indexe les fichiers markdown et analyse leur frontmatter `[observé]` (`bmad-ihm:backend/src/main/java/tech/bank/bmadihm/adapter/out/git/GitCloneAdapter.java`). » → add the indexing service to the citation: « … `[observé]` (`bmad-ihm:backend/src/main/java/tech/bank/bmadihm/adapter/out/git/GitCloneAdapter.java`, `bmad-ihm:backend/src/main/java/tech/bank/bmadihm/application/indexing/ArtifactIndexingService.java`). »
5. In « Ce que le produit fait aujourd'hui », after the sentence on routes (« Les routes ne portent ni vue de graphe ni discussion avec un agent … »), add one sentence: « L'application actuelle exige une connexion et quatre rôles (lecture, validation, audit, administration), avec des écrans d'onboarding `[observé]` (`bmad-ihm:frontend/src/app/app.routes.ts`). »
6. Vision: « business analyste » → « business analyst » ; « une expérience fluide et la plus agréable possible » → « une utilisation fluide et la plus agréable possible ».
7. Périmètre: « (actif, en cours…) » → « (`active`, `in-progress`…) ».
8. Périmètre, the line « Montrer le journal des décisions : les entrées de `product-delivery/history/` `[déclaré]` (même source). » → « Montrer le journal des décisions : les entrées de `product-delivery/history/` ; si la façon dont la méthode construit cet historique s'y prête mal, un gap est ouvert dans l'inbox de l'umbrella, pas contourné dans le produit `[déclaré]` (même source, décision 3). »
9. Utilisateurs and q13: « UX designer » → « UX Designer » ; « architect » (lowercase, as a role name) → « Architect ». Do not touch « architecture ».

In `product-knowledge/PRODUCT-GLOSSARY.md`:

10. « Pastille de statut »: « par exemple actif ou en cours » → « par exemple `active` ou `in-progress` » ; remove the line « - **À éviter :** badge de santé (…) » entirely.
11. « Super agent »: « avec lequel un utilisateur discutera à côté d'un artefact pour interagir directement avec lui. » → « avec lequel un utilisateur discutera à côté d'un artefact pour agir sur cet artefact. »

## Then

12. `uv run agf-method/scripts/check.py --paths product-knowledge/PRD.md product-knowledge/PRODUCT-GLOSSARY.md`: must report 0 error; paste the output.
13. `grep -n` is allowed here only to verify your edits; do not commit.

## Report

Write `<scratchpad>/reports/05b-prd-corrections.md` in English: each edit with done / not found / refused and the script's message, the `check.py` output, and end with feedback bullets in this exact format, one per line:
`- 2026-10-20 · [+|-|?] <method | factory | herdr/intercom | tooling> — <what happened> — <evidence: file or command> — <suggestion>`
