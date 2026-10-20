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
adrs: [adr-048, adr-049]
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
