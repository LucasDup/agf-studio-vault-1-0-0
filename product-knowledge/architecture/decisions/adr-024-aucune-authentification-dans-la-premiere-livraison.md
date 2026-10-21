---
id: adr-024
type: adr
title: "Aucune authentification dans la première livraison : usage local ou d'une seule équipe"
status: superseded
template_version: 1
kind: decision
supersedes: adr-010
---

# adr-024 · Aucune authentification dans la première livraison : usage local ou d'une seule équipe

## Porte sur

cap-acces, cap-nfr

## Empêche

Une authentification locale de secours, ou un déploiement partagé mis en service sans décision d'accès.

## Règle

Le back end n'authentifie personne et ne garde ni session ni rôle ; il n'écoute que l'adresse locale par défaut ; un déploiement partagé exige d'abord une décision d'architecture sur l'accès (architecture#q17).

## Pourquoi

Proposition du coordinateur à partir du rapport d'analyse 03, sur la décision 5 du cadrage ; à confirmer par le product owner. Écarté : garder Ping Identity et les quatre rôles, dont le back end hérité ne démarre pas sans variables d'annuaire (rapport 03 partie A4). Remplace adr-010. La contrainte ck:7-securite#7-6-oidc-oauth2 régit l'OIDC quand il y en a un ; sans authentification elle ne s'applique pas encore.

## Depuis

2026-10-20

## Décidé par

exécution headless
