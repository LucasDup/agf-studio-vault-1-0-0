---
id: adr-029
type: adr
title: "Aucune demande de modification n'est tenue par le produit, ni en base ni dans git"
status: superseded
template_version: 1
kind: decision
supersedes: adr-008
---

# adr-029 · Aucune demande de modification n'est tenue par le produit, ni en base ni dans git

## Porte sur

all

## Empêche

Un objet de demande de modification natif qui exige une table que le produit n'a plus.

## Règle

Le produit ne crée, ne tient ni ne projette aucune demande de modification ; aucun code de application/change n'est repris.

## Pourquoi

Décision 3 du cadrage [déclaré] : les demandes de modification ne sont plus la direction du produit ; revue 08r, constat 3 (adr-008 contredit adr-014 et adr-017) ; décision de la demande de coordination, à confirmer par le product owner. Remplace adr-008.

## Depuis

2026-10-20

## Décidé par

exécution headless
