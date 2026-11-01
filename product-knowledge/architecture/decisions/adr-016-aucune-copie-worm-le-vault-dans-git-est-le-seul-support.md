---
id: adr-016
type: adr
title: "Aucune copie WORM : le vault dans git est le seul support durable"
status: superseded
template_version: 1
kind: decision
supersedes: adr-003
---

# adr-016 · Aucune copie WORM : le vault dans git est le seul support durable

## Porte sur

all

## Empêche

Un appel de stockage externe qui revient dans l'application et crée un second support à tenir en accord avec le vault.

## Règle

Aucun adapter ne copie de donnée vers un stockage S3 ou un autre WORM ; le port WormWriterPort et son adapter ne sont pas repris.

## Pourquoi

Décision 3 du cadrage [déclaré] ; proposition du coordinateur à partir du rapport d'analyse 03, sur la décision 5 du cadrage ; à confirmer par le product owner. Remplace adr-003.

## Depuis

2026-10-20

## Décidé par

exécution headless
