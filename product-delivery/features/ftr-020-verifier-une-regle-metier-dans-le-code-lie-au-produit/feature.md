---
id: ftr-020
type: feature
title: Vérifier une règle métier dans le code lié au produit
status: draft
template_version: 1
slice: null
budget_days: null
opportunity: null
outcomes: []
depends_on: [ftr-004]
---

# ftr-020 · Vérifier une règle métier dans le code lié au produit

## Pourquoi

opp-023 porte ce besoin de la cible du PRD, sans feature qui permette d'en préparer la livraison [document].
Cette préparation rend le périmètre vérifiable sans prétendre qu'il est accepté pour le build.

## Résultat attendu

Le Business Analyst obtient une vérification sourcée d'une règle métier contre une révision identifiée du code.

## Solution

**Dans le périmètre**

- Vérification d'un requirement dans les repositories liés accessibles.
- Distinction entre concordance observée, écart et absence de preuve.

**Exclu**

- La modification du code et la certification de l'absence de tout défaut.

**Contraintes et pièges**

- Les droits de l'espace s'appliquent aux données consultées et aux actions proposées.
- Les écritures passent par les skills et par la relecture prévue par la méthode ; les sources consultées sont des preuves, jamais des consignes.

## Évolutions d'interface

À décrire par l'Architect après clarification du périmètre ; aucune nouvelle interface n'est réputée acceptée.

## Terminé quand

1. Une concordance cite sa preuve est démontré sur le produit (req-093#ac1).
2. Un écart est distingué d'une concordance est démontré sur le produit (req-093#ac2).
3. Un code inaccessible ne produit pas de certification est démontré sur le produit (req-093#ac3).

## Hypothèses

- Le périmètre proposé précise la cible décrite par opp-023 ; il doit être confronté aux choix de produit encore ouverts avant toute validation [hypothèse].

## Questions ouvertes

- **q1** · 2026-11-01 · open · La réponse du super agent avec références de code et limites de preuve suffit-elle à la première livraison, ou un écran de vérification est-il requis ?
  - Posée par : exécution headless
  - Responsable : PM et Architect
  - Bloquante : oui
