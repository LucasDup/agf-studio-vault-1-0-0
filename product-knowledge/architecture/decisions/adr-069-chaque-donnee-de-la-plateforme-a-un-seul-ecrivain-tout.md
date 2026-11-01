---
id: adr-069
type: adr
title: "Chaque donnée de la plateforme a un seul écrivain ; tout membre de l'espace choisit les repositories liés"
status: superseded
template_version: 1
kind: decision
supersedes: adr-050
---

# adr-069 · Chaque donnée de la plateforme a un seul écrivain ; tout membre de l'espace choisit les repositories liés

## Porte sur

cap-administration, cap-super-agent, cap-mesure-usage

## Empêche

Deux composants qui écrivent la même conversation ou la même liste de repositories liés, ou un pseudonyme qui ne permet pas de compter des personnes distinctes.

## Règle

Seul le service de conversation écrit l'agrégat conversation ; UsageEventPort n'écrit que des événements d'usage, qui portent le pseudonyme et le rôle de l'utilisateur ; le pseudonyme est un HMAC, à clé secrète, de l'identifiant GitHub, stable d'une session à l'autre ; la liste des repositories liés de l'agrégat espace fait foi pour les clones et les jetons, et la déclaration des repositories du vault (config.toml) n'est que le catalogue dans lequel un membre de l'espace choisit (req-044, prd#d29) ; l'espace se désigne dans l'API par son trigramme, vérifié contre MongoDB, ce qui remplace la clé {vault} lue dans la configuration.

## Pourquoi

Reprend adr-050 mot pour mot, sauf l'écrivain du choix des repositories liés : le product owner d'agf-studio a décidé le 2026-10-22 que tout membre de l'espace les choisit, un seul droit par espace au MVP [déclaré] (prd#d29, req-044, ftr-001#d4). Les raisons d'adr-050 restent : deux propriétaires des conversations ou des repositories liés divergeraient, et kpi-001 compte des personnes distinctes par semaine. Remplace adr-050.

## Depuis

2026-10-22

## Décidé par

Architect, avec le product owner d'agf-studio
