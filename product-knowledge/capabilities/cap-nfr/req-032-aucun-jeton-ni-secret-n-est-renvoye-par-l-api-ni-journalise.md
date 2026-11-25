---
id: req-032
type: requirement
title: Aucun jeton ni secret n'est renvoyé par l'API ni journalisé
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

# req-032 · Aucun jeton ni secret n'est renvoyé par l'API ni journalisé

## Requirement

Le système ne doit jamais renvoyer dans une réponse de l'API ni écrire dans un journal un jeton GitHub, un jeton GitLab, une clé ou un autre secret.

## Catégorie

sécurité

## Seuil

0 occurrence d'un jeton marqueur dans l'ensemble des réponses de l'API et des journaux du back end et des conversations, sur un parcours complet (connexion, ouverture d'un espace, saisie des jetons, conversation, fusion) `[document]` (`ck:7-securite#7-7-journalisation-securite/ce-qu-il-ne-faut-jamais-journaliser@32371ae`).

## Vérification

Jetons marqueurs injectés en recette, puis recherche automatisée de leur valeur dans les réponses enregistrées, les journaux et les conversations en base ; le développeur produit le rapport à chaque version.

## Décisions

- **d1** · 2026-11-01 · Correction en place de la liste `adrs` : adr-019 conservée, les ADR cités étant remplacés par les ADR consolidés (architecture#d65). Aucun critère d'acceptation ne change.
  - Raison : Les ADR cités sont passés superseded ; la liste pointe vers ceux qui portent la règle.
  - Décidé par : Architect (mandat du product owner d'agf-studio)
