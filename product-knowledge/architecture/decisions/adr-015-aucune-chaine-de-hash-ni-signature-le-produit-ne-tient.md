---
id: adr-015
type: adr
title: "Aucune chaîne de hash ni signature : le produit ne tient pas de journal signé"
status: superseded
template_version: 1
kind: decision
supersedes: adr-002
---

# adr-015 · Aucune chaîne de hash ni signature : le produit ne tient pas de journal signé

## Porte sur

all

## Empêche

Un composant de signature ou de chaînage qui revient dans le back end sans décision, et redonne une dépendance à Vault et à une base.

## Règle

Le back end ne calcule ni hash chaîné, ni signature, ni export forensique ; le code de bmad-ihm:backend/src/main/java/tech/bank/bmadihm/infrastructure/crypto/ et de application/eventlog/ n'est pas repris.

## Pourquoi

Décision 3 du cadrage [déclaré] : la chaîne de preuve de BMAD-IHM n'est plus la direction du produit ; proposition du coordinateur à partir du rapport d'analyse 03, sur la décision 5 du cadrage ; à confirmer par le product owner. Ce que l'historique git et les fichiers d'historique de la méthode donnent remplace la preuve (adr-020). Remplace adr-002.

## Depuis

2026-10-20

## Décidé par

exécution headless
