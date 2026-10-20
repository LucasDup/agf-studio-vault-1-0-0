---
id: req-035
type: requirement
title: Toutes les connexions sont chiffrées en TLS avec vérification du certificat
status: active
template_version: 3
kind: non-functional
provenance: null
opportunities: []
features: []
replaces: null
adrs: [adr-038, adr-046]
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
