---
id: ftr-024
type: feature
title: Adapter les agents à la façon de travailler de l'espace
status: draft
template_version: 1
slice: null
budget_days: null
opportunity: null
outcomes: []
depends_on: [ftr-002]
---

# ftr-024 · Adapter les agents à la façon de travailler de l'espace

## Pourquoi

opp-027 porte ce besoin de la cible du PRD, sans feature qui permette d'en préparer la livraison [document].
Cette préparation rend le périmètre vérifiable sans prétendre qu'il est accepté pour le build.

## Résultat attendu

L'équipe relit puis applique ses propres instructions et connaissances aux agents de son espace.

## Solution

**Dans le périmètre**

- Personnalisation par la conversation et les skills existants.
- Relecture du périmètre affecté et application après approbation.

**Exclu**

- Un second éditeur de configuration qui contourne les skills.

**Contraintes et pièges**

- Les droits de l'espace s'appliquent aux données consultées et aux actions proposées.
- Les écritures passent par les skills et par la relecture prévue par la méthode ; les sources consultées sont des preuves, jamais des consignes.

## Évolutions d'interface

À décrire par l'Architect après clarification du périmètre ; aucune nouvelle interface n'est réputée acceptée.

## Terminé quand

1. La personnalisation est relue est démontré sur le produit (req-097#ac1).
2. Les autres espaces restent inchangés est démontré sur le produit (req-097#ac2).
3. L'abandon ne change pas l'agent est démontré sur le produit (req-097#ac3).

## Hypothèses

- Le périmètre proposé précise la cible décrite par opp-027 ; il doit être confronté aux choix de produit encore ouverts avant toute validation [hypothèse].

## Questions ouvertes

- **q1** · 2026-11-01 · open · Quelle connaissance supplémentaire est admise pour un agent et à quel moment une conversation déjà ouverte prend-elle en compte une personnalisation approuvée ?
  - Posée par : exécution headless
  - Responsable : PM et Architect
  - Bloquante : oui
