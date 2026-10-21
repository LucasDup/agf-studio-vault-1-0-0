---
id: adr-004
type: adr
title: "La Pull Request Git porte l'approbation primaire de l'artefact"
status: superseded
template_version: 1
kind: decision
supersedes: null
---

# adr-004 · La Pull Request Git porte l'approbation primaire de l'artefact

## Porte sur

cap-validation, cap-consultation

## Empêche

Un second workflow d'approbation, dupliqué dans le produit, qui diverge de celui du fournisseur Git.

## Règle

L'approbation d'un artefact est une review de la Pull Request qui le porte, postée par le BFF via l'API du fournisseur ; la protection de branche et les propriétaires de code gardent la séparation des tâches.

## Pourquoi

Choix du 2026-05-10 [document] (bmad-ihm:_bmad-output/planning-artifacts/architecture.md, Architecture Decision A, version d'origine rapportée par bmad-ihm:_bmad-output/planning-artifacts/sprint-change-proposal-2026-08-07.md, section 1) : ne pas dupliquer le workflow d'approbation. Remplacée par adr-005 le 2026-08-07 : l'indexation ne lit que la branche par défaut, donc aucune Pull Request ouverte n'est visible quand l'artefact est relu.

## Depuis

2026-10-20

## Décidé par

exécution headless
