---
id: adr-009
type: adr
title: "La séparation des tâches est un gate applicatif exécuté avant tout appel sortant"
status: superseded
template_version: 1
kind: decision
supersedes: null
---

# adr-009 · La séparation des tâches est un gate applicatif exécuté avant tout appel sortant

## Porte sur

cap-validation, cap-demandes-modification

## Empêche

Une auto-approbation qui laisse une trace chez le fournisseur Git ou dans le stockage avant d'être refusée, ou un contrôle réduit à l'interface.

## Règle

Avant tout appel sortant, le service compare l'acteur à l'auteur du commit de l'artefact (au créateur pour une demande de modification native) ; une auto-approbation est refusée et la tentative refusée est inscrite dans le journal ; ce contrôle reste côté serveur et est gardé par le test E2E bloquant en CI.

## Pourquoi

Décision du 2026-05-10 [document] (bmad-ihm:_bmad-output/planning-artifacts/architecture.md, Architecture Decision A, premier scénario d'acceptation réglementaire), ramenée de deux couches (protection de branche du fournisseur et BFF) à une seule par l'arbitrage du sponsor du 2026-08-07 [document] (bmad-ihm:_bmad-output/planning-artifacts/sprint-change-proposal-2026-08-07.md) : la revue de gouvernance ayant lieu après merge, la protection de branche ne garde plus la décision. Contrôles compensatoires retenus : gate avant tout appel réseau et test E2E bloquant. [observé] bmad-ihm:backend/src/main/java/tech/bank/bmadihm/application/artifact/ApprovalService.java, bmad-ihm:.gitlab-ci.yml (job e2e:playwright, allow_failure false).

## Depuis

2026-10-20

## Décidé par

exécution headless
