---
id: adr-006
type: adr
title: "Le produit n'écrit dans le dépôt Git source que par un commentaire de commit"
status: superseded
template_version: 1
kind: decision
supersedes: null
---

# adr-006 · Le produit n'écrit dans le dépôt Git source que par un commentaire de commit

## Porte sur

all

## Empêche

Un glissement de la permission d'écriture accordée au produit vers l'écriture de fichiers, de branches ou de commits dans le dépôt source.

## Règle

Les adapters Git n'appellent aucun endpoint d'écriture de contenu, de référence ou de commit ; le seul appel d'écriture est la publication d'un commentaire sur un commit ; tout élargissement passe par une nouvelle décision et par la modification du test qui le garde.

## Pourquoi

Arbitrages du sponsor du 2026-08-07 et du 2026-09-20 [document] (bmad-ihm:_bmad-output/planning-artifacts/sprint-change-proposal-2026-08-07.md et sprint-change-proposal-2026-09-20.md) : la permission Contents: Write de la GitHub App est acceptée parce que GitHub n'offre pas de permission dédiée au commentaire de commit, avec pour contrepartie obligatoire un test qui verrouille cet usage ; le principe de lecture seule du dépôt (FR13) l'emporte pour le reste. [observé] bmad-ihm:backend/src/test/java/tech/bank/bmadihm/architecture/GitWriteScopeRestrictionTest.java.

## Depuis

2026-10-20

## Décidé par

exécution headless
