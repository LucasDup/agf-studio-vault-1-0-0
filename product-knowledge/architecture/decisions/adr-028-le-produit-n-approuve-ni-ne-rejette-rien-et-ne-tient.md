---
id: adr-028
type: adr
title: "Le produit n'approuve ni ne rejette rien et ne tient aucune revue de gouvernance ni statut de rejet"
status: superseded
template_version: 1
kind: decision
supersedes: adr-005
---

# adr-028 · Le produit n'approuve ni ne rejette rien et ne tient aucune revue de gouvernance ni statut de rejet

## Porte sur

all

## Empêche

Une revue de gouvernance ou un statut propre au produit qui contredit le statut écrit dans l'artefact.

## Règle

Le produit ne tient ni revue de gouvernance, ni statut de rejet (status_override), ni miroir de commentaire de commit ; il n'écrit aucun état d'artefact ; la règle d'adr-017 s'applique à ces cas.

## Pourquoi

Décision 3 du cadrage [déclaré] (2026-10-20) : la validation à quatre yeux n'est plus la direction du produit ; revue 08r, constat 3 (adr-005 contredit adr-017) ; décision de la demande de coordination, à confirmer par le product owner. Remplace adr-005.

## Depuis

2026-10-20

## Décidé par

exécution headless
