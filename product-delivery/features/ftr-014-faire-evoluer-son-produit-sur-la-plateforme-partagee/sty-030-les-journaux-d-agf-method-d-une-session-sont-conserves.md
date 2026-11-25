---
id: sty-030
type: story
title: "Les journaux d'agf-method d'une session sont conservés tels quels à la fin de la conversation"
status: dropped
template_version: 1
requirements: [req-055]
depends_on: [sty-020, sty-024]
role: builder
repositories: [agf-studio-back]
---

# sty-030 · Les journaux d'agf-method d'une session sont conservés tels quels à la fin de la conversation

## Description

Les responsables de la méthode retrouvent les journaux qu'agf-method a écrits dans une session, après la destruction du conteneur, sans qu'ils entrent dans le vault, vers les trois critères de `req-055`.

## Critères d'acceptation

- `req-055#ac1`
- `req-055#ac2`
- `req-055#ac3` — la fusion de « OK » (sty-024) ne reprend aucun fichier de `agf-method/logs/`

1. **Les journaux sont copiés avant la destruction du conteneur** (`sty-030#c1`)
   **Étant donné** une conversation qui se termine avec des journaux dans son worktree
   **Quand** la fin de conversation détruit le conteneur de session
   **Alors** la copie des journaux est faite avant la destruction
   **Et** une copie en échec est signalée aux responsables sans empêcher la fin de la conversation

## Références

- adr-018 — les journaux sont copiés tels quels dans MongoDB
- adr-024 — le conteneur est détruit à la fin de la conversation (la version locale suit encore la règle remplacée telle qu'écrite : ARCHITECTURE.md, Écarts)
- ftr-002#q3 — ce qu'est la fin d'une conversation

## Décisions

- **d1** · 2026-10-21 · The title says what exists or works when the story is done, and the description is one sentence.
  - Raison : Revue de spécification de ftr-002 (ftr-002#d6) : ligne de gate confirmée par le rôle reviewer.
  - Décidé par : reviewer
- **d2** · 2026-10-21 · `requirements` is not empty, or the description says why the story is delivery-only (migration, flag, set-up).
  - Raison : Revue de spécification de ftr-002 (ftr-002#d6) : ligne de gate confirmée par le rôle reviewer.
  - Décidé par : reviewer
- **d3** · 2026-10-21 · Acceptance criteria are cited as `req-<nnn>#acN` (they resolve in the linked requirements, none is copied) or are story-only checks written in French Gherkin; at least one of the two exists.
  - Raison : Revue de spécification de ftr-002 (ftr-002#d6) : ligne de gate confirmée par le rôle reviewer.
  - Décidé par : reviewer
- **d4** · 2026-10-21 · Each assumption is an open question offered to the user; no blocking question is open; every reference resolves.
  - Raison : Revue de spécification de ftr-002 (ftr-002#d6) : ligne de gate confirmée par le rôle reviewer.
  - Décidé par : reviewer
- **d5** · 2026-10-23 · Verdict global : bon — revue de spécification de ftr-002 (ftr-002#d23) : la story tient, ses critères se vérifient sans le code et suivent le contrat conversations ; il ne reste que des références périmées, constat faible.
  - Raison : Revue de spécification de l'usine, exécution headless par le rôle reviewer, le 2026-10-23.
  - Décidé par : reviewer
- **d6** · 2026-10-23 · Passage au statut ready confirmé pour les stories de ftr-002 : Le titre dit ce qui existe ou fonctionne une fois la story terminée, et la description tient en une phrase. ; Le champ `requirements` n'est pas vide, ou la description dit pourquoi la story ne concerne que la livraison (migration, drapeau, mise en place). ; Les critères d'acceptation sont cités sous la forme `req-<nnn>#acN` (ils se résolvent dans les requirements liés, aucun n'est copié) ou sont des vérifications propres à la story écrites en Gherkin français ; l'un des deux au moins existe. ; La story est une tranche qu'une seule session peut planifier et terminer, et chaque critère est vérifiable sans avoir écrit le code. ; Chaque hypothèse est tranchée avec l'utilisateur ou gardée comme une décision étiquetée `[hypothèse]`. ; La checklist est validée.
  - Raison : confirmé par reviewer
  - Décidé par : reviewer
- **d7** · 2026-11-01 · Story abandonnée : le product owner confirme qu'aucun journal d'agf-method n'est copié dans MongoDB (réponse du 2026-11-01, en accord avec architecture#d56). Les journaux quitteront agf-method/logs/ vers un outil dédié de la méthode ; agf-studio ne les conserve pas. req-055 est retirée pour la même raison.
  - Raison : Réponse du product owner [déclaré] (2026-11-01) : « pas de copie dans Mongo ».
  - Décidé par : product owner d'agf-studio
