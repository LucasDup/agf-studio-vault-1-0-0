---
id: adr-004
type: adr
title: "Exception : l'export comptable lit la table des factures"
status: accepted
template_version: 1
kind: exception
supersedes: null
---

# adr-004 · Exception : l'export comptable lit la table des factures

## Porte sur

`cap-export-comptable`

## Empêche

Un blocage de l'export comptable le temps de créer le port de lecture de `cap-facturation`.

## Règle

L'export peut lire directement la vue `factures_export`, et aucune autre table de `cap-facturation`.

## Pourquoi

Le port de lecture n'existe pas encore ; alternative écartée : dupliquer les factures dans le module d'export.

## Depuis

2026-03-03

## Décidé par

architecte

## Portée de l'exception

`adr-001`, lecture seule de la vue `factures_export` par `cap-export-comptable`.

## Risque et parades

Un changement de la vue casse l'export sans alerte ; la vue est versionnée dans `factura-api:src/modules/facturation/db/` et couverte par un test de contrat.

## À revoir avant le

2026-12-31
