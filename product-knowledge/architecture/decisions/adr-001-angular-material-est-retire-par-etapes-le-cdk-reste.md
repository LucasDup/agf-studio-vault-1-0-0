---
id: adr-001
type: adr
title: "Angular Material est retiré par étapes, le CDK reste pour le comportement, et les composants visibles s'écrivent avec les classes du design system"
status: accepted
template_version: 1
kind: decision
supersedes: null
accepted_on: 2026-10-20
decided_by: "exécution headless"
review_before: null
---

# adr-001 · Angular Material est retiré par étapes, le CDK reste pour le comportement, et les composants visibles s'écrivent avec les classes du design system

## Porte sur

cap-consultation, cap-navigation, cap-historique

## Empêche

Deux systèmes de composants et de tokens dans le même front, ou un composant visible qui reprend l'ombre, le rayon ou l'icône de Material contre le design.

## Règle

Les composants visibles sont écrits à partir des classes du design system « Agentic Factory » ; l'Angular CDK reste pour le comportement (overlay, a11y, défilement, mise en page, portal) ; un fichier de tokens du design system s'ajoute et les noms Material 3 actuels deviennent une couche d'alias jusqu'au renommage des fichiers qui les consomment ; les icônes passent à un jeu de traits proche de Lucide ; les polices du design system sont servies par le front sous public/fonts/ avec leurs fichiers de licence ; Angular Material se retire écran par écran, chaque écran réécrit n'en dépend plus.

## Pourquoi

Option B du rapport d'analyse 07a, proposée par la coordination ; à confirmer par le product owner. Écartés : thémer Material (l'option A, une longue traîne : ombres, rayons de 28 px, formulaires) et se passer aussi du CDK (l'option C, accessibilité à réécrire). Les licences de Bricolage Grotesque et de Hanken Grotesk sont non vérifiées tant que les fichiers ne sont pas obtenus (architecture#q20). Exception au design system de l'entreprise : voir le PRD d6.
