---
id: adr-017
type: adr
title: "Aucune séparation des tâches ni approbation : le produit ne décide d'aucun état d'un artefact"
status: superseded
template_version: 1
kind: decision
supersedes: adr-009
---

# adr-017 · Aucune séparation des tâches ni approbation : le produit ne décide d'aucun état d'un artefact

## Porte sur

all

## Empêche

Un contrôle de séparation des tâches ou un état d'approbation propre au produit, qui contredirait le statut écrit dans le vault.

## Règle

Le produit n'approuve, ne rejette et ne contrôle aucun acteur ; il affiche les statuts écrits dans les artefacts et ne les change pas.

## Pourquoi

Décision 3 du cadrage [déclaré] : la validation à quatre yeux n'est plus la direction du produit ; proposition du coordinateur à partir du rapport d'analyse 03, sur la décision 5 du cadrage ; à confirmer par le product owner. Remplace adr-009.

## Depuis

2026-10-20

## Décidé par

exécution headless
