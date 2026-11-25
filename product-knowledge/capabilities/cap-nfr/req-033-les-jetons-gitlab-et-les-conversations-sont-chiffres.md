---
id: req-033
type: requirement
title: Les jetons GitLab et les conversations sont chiffrés en base
status: active
template_version: 1
kind: non-functional
provenance: null
slice: null
opportunities: []
features: [ftr-015]
replaces: null
adrs: [adr-019]
---

# req-033 · Les jetons GitLab et les conversations sont chiffrés en base

## Requirement

Le système doit chiffrer en base les jetons GitLab des espaces et le contenu des messages des conversations.

## Catégorie

sécurité

## Seuil

100 % des jetons GitLab et des contenus de messages sont chiffrés en AES-256-GCM, chacun avec la version de sa clé ; 0 de ces champs n'est lisible en clair `[document]` (`ck:7-securite#7-2-cryptographie/chiffrement-symetrique-aes-gcm-256-obligatoire@1fa9067`).

## Vérification

Inspection automatisée de la base de recette après un parcours complet : chaque champ concerné est un chiffré qui porte une version de clé et ne contient aucune valeur connue du parcours ; le développeur produit le rapport à chaque version.

## Décisions

- **d1** · 2026-11-01 · Correction en place de la liste `adrs` : adr-019 conservée, les ADR cités étant remplacés par les ADR consolidés (architecture#d65). Aucun critère d'acceptation ne change.
  - Raison : Les ADR cités sont passés superseded ; la liste pointe vers ceux qui portent la règle.
  - Décidé par : Architect (mandat du product owner d'agf-studio)
