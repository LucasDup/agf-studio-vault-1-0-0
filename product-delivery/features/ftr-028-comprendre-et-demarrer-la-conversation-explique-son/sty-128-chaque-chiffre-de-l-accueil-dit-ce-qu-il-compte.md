---
id: sty-128
type: story
title: "Chaque chiffre de l'accueil dit ce qu'il compte"
status: draft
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
