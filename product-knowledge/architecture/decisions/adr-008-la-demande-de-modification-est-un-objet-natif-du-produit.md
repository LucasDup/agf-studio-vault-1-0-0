---
id: adr-008
type: adr
title: "La demande de modification est un objet natif du produit, sans aucune écriture Git"
status: superseded
template_version: 1
kind: decision
supersedes: adr-007
---

# adr-008 · La demande de modification est un objet natif du produit, sans aucune écriture Git

## Porte sur

cap-demandes-modification, cap-validation

## Empêche

Une demande de modification qui écrit dans le dépôt source, ou un second modèle de validation parallèle à celui des artefacts.

## Règle

La demande de modification (change_proposal) vit en base avec un lien vers l'artefact parent ; elle est projetée dans artifact_index avec source_type = native pour suivre le même parcours de validation que les artefacts Git ; ses transitions avec le parent sont un effet de bord synchrone du service d'approbation, dans une seule transaction ; aucun code de application/change n'appelle un adapter Git d'écriture.

## Pourquoi

Arbitrage du sponsor du 2026-09-20 [document] (bmad-ihm:_bmad-output/planning-artifacts/sprint-change-proposal-2026-09-20.md) : FR13 l'emporte sur la génération d'une Pull Request ; aucun code n'existait encore pour ce flux. La projection avec discriminant source_type était une recommandation à confirmer (section 2.4) ; [observé] elle est livrée (bmad-ihm:db/migration/V000000000028__add_source_type_to_artifact_index.sql, bmad-ihm:backend/src/main/java/tech/bank/bmadihm/application/change/ChangeProposalService.java), sa confirmation n'est pas documentée (architecture#q9).

## Depuis

2026-10-20

## Décidé par

exécution headless
