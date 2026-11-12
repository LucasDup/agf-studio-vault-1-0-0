---
id: ftr-021
type: feature
title: Relier le code graph à la connaissance du produit
status: draft
opportunity: null
budget_days: null
template_version: 8
slice: null
outcomes: []
depends_on: [ftr-004, ftr-016]
---

# ftr-021 · Relier le code graph à la connaissance du produit

## Pourquoi

opp-024 porte ce besoin de la cible du PRD, sans feature qui permette d'en préparer la livraison [document].
Cette préparation rend le périmètre vérifiable sans prétendre qu'il est accepté pour le build.

## Résultat attendu

L'équipe technique navigue entre les éléments du code et leurs artefacts en connaissant la révision de chaque lien.

## Solution

**Dans le périmètre**

- Vue des éléments de code reliés aux artefacts.
- Provenance et révision des liens, absence de lien et information périmée explicites.

**Exclu**

- Une attestation automatique que toute la documentation est à jour.

**Contraintes et pièges**

- Les droits de l'espace s'appliquent aux données consultées et aux actions proposées.
- Les écritures passent par les skills et par la relecture prévue par la méthode ; les sources consultées sont des preuves, jamais des consignes.

## Évolutions d'interface

À décrire par l'Architect après clarification du périmètre ; aucune nouvelle interface n'est réputée acceptée.

## Terminé quand

1. Un lien permet de retrouver sa preuve est démontré sur le produit (req-094#ac1).
2. Une révision plus récente rend l'état explicite est démontré sur le produit (req-094#ac2).
3. Une absence de lien n'est pas une preuve de conformité est démontré sur le produit (req-094#ac3).

## Hypothèses

- Le périmètre proposé précise la cible décrite par opp-024 ; il doit être confronté aux choix de produit encore ouverts avant toute validation [hypothèse].

## Questions ouvertes

- **q1** · 2026-11-01 · open · Quels éléments forment les points du code graph et quelle preuve établit un lien vers un artefact, y compris ce que opp-024 appelle le runbook ?
  - Posée par : exécution headless
  - Responsable : PM et Architect
  - Bloquante : oui
