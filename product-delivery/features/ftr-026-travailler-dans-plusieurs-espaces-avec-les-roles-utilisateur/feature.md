---
id: ftr-026
type: feature
title: Travailler dans plusieurs espaces avec les rôles utilisateur et viewer
status: draft
template_version: 8
slice: null
budget_days: null
opportunity: null
outcomes: []
depends_on: [ftr-001, ftr-015]
---

# ftr-026 · Travailler dans plusieurs espaces avec les rôles utilisateur et viewer

## Pourquoi

prd#d51 définit les deux rôles et adr-022 décrit plusieurs espaces étanches, tandis que ftr-001 exclut encore plusieurs trigrammes [document].
Cette feature prépare ce périmètre sans considérer prd#q25 comme déjà tranchée.

## Résultat attendu

Chaque membre travaille uniquement dans les espaces et avec les actions que son habilitation permet.

## Solution

**Dans le périmètre**

- Liste et changement d'espace parmi les trigrammes habilités.
- Isolation des données, état d'interface et opérations entre espaces.
- Mode question du viewer et refus des écritures non autorisées.

**Exclu**

- La création d'un annuaire propre à agf-studio ; les habilitations restent externes.

**Contraintes et pièges**

- Les contrôles d'accès s'appliquent côté serveur et à chaque changement d'habilitation.
- Les droits encore indécis du viewer restent une proposition, jamais une permission accordée implicitement.

## Évolutions d'interface

Les interfaces d'accès et de conversation doivent être précisées par l'Architect avant le découpage.

## Terminé quand

1. Le changement d'espace et le refus d'accès direct satisfont req-099#ac1 et req-099#ac2.
2. Le retrait d'accès s'applique à la requête suivante (req-099#ac3, req-100#ac3).
3. Une question du viewer laisse la connaissance inchangée (req-100#ac1).
4. Toute tentative d'écriture ou d'approbation du viewer est refusée côté serveur (req-100#ac2).

## Hypothèses

- Le mode question du viewer suit la finalité du PRD ; son accès aux conversations et le cycle de vie des espaces restent à décider [hypothèse].

## Questions ouvertes

- **q1** · 2026-11-01 · open · Le viewer peut-il lire toutes les conversations de l'espace et poser des questions dans une conversation dédiée sans écriture, et comment la suppression ou la désactivation d'un espace conserve-t-elle les travaux existants ? (prd#q25)
  - Posée par : exécution headless
  - Responsable : PM
  - Bloquante : oui
