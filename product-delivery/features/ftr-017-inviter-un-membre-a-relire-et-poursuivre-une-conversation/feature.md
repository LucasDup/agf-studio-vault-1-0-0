---
id: ftr-017
type: feature
title: Inviter un membre à relire et poursuivre une conversation
status: draft
template_version: 8
slice: null
budget_days: null
opportunity: null
outcomes: []
depends_on: [ftr-001, ftr-014]
---

# ftr-017 · Inviter un membre à relire et poursuivre une conversation

## Pourquoi

req-052 décrit les invitations de la tranche partagée sans feature responsable [document].

## Résultat attendu

Un utilisateur invite un membre habilité dans sa conversation et distingue l'identité qui approuve.

## Solution

**Dans le périmètre**

- Invitation d'un membre de l'espace, lecture des messages antérieurs et participation.
- Approbation sous l'identité de la personne qui approuve.

**Exclu**

- La définition des habilitations de l'espace, portée par ftr-001.

**Contraintes et pièges**

- Les droits de l'espace et les décisions d'architecture en vigueur s'appliquent.
- Les seuils des requirements cités ne sont pas remplacés par le seul succès des tests unitaires.

## Évolutions d'interface

Les interfaces concernées seront précisées par l'Architect avant le découpage ; aucune compatibilité n'est supposée acquise.

## Terminé quand

1. L'invité autorisé retrouve tout l'historique et peut participer (req-052#ac1).
2. Une personne extérieure à l'espace ne peut être invitée ni entrer par accès direct (req-052#ac2).
3. L'approbation de l'invité porte son identité dans l'historique (req-052#ac3).

## Questions ouvertes

- **q1** · 2026-11-01 · open · Comment les invitations appliquent-elles les deux rôles de prd#d51, la révocation d'accès et l'approbation concurrente sans contredire l'identité de la conversation d'adr-024 ?
  - Posée par : exécution headless
  - Responsable : PM et Architect
  - Bloquante : oui
