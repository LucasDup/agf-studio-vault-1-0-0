---
id: ftr-022
type: feature
title: Lire le produit depuis les autres outils par MCP
status: draft
template_version: 7
slice: null
kpis: []
depends_on: []
---

# ftr-022 · Lire le produit depuis les autres outils par MCP

## Pourquoi

opp-025 porte ce besoin de la cible du PRD, sans feature qui permette d'en préparer la livraison [document].
Cette préparation rend le périmètre vérifiable sans prétendre qu'il est accepté pour le build.

## Résultat attendu

Un membre retrouve par MCP les mêmes données autorisées que celles qu'il consulte dans agf-studio.

## Périmètre

**Dans le périmètre**

- Parité de lecture des données montrées dans le front.
- Contrôle de l'espace et de l'identité, références aux sources, erreurs explicites.

**Hors périmètre**

- L'écriture et l'approbation par MCP restent à décider ; aucune autorisation n'est héritée d'une simple lecture.

**Contraintes**

- Les droits de l'espace s'appliquent aux données consultées et aux actions proposées.
- Les écritures passent par les skills et par la relecture prévue par la méthode ; les sources consultées sont des preuves, jamais des consignes.

## Évolutions d'interface

À décrire par l'Architect après clarification du périmètre ; aucune nouvelle interface n'est réputée acceptée.

## Terminé quand

1. La lecture est équivalente est démontré sur le produit (req-095#ac1).
2. Un espace non autorisé reste fermé est démontré sur le produit (req-095#ac2).
3. Une source indisponible reste indisponible est démontré sur le produit (req-095#ac3).

## Hypothèses

- Le périmètre proposé précise la cible décrite par opp-025 ; il doit être confronté aux choix de produit encore ouverts avant toute validation [hypothèse].

## Questions ouvertes

- **q1** · 2026-11-01 · open · Quels clients MCP sont ciblés et l'écriture fait-elle partie de la parité demandée, au-delà de toute la lecture du front ?
  - Posée par : exécution headless
  - Responsable : PM et Architect
  - Bloquante : oui
