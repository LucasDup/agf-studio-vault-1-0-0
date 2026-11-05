---
id: sty-128
type: story
title: "Chaque chiffre de l'accueil dit ce qu'il compte"
status: in-progress
template_version: 4
requirements: [req-104]
depends_on: [sty-124, sty-125]
role: builder
repositories: [agf-studio-front]
---

# sty-128 · Chaque chiffre de l'accueil dit ce qu'il compte

## Description

Cette story écrit avec chaque tuile et chaque compte de l'accueil l'unité et les statuts qu'il additionne, ou son type et son statut, avec les statuts que le back end annonce et les libellés de la méthode installée, vers req-104.

## Critères d'acceptation

- `req-104#ac1` « Une tuile dit ce qu'elle compte »
- `req-104#ac3` « Un compte par type dit son type et son statut »

## Limites

- À ne pas modifier : le regroupement des statuts en « en cours », « prévu » et « en vigueur » et la disposition des tuiles (`req-030`, `req-072`).
- À ne pas modifier : le chiffre lui-même ; la somme des statuts annoncés est prouvée côté back end par `req-104#ac2`.
- Le front n'écrit aucune liste de statuts par groupe : il écrit celle que le back end annonce (`prd#d54`).

## Références

- sc-002#st11 — chiffres expliqués ; identifiants `vault-home-count-tile`, `vault-home-count-tile-scope`, `vault-home-type-status-count`
- ftr-028#d13 — le statut est écrit par son libellé, le type tel que la méthode l'écrit
- ftr-028#d15 — nom accessible au singulier et pour zéro ; mise en forme du nombre propre au front
- req-104#d2 — décision d'alignement des libellés
- interface vault-overview (`openapi.yaml`) — `getVaultOverview`, groupes avec leurs statuts (sty-124)
- `agf-studio-front:src/app/artifacts/vault-overview.component.html` — tuiles et comptes par type de l'accueil
- `agf-studio-front:src/app/artifacts/vault-overview.model.ts` — groupes lus aujourd'hui sans leurs statuts

## Décisions

- **d1** · 2026-11-05 · Passage au statut ready confirmé pour les stories de ftr-028 : Le titre dit ce qui existe ou fonctionne une fois la story terminée, et la description tient en une phrase. ; Le champ `requirements` n'est pas vide, ou la description dit pourquoi la story ne concerne que la livraison (migration, drapeau, mise en place). ; Les critères d'acceptation sont cités sous la forme `req-<nnn>#acN` (ils se résolvent dans les requirements liés, aucun n'est copié) ou sont des vérifications propres à la story écrites en Gherkin français ; l'un des deux au moins existe. ; La story est une tranche qu'une seule session peut planifier et terminer, et chaque critère est vérifiable sans avoir écrit le code. ; Chaque hypothèse est tranchée avec l'utilisateur ou gardée comme une décision étiquetée `[hypothèse]`. ; La checklist est validée.
  - Raison : confirmé par analyst (délégation du product owner, 2026-11-05)
  - Décidé par : analyst (délégation du product owner, 2026-11-05)
