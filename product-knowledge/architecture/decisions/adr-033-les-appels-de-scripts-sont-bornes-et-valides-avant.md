---
id: adr-033
type: adr
title: "Les appels de scripts sont bornés et validés avant tout processus, et le back end n'écoute que 127.0.0.1"
status: superseded
template_version: 1
kind: decision
supersedes: null
---

# adr-033 · Les appels de scripts sont bornés et validés avant tout processus, et le back end n'écoute que 127.0.0.1

## Porte sur

cap-acces, cap-administration, cap-consultation, cap-navigation, cap-historique, cap-nfr

## Empêche

Un ID ou un nom de vault de l'URL qui devient une option ou un chemin d'une ligne de commande, un back end ouvert sur toutes les interfaces, ou des processus sans borne.

## Règle

Chaque {vault} et chaque {key} d'une route est validé avant qu'un processus ne démarre : le vault contre la liste configurée, la clé contre la forme d'ID de la méthode (<trigramme>-<nnn>) ou un nom de type de document vivant ; rien de ce que l'utilisateur fournit ne devient une option (--…) ; le back end fixe server.address=127.0.0.1 dans sa propre configuration dans la première livraison ; chaque appel de script a une limite de 10 secondes [hypothèse] (le chiffre de req-028#ac5) et un pool de processus borné ; Python 3.12 et uv 0.13 sont fixés pour l'hôte et l'image [hypothèse à vérifier dans l'image] ; cette décision complète adr-018 et adr-024 sans les remplacer.

## Pourquoi

Revue 08r, constats 7 et 12 ; décision de la demande de coordination, à confirmer par le product owner. uv 0.13.3 est celui de la machine de développement [observé], les scripts exigent Python 3.11 ou plus (agf-method/scripts/links.py) ; un démarrage à froid dans l'image n'est pas mesuré.

## Depuis

2026-10-20

## Décidé par

exécution headless
