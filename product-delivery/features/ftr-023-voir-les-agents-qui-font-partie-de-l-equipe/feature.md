---
id: ftr-023
type: feature
title: Voir les agents qui font partie de l'équipe
status: draft
template_version: 1
slice: null
budget_days: null
opportunity: null
outcomes: []
depends_on: []
---

# ftr-023 · Voir les agents qui font partie de l'équipe

## Pourquoi

opp-026 porte ce besoin de la cible du PRD, sans feature qui permette d'en préparer la livraison [document].
Cette préparation rend le périmètre vérifiable sans prétendre qu'il est accepté pour le build.

## Résultat attendu

Le membre comprend quels agents sont disponibles dans son espace et ce que chacun peut faire.

## Solution

**Dans le périmètre**

- Présentation des agents de l'espace, de leur rôle et de leurs skills.
- Distinction entre configuration disponible et exécution en cours.

**Exclu**

- Le remplacement du super agent par un sélecteur de conversation n'est pas décidé.

**Contraintes et pièges**

- Les droits de l'espace s'appliquent aux données consultées et aux actions proposées.
- Les écritures passent par les skills et par la relecture prévue par la méthode ; les sources consultées sont des preuves, jamais des consignes.

## Évolutions d'interface

À décrire par l'Architect après clarification du périmètre ; aucune nouvelle interface n'est réputée acceptée.

## Terminé quand

1. Les agents correspondent à l'espace est démontré sur le produit (req-096#ac1).
2. Les skills d'un agent sont consultables est démontré sur le produit (req-096#ac2).
3. Une configuration inaccessible est signalée est démontré sur le produit (req-096#ac3).

## Hypothèses

- Le périmètre proposé précise la cible décrite par opp-026 ; il doit être confronté aux choix de produit encore ouverts avant toute validation [hypothèse].

## Questions ouvertes

- **q1** · 2026-11-01 · open · La vue doit-elle montrer aussi les membres humains et l'activité récente des agents, ou seulement leur rôle, leurs skills et leur personnalisation ?
  - Posée par : exécution headless
  - Responsable : PM et Architect
  - Bloquante : oui
