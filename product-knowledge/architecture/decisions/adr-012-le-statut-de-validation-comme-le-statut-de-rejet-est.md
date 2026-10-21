---
id: adr-012
type: adr
title: "Le statut de validation, comme le statut de rejet, est une projection du produit, jamais écrite dans Git"
status: superseded
template_version: 1
kind: decision
supersedes: null
---

# adr-012 · Le statut de validation, comme le statut de rejet, est une projection du produit, jamais écrite dans Git

## Porte sur

cap-validation, cap-consultation

## Empêche

Deux affichages différents du même artefact, ou un statut applicatif écrit dans le dépôt source qui entrerait en conflit avec le frontmatter.

## Règle

Trois états restent distincts dans artifact_index : le statut du frontmatter (observé dans Git), status_override (posé par un rejet) et validation_status (validated si le seuil d'approbations des Code Owners est atteint sur le commit courant) ; les deux derniers ne sont jamais écrits dans le dépôt, validation_status revient à not_validated dès que le contenu change, et l'interface les affiche chacun à part (chip de statut, badge, filtre).

## Pourquoi

FR54 acceptée par le sponsor le 2026-09-07 [document] (rapportée par bmad-ihm:_bmad-output/planning-artifacts/sprint-change-proposal-2026-09-20.md, section 1) : un développeur ne peut pas savoir qu'une story a atteint le seuil de gouvernance avant d'y engager un agent. [observé] bmad-ihm:db/migration/V000000000022__add_validation_status_to_artifact_index.sql et bmad-ihm:backend/src/main/java/tech/bank/bmadihm/application/artifact/ValidationStatusService.java. Le statut de validation du glossaire du produit est ce signal.

## Depuis

2026-10-20

## Décidé par

exécution headless
