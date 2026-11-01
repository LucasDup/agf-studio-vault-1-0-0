---
id: ftr-016
type: feature
title: Parcourir le graphe global du vault
status: draft
template_version: 7
slice: null
kpis: []
depends_on: [ftr-003]
---

# ftr-016 · Parcourir le graphe global du vault

## Pourquoi

opp-015 et le PRD demandent une vue globale des liens, absente de la liste des features [document].

## Résultat attendu

Un membre parcourt tout le vault depuis ses liens sans perdre les artefacts isolés.

## Périmètre

**Dans le périmètre**

- Vue de tous les artefacts et liens du vault courant.
- Ouverture d'un artefact depuis son point et signalement des références absentes.

**Hors périmètre**

- Le code graph, distinct du graphe des artefacts.

**Contraintes**

- Les droits de l'espace et les décisions d'architecture en vigueur s'appliquent.
- Les seuils des requirements cités ne sont pas remplacés par le seul succès des tests unitaires.

## Évolutions d'interface

Les interfaces concernées seront précisées par l'Architect avant le découpage ; aucune compatibilité n'est supposée acquise.

## Terminé quand

1. Le graphe correspond aux artefacts et liens du vault, sans dupliquer une paire (req-023#ac1, req-023#ac5).
2. Les artefacts isolés, les liens absents et le vault vide sont représentés explicitement (req-023#ac2, req-023#ac4, req-023#ac6).
3. Choisir un point ouvre son artefact (req-023#ac3).

## Questions ouvertes

- **q1** · 2026-11-01 · open · Quel contrat de lecture et quels états d'écran réalisent la vue globale sans charger une seconde fois les mêmes données de la méthode ?
  - Posée par : exécution headless
  - Responsable : Architect et UX Designer
  - Bloquante : oui
