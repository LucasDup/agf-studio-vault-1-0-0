---
id: adr-049
type: adr
title: "Avant chaque fusion, la branche principale est ramenée dans la conversation et check.py doit passer, IDs en double compris"
status: superseded
template_version: 1
kind: decision
supersedes: null
---

# adr-049 · Avant chaque fusion, la branche principale est ramenée dans la conversation et check.py doit passer, IDs en double compris

## Porte sur

cap-super-agent

## Empêche

Deux conversations du même espace qui créent chacune le même ID dans leur worktree et que git fusionne sans conflit.

## Règle

Au clic sur « OK », le back end ramène d'abord la branche principale du clone dans la branche de la conversation, puis lance check.py d'agf-method sur le résultat ; un ID en double ou toute autre erreur bloque la fusion, est dit à l'utilisateur dans la conversation, et l'agent corrige (par exemple en renumérotant) avant un nouveau « OK ».

## Pourquoi

Revue de l'architecture du 2026-10-20, constat critique de la lecture critique : les scripts d'agf-method numérotent un nouvel artefact à partir du plus grand ID présent dans le dossier [observé] (agf-method/scripts/vault.py), donc deux worktrees obtiennent le même numéro ; les fichiers ayant des noms différents, git ne voit aucun conflit. Complète adr-048.

## Depuis

2026-10-20

## Décidé par

Architect, avec le product owner d'agf-studio
