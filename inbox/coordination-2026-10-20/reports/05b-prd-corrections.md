# Report 05b · PRD and glossary corrections

Vault: `~/dev/agentic-factory/sandbox/bmad-ihm-vault`. Nothing committed; only `product-knowledge/PRD.md` and `product-knowledge/PRODUCT-GLOSSARY.md` changed.

## Scripted edits

1. **Decision on the delivery wipe**: done. `entries.py decision prd` wrote `prd#d10` (PRD.md line 91), credited `coordinateur`.
2. **q11 rewritten**: done, with one deviation. `entries.py correct prd#q11` wrote `prd#q11` (PRD.md line 109). `entries.py correct --help` and its usage line give the key `{text}` only, so I sent `{"text": ...}` and left out the `by` key the brief lists. The script accepted the call with the new text.

## Hand edits: PRD.md

3. **Finalité**: done. The sentence from « Le frontmatter » to « … à côté de l'artefact lu » is replaced by « Le frontmatter s'affiche en tags et en pastilles de statut, les artefacts reliés se voient en graphe, et l'historique d'un artefact se lit comme un diff en ligne ; le reste est dans le périmètre », and the `[déclaré] (même source).` ending is kept.
4. **Lecture du code (GitCloneAdapter)**: done. Citation extended with `bmad-ihm:backend/src/main/java/tech/bank/bmadihm/application/indexing/ArtifactIndexingService.java`.
5. **Routes, one sentence added**: done. New line after the routes sentence: « L'application actuelle exige une connexion et quatre rôles (lecture, validation, audit, administration), avec des écrans d'onboarding `[observé]` (`bmad-ihm:frontend/src/app/app.routes.ts`). »
6. **Vision**: done. « business analyste » → « business analyst » (only in the Vision paragraph, the one sentence that carried it); « une expérience fluide et la plus agréable possible » → « une utilisation fluide et la plus agréable possible ».
7. **Périmètre, statuses**: done. « (actif, en cours…) » → « (`active`, `in-progress`…) ».
8. **Périmètre, journal des décisions**: done. The line now reads « … `product-delivery/history/` ; si la façon dont la méthode construit cet historique s'y prête mal, un gap est ouvert dans l'inbox de l'umbrella, pas contourné dans le produit `[déclaré]` (même source, décision 3). »
9. **Utilisateurs and q13**: done. « UX designer » → « UX Designer » and « architect » → « Architect » in the Utilisateurs bullet; in q13, « L'UX designer, l'architect et le PM » → « L'UX Designer, l'Architect et le PM ». « architecture » untouched.

## Hand edits: PRODUCT-GLOSSARY.md

10. **Pastille de statut**: done. « par exemple actif ou en cours » → « par exemple `active` ou `in-progress` » ; the « À éviter : badge de santé … » line removed with its preceding blank line.
11. **Super agent**: done. « … pour interagir directement avec lui. » → « … pour agir sur cet artefact. »

## Not touched (outside the brief's scope)

- `PRD.md` line 33, Vision: « la discussion avec le super agent … permet d'interagir directement avec lui » still has « interagir directement ». The brief's list does not name it.
- `PRD.md` line 78, decision d6: « l'UX designer doit confirmer » keeps the lowercase « UX designer ». It is a recorded decision (`d6`), and item 9 names only the Utilisateurs bullet and q13.

## `check.py --paths product-knowledge/PRD.md product-knowledge/PRODUCT-GLOSSARY.md`

```json
{"findings": [], "counts": {"error": 0, "warning": 0, "info": 0}, "checked": 2}
```

0 error, 0 warning. Grep confirmed the removed phrases (`business analyste`, `UX designer` in Utilisateurs and q13, `actif, en cours`, `badge de santé`, `interagir directement` in the glossary) no longer occur where the brief named them.

## Feedback

- 2026-10-20 · [-] tooling — The brief gives `by` as a key for `entries.py correct`, but `correct` takes only `{text}`, so the `by` in the brief could not be sent as written — `uv run agf-method/scripts/entries.py correct --help` (usage: `--input {-} ref`, help text: `{text}`) — Drop `by` from the `correct` step in the brief, or have `correct` accept and ignore it, so the brief and the script agree.
- 2026-10-20 · [?] method — The brief's item 8 keeps « décision 3 » as a citation, but the cadrage's decision numbering is local to the cadrage file and a reader of the PRD has no way to find it without the inbox note — `product-knowledge/PRD.md` line 53 — Cite the cadrage section (`inbox/cadrage-agf-studio-2026-10-20.md`, section 2, point 3) in full, as the PRD's other citations do.
- 2026-10-20 · [?] method — The brief's item 6 says « business analyste » → « business analyst » without saying whether every occurrence changes; I applied it to the one occurrence in the Vision paragraph — `product-knowledge/PRD.md` line 31 before the edit — Say « every occurrence » or « in Vision » explicitly in the brief.
- 2026-10-20 · [+] tooling — `check.py --paths` on the two edited files returns in one call and reports the counts directly — `uv run agf-method/scripts/check.py --paths product-knowledge/PRD.md product-knowledge/PRODUCT-GLOSSARY.md` — none.
