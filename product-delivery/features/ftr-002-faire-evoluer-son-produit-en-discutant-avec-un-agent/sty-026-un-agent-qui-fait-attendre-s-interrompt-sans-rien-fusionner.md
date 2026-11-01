---
id: sty-026
type: story
title: "Un agent qui fait attendre s'interrompt sans rien fusionner"
status: ready
template_version: 3
requirements: [req-051]
depends_on: [sty-020, sty-023]
role: builder
repositories: [agf-studio-back, agf-studio-front]
---

# sty-026 · Un agent qui fait attendre s'interrompt sans rien fusionner

## Description

L'utilisateur voit une indication de progression et un bouton « Interrompre » quand l'agent met plus de 10 s à répondre, et l'interruption arrête l'agent sans rien fusionner, vers les trois critères de `req-051`.

## Critères d'acceptation

- `req-051#ac1`
- `req-051#ac2`
- `req-051#ac3`

1. **L'interruption ferme la session de l'agent** (`sty-026#c1`)
   **Étant donné** un agent qui travaille depuis plus de 10 s sans début de réponse
   **Quand** l'utilisateur clique « Interrompre »
   **Alors** la session de l'agent est fermée et ne produit plus de réponse pour ce message
   **Et** la conversation reste ouverte pour un nouveau message
2. **Les changements déjà écrits restent à relire** (`sty-026#c2`)
   **Étant donné** une conversation interrompue dont l'agent avait déjà écrit un fichier
   **Quand** l'utilisateur ouvre la relecture
   **Alors** le fichier écrit est proposé dans les changements indexés comme les autres
   **Et** rien n'est approuvé, fusionné ni publié sans les gestes explicites de l'utilisateur

## Références

- adr-055 — le flux porte l'événement d'erreur et la fin
- contrat conversations (`conversations.yaml`) — route d'interruption
- `sc-010`
- req-039 — le seuil de temps de réponse, hors de cette story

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
- **d5** · 2026-10-21 · The story is one slice that a single working session can plan and finish, and each criterion is checkable without having written the code.
  - Raison : Revue de spécification de ftr-002 (ftr-002#d6) : ligne de gate confirmée par le rôle reviewer.
  - Décidé par : reviewer
- **d6** · 2026-10-21 · The checklist passes, and for a story in a feature, the feature is not `dropped`.
  - Raison : Revue de spécification de ftr-002 (ftr-002#d6) : ligne de gate confirmée par le rôle reviewer.
  - Décidé par : reviewer
- **d7** · 2026-10-23 · Verdict global : bon — revue de spécification de ftr-002 (ftr-002#d23) : la story tient, ses critères se vérifient sans le code et suivent le contrat conversations ; il ne reste que des références périmées, constat faible.
  - Raison : Revue de spécification de l'usine, exécution headless par le rôle reviewer, le 2026-10-23.
  - Décidé par : reviewer
- **d8** · 2026-10-23 · Passage au statut ready confirmé pour les stories de ftr-002 : Le titre dit ce qui existe ou fonctionne une fois la story terminée, et la description tient en une phrase. ; Le champ `requirements` n'est pas vide, ou la description dit pourquoi la story ne concerne que la livraison (migration, drapeau, mise en place). ; Les critères d'acceptation sont cités sous la forme `req-<nnn>#acN` (ils se résolvent dans les requirements liés, aucun n'est copié) ou sont des vérifications propres à la story écrites en Gherkin français ; l'un des deux au moins existe. ; La story est une tranche qu'une seule session peut planifier et terminer, et chaque critère est vérifiable sans avoir écrit le code. ; Chaque hypothèse est tranchée avec l'utilisateur ou gardée comme une décision étiquetée `[hypothèse]`. ; La checklist est validée.
  - Raison : confirmé par reviewer
  - Décidé par : reviewer
- **d9** · 2026-11-01 · Amendé le 2026-11-01 sur décision du product owner (rapport 50, option « amender ») : le critère décrit la règle locale que les adr-084 à 087 laissent en vigueur sur le poste (relecture indexée, approbation d'un commit, « Terminer et publier » avec push vers origin, identité configurée, un conflit abandonne la fusion et libère la conversation) ; la moitié plateforme passe à la tranche plateforme de ftr-002. c1 (la session est fermée) et c2 (le fichier écrit est listé à la relecture, prouvé par le test du rapport 43).
  - Raison : L'audit des statuts (rapport 38) montre que le code livré est la tranche locale, relue et testée ; les critères d'origine décrivaient un autre parcours.
  - Décidé par : analyst
