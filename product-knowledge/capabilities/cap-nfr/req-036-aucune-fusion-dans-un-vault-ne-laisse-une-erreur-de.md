---
id: req-036
type: requirement
title: Aucune fusion dans un vault ne laisse une erreur de check.py
status: active
template_version: 3
kind: non-functional
provenance: null
opportunities: []
features: []
replaces: null
adrs: [adr-084, adr-086]
---

# req-036 · Aucune fusion dans un vault ne laisse une erreur de check.py

## Requirement

Le système ne doit fusionner dans la branche principale d'un vault qu'un résultat où le contrôle de cohérence d'agf-method (`check.py`) ne trouve aucune erreur.

## Catégorie

conformité

## Seuil

0 fusion dans la branche principale d'un vault dont le résultat a une erreur de `check.py`, identifiants en double compris.

## Vérification

Test automatisé en recette : deux conversations du même espace créent chacune un artefact du même type, puis valident l'une après l'autre ; la seconde fusion doit être bloquée tant que l'ID en double n'est pas corrigé ; le développeur le lance à chaque version.

## Décisions

- **d1** · 2026-11-01 · Correction en place de la liste `adrs` : adr-084, adr-086 devient adr-084, adr-086, les ADR cités étant remplacés par les ADR consolidés (architecture#d65). Aucun critère d'acceptation ne change.
  - Raison : Les ADR cités sont passés superseded ; la liste pointe vers ceux qui portent la règle.
  - Décidé par : Architect (mandat du product owner d'agf-studio)
