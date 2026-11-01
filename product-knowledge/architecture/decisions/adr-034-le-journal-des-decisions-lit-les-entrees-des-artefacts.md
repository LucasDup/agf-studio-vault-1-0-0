---
id: adr-034
type: adr
title: "Le journal des décisions lit les entrées des artefacts et de product-delivery/history/, trié par la date de l'entrée"
status: superseded
template_version: 1
kind: decision
supersedes: adr-020
---

# adr-034 · Le journal des décisions lit les entrées des artefacts et de product-delivery/history/, trié par la date de l'entrée

## Porte sur

cap-historique

## Empêche

Un journal trié par une date que le requirement ne donne pas, ou qui lit plus de sources que lui.

## Règle

Les sources sont les entrées restées dans les artefacts et les fichiers de product-delivery/history/ (req-026) ; les adr de l'architecture sont une extension [hypothèse] à confirmer ; la date affichée et triée est la date écrite dans l'entrée ; la date du commit git qui a ajouté le bloc à l'historique est une colonne en plus quand elle est connue ; une entrée est identifiée par (fichier, origine, raison, position), jamais par son seul ID ; la lecture est provisoire tant que la méthode n'expose ni les entrées ni la date d'un déplacement (adr-018).

## Pourquoi

Revue 08r, constat 9 : adr-020 triait par la date du commit, req-026#ac1 et ac2 par la date de l'entrée ; décision de la demande de coordination, à confirmer par le product owner. Remplace adr-020.

## Depuis

2026-10-20

## Décidé par

exécution headless
