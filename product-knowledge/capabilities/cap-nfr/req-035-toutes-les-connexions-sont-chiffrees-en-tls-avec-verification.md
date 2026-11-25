---
id: req-035
type: requirement
title: Toutes les connexions sont chiffrées en TLS avec vérification du certificat
status: active
template_version: 1
kind: non-functional
provenance: null
slice: null
opportunities: []
features: [ftr-018]
replaces: null
adrs: [adr-018, adr-024]
---

# req-035 · Toutes les connexions sont chiffrées en TLS avec vérification du certificat

## Requirement

Le système doit chiffrer en TLS toutes ses connexions, internes comprises, avec vérification du certificat.

## Catégorie

sécurité

## Seuil

100 % des connexions (navigateur, MongoDB, GitLab, GitHub, conteneurs de session) passent en TLS ; 0 connexion n'aboutit avec un certificat invalide ; 0 désactivation de la vérification, y compris en local `[document]` (`ck:7-securite#7-1-architecture-reseau/chiffrement-en-transit-obligatoire@0d3448b`).

## Vérification

Revue de la configuration à chaque version, et test qui présente un certificat invalide à chaque connexion et vérifie qu'elle est refusée ; le développeur produit le rapport.

## Décisions

- **d1** · 2026-11-01 · Correction en place de la liste `adrs` : adr-018, adr-024 conservée, les ADR cités étant remplacés par les ADR consolidés (architecture#d65). Aucun critère d'acceptation ne change.
  - Raison : Les ADR cités sont passés superseded ; la liste pointe vers ceux qui portent la règle.
  - Décidé par : Architect (mandat du product owner d'agf-studio)
