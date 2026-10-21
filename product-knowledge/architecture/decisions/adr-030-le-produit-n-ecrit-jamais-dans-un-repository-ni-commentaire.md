---
id: adr-030
type: adr
title: "Le produit n'écrit jamais dans un repository, ni commentaire ni fichier, et ne demande aucune permission d'écriture au fournisseur git"
status: superseded
template_version: 1
kind: decision
supersedes: adr-006
---

# adr-030 · Le produit n'écrit jamais dans un repository, ni commentaire ni fichier, et ne demande aucune permission d'écriture au fournisseur git

## Porte sur

all

## Empêche

Un glissement vers l'écriture dans le repository du vault ou du code, ou une permission d'écriture réclamée à GitHub.

## Règle

Aucun adapter n'appelle un endpoint qui écrit un contenu, une référence, un commit ou un commentaire ; JGit ne sert qu'en lecture ; le produit ne demande aucune permission d'écriture (Contents: Write) à un fournisseur git ; le test qui garde l'écriture reste en CI et se resserre à cette règle.

## Pourquoi

Décision 3 du cadrage [déclaré] et PRD (périmètre : vue en lecture) ; revue 08r, constat 3 (adr-006 autorise un commentaire de commit, ce que Conventions « Aucune mutation » contredit) ; décision de la demande de coordination, à confirmer par le product owner. Remplace adr-006.

## Depuis

2026-10-20

## Décidé par

exécution headless
