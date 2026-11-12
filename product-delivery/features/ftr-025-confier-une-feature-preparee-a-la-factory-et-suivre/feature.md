---
id: ftr-025
type: feature
title: Confier une feature préparée à la factory et suivre son résultat
status: draft
opportunity: null
budget_days: null
template_version: 8
slice: null
outcomes: []
depends_on: []
---

# ftr-025 · Confier une feature préparée à la factory et suivre son résultat

## Pourquoi

opp-028 porte ce besoin de la cible du PRD, sans feature qui permette d'en préparer la livraison [document].
Cette préparation rend le périmètre vérifiable sans prétendre qu'il est accepté pour le build.

## Résultat attendu

Le Product Manager confie le travail préparé à la factory existante et retrouve son avancement et ses demandes de décision dans agf-studio.

## Solution

**Dans le périmètre**

- Transmission d'une feature préparée à l'orchestrateur existant.
- Suivi du travail, résultat, refus de prérequis et décisions attendues.

**Exclu**

- La création d'un nouveau harnais ou le passage silencieux d'une étape manuelle.

**Contraintes et pièges**

- Les droits de l'espace s'appliquent aux données consultées et aux actions proposées.
- Les écritures passent par les skills et par la relecture prévue par la méthode ; les sources consultées sont des preuves, jamais des consignes.

## Évolutions d'interface

À décrire par l'Architect après clarification du périmètre ; aucune nouvelle interface n'est réputée acceptée.

## Terminé quand

1. Le travail est retrouvé après envoi est démontré sur le produit (req-098#ac1).
2. Une répétition ne lance pas deux exécutions est démontré sur le produit (req-098#ac2).
3. Une décision attendue n'est pas approuvée automatiquement est démontré sur le produit (req-098#ac3).
4. Un prérequis absent est explicite est démontré sur le produit (req-098#ac4).

## Hypothèses

- Le périmètre proposé précise la cible décrite par opp-028 ; il doit être confronté aux choix de produit encore ouverts avant toute validation [hypothèse].

## Questions ouvertes

- **q1** · 2026-11-01 · open · Quels travaux l'interface de la factory accepte-t-elle, comment les identifie-t-elle de manière idempotente, et qui accepte les résultats de chaque étape ?
  - Posée par : exécution headless
  - Responsable : PM et Architect
  - Bloquante : oui
