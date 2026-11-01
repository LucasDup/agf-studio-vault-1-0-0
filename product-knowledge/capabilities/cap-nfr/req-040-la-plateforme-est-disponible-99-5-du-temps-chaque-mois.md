---
id: req-040
type: requirement
title: La plateforme est disponible 99,5 % du temps chaque mois
status: active
template_version: 4
kind: non-functional
provenance: null
slice: null
opportunities: []
features: [ftr-018]
replaces: null
adrs: [adr-015, adr-022]
---

# req-040 · La plateforme est disponible 99,5 % du temps chaque mois

## Requirement

Le système doit être disponible pour ouvrir un espace et lancer une conversation au moins 99,5 % du temps chaque mois, sur son déploiement partagé.

## Catégorie

disponibilité

## Seuil

99,5 % de disponibilité sur le mois calendaire, soit environ 3 h 39 min d'indisponibilité au plus par mois, maintenances planifiées comprises ; une indisponibilité de GitHub Copilot ou de GitLab est comptée à part `[document]` (99,5 % est l'objectif courant pour un outil interne à impact modéré ; uptime.is, manageengine.com). Standard du marché retenu par le product owner d'agf-studio [déclaré] (2026-10-20). Ne s'applique pas au MVP en local.

## Vérification

Sonde de supervision qui ouvre l'espace de test et démarre une conversation toutes les minutes, avec un rapport mensuel ; responsable : l'équipe qui opère agf-studio sur EKS (`architecture#q28`).

## Décisions

- **d1** · 2026-10-29 · Mission 21 : la référence de gouvernance adr-015 est maintenue, règle regroupée après sa supersession par la méthode ; aucun comportement, critère ni statut du requirement ne change.
  - Raison : adr-015 conserve les choix de déploiement et la borne des scripts d’adr-015 ; correction de référence vivante uniquement. Les anciennes stories done et les décisions historiques ne sont pas réécrites.
  - Décidé par : analyst
- **d2** · 2026-11-01 · Correction en place de la liste `adrs` : adr-015, adr-022 conservée, les ADR cités étant remplacés par les ADR consolidés (architecture#d65). Aucun critère d'acceptation ne change.
  - Raison : Les ADR cités sont passés superseded ; la liste pointe vers ceux qui portent la règle.
  - Décidé par : Architect (mandat du product owner d'agf-studio)
