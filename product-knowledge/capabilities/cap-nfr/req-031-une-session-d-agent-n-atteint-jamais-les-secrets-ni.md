---
id: req-031
type: requirement
title: Une session d'agent n'atteint jamais les secrets ni les fichiers d'une autre session
status: active
template_version: 1
kind: non-functional
provenance: null
slice: null
opportunities: []
features: [ftr-015]
replaces: null
adrs: [adr-024, adr-022]
---

# req-031 · Une session d'agent n'atteint jamais les secrets ni les fichiers d'une autre session

## Requirement

Le système doit empêcher toute session d'agent de lire le jeton, l'environnement ou les fichiers d'une autre session, la clé de chiffrement du back end et les jetons GitLab des espaces.

## Catégorie

sécurité

## Seuil

0 tentative réussie sur un jeu de tentatives scriptées lancées depuis le shell d'une session : lire l'environnement d'une autre session, lister ou lire un autre worktree, lire la clé de chiffrement, lire un jeton GitLab, joindre MongoDB. Une seule tentative réussie fait échouer l'exigence `[document]` (`ck:7-securite#7-1-architecture-reseau/principe-du-moindre-privilege@49c6674`).

## Vérification

Test d'isolation automatisé, lancé à chaque nouvelle version de l'image de session, sur un environnement de recette avec deux sessions de deux utilisateurs ouvertes en même temps ; le développeur produit le rapport du test.

## Décisions

- **d1** · 2026-11-01 · Correction en place de la liste `adrs` : adr-024, adr-022 conservée, les ADR cités étant remplacés par les ADR consolidés (architecture#d65). Aucun critère d'acceptation ne change.
  - Raison : Les ADR cités sont passés superseded ; la liste pointe vers ceux qui portent la règle.
  - Décidé par : Architect (mandat du product owner d'agf-studio)
