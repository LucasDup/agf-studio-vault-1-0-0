---
id: adr-026
type: adr
title: "Le contrat HTTP est un fichier OpenAPI du repository bmad-ihm, écrit avant les controllers et le client du front"
status: superseded
template_version: 1
kind: decision
supersedes: null
---

# adr-026 · Le contrat HTTP est un fichier OpenAPI du repository bmad-ihm, écrit avant les controllers et le client du front

## Porte sur

all

## Empêche

Un back end et un front construits séparément qui lisent deux formes différentes pour le diff, les graphes, l'historique ou le journal des décisions.

## Règle

Le contrat de l'API est le fichier bmad-ihm:contracts/openapi.yaml (chemin prévu, il n'existe pas encore [hypothèse]) ; il est écrit et relu avant les controllers et avant le client du front, et une route absente du fichier n'est pas construite ; il fixe pour chaque route le nom, les paramètres, la forme de la réponse et la forme de l'erreur, dont le diff (des segments de genre added, removed ou kept avec leur texte), le graphe (des nœuds avec clé, type, statut et titre, des liens avec source, cible et champ), l'historique (des commits avec identifiant, date, auteur et objet) et le journal des décisions (des entrées avec artefact d'origine, genre, ID, date, état ou raison, texte, rôle et décision remplacée) ; le fichier est le seul endroit où la forme se lit.

## Pourquoi

Revue 08r, constat 1 (aucun requirement ne fixe une forme JSON ; le code hérité n'a pas de fichier OpenAPI, bmad-ihm:backend/pom.xml) ; décision de la demande de coordination, à confirmer par le product owner. Écarté : laisser le code des controllers faire le contrat, que check.py ne lit pas. La contrainte ck:2-architecture#2-3-conception-d-api-rest@a02aa42 demande une documentation OpenAPI.

## Depuis

2026-10-20

## Décidé par

exécution headless
