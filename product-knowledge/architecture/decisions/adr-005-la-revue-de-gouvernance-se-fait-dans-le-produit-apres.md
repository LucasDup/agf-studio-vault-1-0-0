---
id: adr-005
type: adr
title: "La revue de gouvernance se fait dans le produit après merge ; le miroir Git est un commentaire de commit"
status: superseded
template_version: 1
kind: decision
supersedes: adr-004
---

# adr-005 · La revue de gouvernance se fait dans le produit après merge ; le miroir Git est un commentaire de commit

## Porte sur

cap-validation, cap-consultation, cap-journal-preuve

## Empêche

Deux chemins de revue (sur Pull Request et sur commit) qui imposeraient deux récits de conformité, ou un statut affiché effacé par la réindexation.

## Règle

La Pull Request porte la revue technique, opérée par les développeurs ; la revue de gouvernance a lieu dans le produit sur l'artefact indexé depuis la branche par défaut, et sa décision fait foi dans le journal ; le miroir côté fournisseur est un commentaire sur le commit indexé (artifact_index.commit_sha), trace lisible et jamais point de contrôle ; un rejet pose un status_override sur artifact_index, que la réindexation n'écrase pas et que lève tout changement du frontmatter dans le dépôt.

## Pourquoi

Arbitrage du sponsor du 2026-08-07 [document] (bmad-ihm:_bmad-output/planning-artifacts/sprint-change-proposal-2026-08-07.md) : l'indexation ne lit que la branche par défaut, aucune Pull Request ouverte n'est visible pendant la relecture. Écartés : indexer les branches de Pull Request (dimension branche dans artifact_index, effort et risque élevés), un hybride à deux chemins (deux récits de conformité), le retour en arrière sur les stories livrées. Coût accepté : plus de sémantique native d'approbation chez le fournisseur. [observé] bmad-ihm:backend/src/main/java/tech/bank/bmadihm/application/artifact/ApprovalService.java, bmad-ihm:backend/src/main/java/tech/bank/bmadihm/application/artifact/RejectionService.java, bmad-ihm:db/migration/V000000000014__add_status_override_to_artifact_index.sql.

## Depuis

2026-10-20

## Décidé par

exécution headless
