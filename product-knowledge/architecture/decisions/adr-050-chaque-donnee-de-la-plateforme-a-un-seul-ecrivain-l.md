---
id: adr-050
type: adr
title: "Chaque donnée de la plateforme a un seul écrivain ; l'espace se désigne par son trigramme ; le pseudonyme est stable et secret"
status: superseded
template_version: 1
kind: decision
supersedes: null
---

# adr-050 · Chaque donnée de la plateforme a un seul écrivain ; l'espace se désigne par son trigramme ; le pseudonyme est stable et secret

## Porte sur

cap-administration, cap-super-agent, cap-mesure-usage

## Empêche

Deux composants qui écrivent la même conversation ou la même liste de repositories liés, ou un pseudonyme qui ne permet pas de compter des personnes distinctes.

## Règle

Seul le service de conversation écrit l'agrégat conversation ; UsageEventPort n'écrit que des événements d'usage, qui portent le pseudonyme et le rôle de l'utilisateur ; le pseudonyme est un HMAC, à clé secrète, de l'identifiant GitHub, stable d'une session à l'autre ; la liste des repositories liés de l'agrégat espace fait foi pour les clones et les jetons, et la déclaration des repositories du vault (config.toml) n'est que le catalogue dans lequel le tech lead choisit ; l'espace se désigne dans l'API par son trigramme, vérifié contre MongoDB, ce qui remplace la clé {vault} lue dans la configuration.

## Pourquoi

Revue de l'architecture du 2026-10-20 (lecture critique : deux propriétaires des conversations, deux propriétaires des repositories liés, clé {vault} contre MongoDB) ; décisions du product owner d'agf-studio [déclaré] : prd#d25, prd#d31, cap-administration#d3 ; kpi-001 compte des personnes distinctes par semaine. Complète adr-038.

## Depuis

2026-10-20

## Décidé par

Architect, avec le product owner d'agf-studio
