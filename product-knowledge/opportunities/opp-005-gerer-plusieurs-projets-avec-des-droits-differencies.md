---
id: opp-005
type: opportunity
title: "Gérer plusieurs projets avec des droits différenciés par projet"
status: new
template_version: 2
capabilities:
  - cap-administration
  - cap-acces
kpis: []
---

# opp-005 · Gérer plusieurs projets avec des droits différenciés par projet

## Besoin

Le sponsor prévoit qu'une instance gère plusieurs projets, chacun avec ses propres droits par rôle, au lieu d'un seul projet à la fois.
Il l'a rangé en v2 parce que la première version se limite à un projet ; il demande que l'architecture reste compatible, sans refonte majeure.
Les sources se contredisent sur l'état réel : le code stocke déjà plusieurs Projets raccordés, ce que le PRD du produit porte en question ouverte (`prd#q2`).

## Demandes

- **2026-10-14** · CTO (sponsor du produit), banque régulée · PRD de planification, section Growth Features : « Multi-projet avec droits différenciés (RBAC par projet). » Le périmètre de la première version dit « Mono-projet » et l'exigence de scalabilité NFR24 demande une « architecture compatible multi-projet en v2 sans refactor majeur ». [document]
