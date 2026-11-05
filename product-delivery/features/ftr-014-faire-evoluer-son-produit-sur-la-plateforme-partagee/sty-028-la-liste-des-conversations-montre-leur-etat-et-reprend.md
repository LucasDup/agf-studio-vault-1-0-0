---
id: sty-028
type: story
title: "La liste distingue une conversation suspendue reprenable d'un abandon définitif"
status: draft
template_version: 4
requirements: [req-053]
depends_on: []
role: builder
repositories: [agf-studio-back, agf-studio-front]
---

# sty-028 · La liste distingue une conversation suspendue reprenable d'un abandon définitif

## Description

L'utilisateur retrouve ses conversations autorisées, reprend une exécution suspendue et distingue l'abandon définitif de la perte de travail selon req-053.

## Critères d'acceptation

- `req-053#ac1`
- `req-053#ac2`
- `req-053#ac3`
- `req-053#ac4`
- `req-053#ac5`

1. **La durée de rétention est une valeur de configuration** (`sty-028#c1`)
   **Étant donné** une durée de rétention du pod réglée dans la configuration de la plateforme
   **Quand** cette durée est atteinte pour une conversation non close
   **Alors** l'exécution est suspendue selon la sauvegarde prouvée du runtime, sans abandon implicite
   **Et** changer la durée ne demande aucun changement de code

2. **Une conversation reprise retrouve ses messages et ses changements dans une nouvelle session** (`sty-028#c2`)
   **Étant donné** une conversation suspendue non close, dont le pod a été détruit après sauvegarde prouvée
   **Quand** l'utilisateur la reprend
   **Alors** un nouveau pod reprend la branche distante et restaure son travail non approuvé selon le runtime durable
   **Et** les messages de la conversation sont affichés avec les changements proposés

## Références

- adr-028 et adr-025 — la rétention borne le pod ; l'abandon explicite clôt la conversation et supprime ses branches
- ftr-015 — runtime durable et famille publique v2, prérequis de la plateforme
- contrat conversations (`conversations-v2.json`) — liste et état d'une conversation, réutilisé depuis ftr-015
- `sc-016`
- req-053#d3 — réconciliation de la cible avec les décisions plus récentes

## Questions ouvertes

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
- **d5** · 2026-10-23 · Verdict global : faible — revue de spécification de ftr-002 (ftr-002#d23) : la story ne cite pas req-053#ac4 (abandon explicite), critère de son propre requirement, et aucune story ne livre l'abandon explicite ni le passage à abandonnee après inactivité, alors que req-053#ac2, req-053#ac3 et sty-028#c2 partent d'une conversation abandonnée (critique) ; jrn-013#q1 et ftr-002#q3 sont des références périmées (faible).
  - Raison : Revue de spécification de l'usine, exécution headless par le rôle reviewer, le 2026-10-23 ; transition.py rend req-053#ac4 sans story.
  - Décidé par : reviewer
- **d6** · 2026-10-23 · Verdict global : faible — revue de spécification de ftr-002 (ftr-002#d25), story inchangée depuis sty-028#d5 : req-053#ac4 (abandon explicite), critère de son propre requirement, n'est pas cité, et aucune story ne produit une conversation abandonnée (ni abandon explicite ni passage à abandonnee après la rétention, ftr-002#d14), alors que req-053#ac2, req-053#ac3 et sty-028#c2 en partent (élevé) ; jrn-013#q1 et ftr-002#q3 sont des références périmées (faible).
  - Raison : Revue de spécification de l'usine, exécution headless par le rôle reviewer, le 2026-10-23.
  - Décidé par : reviewer
- **d7** · 2026-10-23 · Verdict global : faible — revue de spécification de ftr-002, story inchangée depuis sty-028#d6 : req-053#ac4 (abandon explicite), critère de son propre requirement, n'est pas cité, et aucune story ne produit une conversation abandonnée (ni abandon explicite ni passage à abandonnee après la rétention, ftr-002#d14), alors que req-053#ac2, req-053#ac3 et sty-028#c2 en partent (élevé) ; jrn-013#q1 et ftr-002#q3 sont des références périmées (faible).
  - Raison : Revue de spécification de l'usine, exécution headless par le rôle reviewer, le 2026-10-23.
  - Décidé par : reviewer
- **d8** · 2026-10-23 · [déclaré] Le constat de la revue de spécification de ftr-002 (élevé) est traité : sty-028 cite req-053#ac4 (abandon explicite) et req-053#ac5 (passage à abandonnée après la rétention d'inactivité, ftr-002#d14), ajoutés à la liste des critères d'acceptation après req-053#ac3. Les critères sty-028#c1 et sty-028#c2 restent inchangés.
  - Raison : Constat de la revue de spécification de ftr-002 (ftr-002#d26) : aucune story ne produit une conversation abandonnée ; correction demandée à agf-ticket en exécution headless.
  - Décidé par : exécution headless
- **d9** · 2026-10-23 · Verdict global : excellent — seconde passe de la revue de spécification de ftr-002, sur la correction sty-028#d8 : req-053#ac4 (abandon explicite, route PATCH de conversations.yaml) et req-053#ac5 (passage à abandonnée après la rétention d'inactivité) sont cités, une story produit donc la conversation abandonnée dont partent req-053#ac2, req-053#ac3 et sty-028#c2 ; le constat élevé est levé. Restent des constats faibles : la description dit « les trois critères de req-053 » alors que cinq sont cités et ne nomme ni l'abandon explicite ni le passage après inactivité ; jrn-013#q1 et ftr-002#q3, répondues, sont à remplacer par jrn-013#d2 et ftr-002#d14 ; sty-028#c1 dit « configuration du poste » là où req-053 dit « configuration de la plateforme » ; la section « Questions ouvertes », vide, précède « Décisions ».
  - Raison : Revue de spécification de l'usine, seconde passe après la correction, exécution headless par le rôle reviewer, le 2026-10-23 (lentilles critique et cas limites).
  - Décidé par : reviewer
- **d10** · 2026-10-23 · Passage au statut ready confirmé pour les stories de ftr-002 : Le titre dit ce qui existe ou fonctionne une fois la story terminée, et la description tient en une phrase. ; Le champ `requirements` n'est pas vide, ou la description dit pourquoi la story ne concerne que la livraison (migration, drapeau, mise en place). ; Les critères d'acceptation sont cités sous la forme `req-<nnn>#acN` (ils se résolvent dans les requirements liés, aucun n'est copié) ou sont des vérifications propres à la story écrites en Gherkin français ; l'un des deux au moins existe. ; La story est une tranche qu'une seule session peut planifier et terminer, et chaque critère est vérifiable sans avoir écrit le code. ; Chaque hypothèse est tranchée avec l'utilisateur ou gardée comme une décision étiquetée `[hypothèse]`. ; La checklist est validée.
  - Raison : confirmé par reviewer
  - Décidé par : reviewer
- **d11** · 2026-11-01 · La story revient draft et ses checks ciblent désormais la suspension reprenable et l’abandon définitif de req-053#d3. La reprise attend le runtime durable de ftr-015 ; le découpage de ftr-014 attribuera ses stories d’interface et prérequis locaux avant nouvelle acceptation. Les anciennes preuves et décisions sont conservées comme historique, non comme validation de cette correction.
  - Raison : Revue indépendante du contrat runtime et correction de périmètre autorisée par l’orchestrateur ; accepted adr-024/025 postérieurs aux choix historiques.
  - Décidé par : reviewer
- **d12** · 2026-11-05 · adr-028 remplace adr-024 (acceptée le 2026-11-05) ; les règles citées sont inchangées, seul l'ordre de la clôture change. Décidé par : Analyst.
  - Raison : adr-024 est devenu superseded à l'acceptation d'adr-028 (VLT-07) ; la citation du ticket suit l'ADR en vigueur.
  - Décidé par : analyst
