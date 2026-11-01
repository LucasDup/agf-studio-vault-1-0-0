---
id: sty-056
type: story
title: "Une saisie concurrente des jetons GitLab est refusée et les jetons du premier restent enregistrés"
status: ready
template_version: 4
requirements: [req-043]
depends_on: [sty-049, sty-055]
role: builder
repositories: [agf-studio-back, agf-studio-front]
---

# sty-056 · Une saisie concurrente des jetons GitLab est refusée et les jetons du premier restent enregistrés

## Description

Un membre dont les jetons GitLab ont changé depuis l'ouverture de l'écran lit un message au lieu d'écraser la saisie d'un autre membre (`req-043`).

## Critères d'acceptation

- `req-043#ac7` « Deux saisies en même temps »

## Limites

- À ne pas modifier : la saisie d'un seul membre, qui s'enregistre comme avant (sty-055).

## Références

- contrat space-gitlab-tokens (`space-gitlab-tokens.yaml`) — `ETag` et `If-Match`, code 412 `tokens-changed`
- `sc-013`, `sc-013#st7`

## Décisions

- **d2** · 2026-11-01 · Verdict global : bon — Course d'enregistrement couverte par req-043#ac7, version globale espace et 412 sans écrasement ; dépendance réelle à sty-055, stockage CAS livré.
  - Raison : Revue indépendante de la préparation existante, checklist et références lues. Corrections bornées de cette séance explicitement déclarées dans ftr-007#d17 et acceptées par l'orchestrateur ; aucune preuve d'implémentation prétendue.
  - Remplace : sty-056#d1
  - Décidé par : reviewer
_1 décision remplacée, voir l'historique._

- **d3** · 2026-11-01 · Passage au statut ready confirmé pour les stories de ftr-007 : Le titre dit ce qui existe ou fonctionne une fois la story terminée, et la description tient en une phrase. ; Le champ `requirements` n'est pas vide, ou la description dit pourquoi la story ne concerne que la livraison (migration, drapeau, mise en place). ; Les critères d'acceptation sont cités sous la forme `req-<nnn>#acN` (ils se résolvent dans les requirements liés, aucun n'est copié) ou sont des vérifications propres à la story écrites en Gherkin français ; l'un des deux au moins existe. ; La story est une tranche qu'une seule session peut planifier et terminer, et chaque critère est vérifiable sans avoir écrit le code. ; Chaque hypothèse est tranchée avec l'utilisateur ou gardée comme une décision étiquetée `[hypothèse]`. ; La checklist est validée.
  - Raison : confirmé par reviewer
  - Décidé par : reviewer
