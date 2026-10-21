---
id: adr-036
type: adr
title: "Le contrat d'une feature s'écrit d'abord dans son dossier contracts/, puis est copié dans bmad-ihm:contracts/openapi.yaml par la première story ; chaque feature qui change des routes écrit son propre fichier"
status: superseded
template_version: 1
kind: decision
supersedes: adr-026
---

# adr-036 · Le contrat d'une feature s'écrit d'abord dans son dossier contracts/, puis est copié dans bmad-ihm:contracts/openapi.yaml par la première story ; chaque feature qui change des routes écrit son propre fichier

## Porte sur

all

## Empêche

Un fichier OpenAPI du code qui n'existe pas quand la feature est spécifiée, ou une feature qui change une route sans écrire le changement.

## Règle

Le fichier de contrat d'une feature, un par contrat dans le dossier contracts/ de la feature, est la source tant que le fichier du code n'existe pas ; la première story le copie dans bmad-ihm:contracts/openapi.yaml (chemin prévu [hypothèse]), qui devient alors la référence du contrat, comme adr-026 le dit ; une feature qui change ensuite des routes écrit ses propres fichiers, avec les seules sections changées, et le code reste la référence.

## Pourquoi

Proposition du coordinateur (brief 09d) [déclaré] ; à confirmer par le product owner. Le skill veut un fichier par contrat dans contracts/ de la feature et le code pour référence, alors qu'adr-026 fixait un seul fichier du code écrit avant les controllers : cette règle concilie les deux sans écrire le contrat deux fois comme référence. Remplace adr-026.

## Depuis

2026-10-20

## Décidé par

exécution headless
