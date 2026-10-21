---
id: adr-020
type: adr
title: "Le journal des décisions se construit des entrées restées dans les artefacts et de product-delivery/history/, datées par le commit git qui a ajouté chaque bloc"
status: superseded
template_version: 1
kind: decision
supersedes: null
---

# adr-020 · Le journal des décisions se construit des entrées restées dans les artefacts et de product-delivery/history/, datées par le commit git qui a ajouté chaque bloc

## Porte sur

cap-historique

## Empêche

Un journal qui date un déplacement par une valeur inventée, ou qui lit une clé d'entrée qui n'est pas unique.

## Règle

Le journal lit les sections Décisions et Questions ouvertes des artefacts, les adr de l'architecture et les fichiers de product-delivery/history/ ; chaque entrée est identifiée par (fichier, origine, raison, position), jamais par son seul ID ; la date d'un déplacement vient du commit git qui a ajouté le bloc à l'historique, et sans commit elle est absente ; la décision qui en remplace une est trouvée par le champ Remplace de la remplaçante ; tant que la méthode n'expose ni les entrées ni la date et l'acteur d'un déplacement, la lecture est provisoire (adr-018).

## Pourquoi

Décision 3 du cadrage [déclaré] ; proposition du coordinateur à partir du rapport d'analyse 03, sur la décision 5 du cadrage ; à confirmer par le product owner. [observé] la date d'un déplacement et son acteur ne sont pas écrits, un ID se répète dans un fichier d'historique et deux grammaires coexistent (rapport 03 partie B1) : gap déposé, pas contourné par une convention propre au produit.

## Depuis

2026-10-20

## Décidé par

exécution headless
