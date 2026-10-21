---
id: adr-007
type: adr
title: "Une demande de modification crée une Pull Request Git avec un fichier change-proposal"
status: superseded
template_version: 1
kind: decision
supersedes: null
---

# adr-007 · Une demande de modification crée une Pull Request Git avec un fichier change-proposal

## Porte sur

cap-demandes-modification

## Empêche

Un suivi des demandes de modification hors du dépôt, qui obligerait à rester sur Jira.

## Règle

À la soumission d'une demande de modification, le BFF crée dans le dépôt source une Pull Request portant un fichier change-proposal avec son frontmatter ; les transitions entre l'artefact parent et la demande sont déduites des webhooks Git.

## Pourquoi

Choix du 2026-05-10 [document] (bmad-ihm:_bmad-output/planning-artifacts/architecture.md, section Project Context Analysis, préoccupation 6, et bmad-ihm:_bmad-output/planning-artifacts/sprint-change-proposal-2026-09-20.md, section 4.1, version d'origine de FR46 et FR50) : ajouter la gestion du changement pour permettre la sortie de Jira. Remplacée par adr-008 le 2026-09-20 : elle contredit l'interdiction d'écrire dans le dépôt (FR13).

## Depuis

2026-10-20

## Décidé par

exécution headless
