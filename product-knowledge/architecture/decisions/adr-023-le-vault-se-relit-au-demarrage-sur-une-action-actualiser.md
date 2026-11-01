---
id: adr-023
type: adr
title: "Le vault se relit au démarrage, sur une action « actualiser » et périodiquement sur le HEAD ; aucun webhook"
status: superseded
template_version: 1
kind: decision
supersedes: adr-011
---

# adr-023 · Le vault se relit au démarrage, sur une action « actualiser » et périodiquement sur le HEAD ; aucun webhook

## Porte sur

cap-administration, cap-consultation

## Empêche

Un cache qui sert un vault périmé sans moyen de le renouveler, ou un point d'entrée entrant à protéger.

## Règle

Le back end lit le HEAD du vault au démarrage, à chaque action « actualiser » de l'utilisateur et à intervalle fixe ; un HEAD différent vide le cache (adr-014) ; le back end n'expose aucun webhook et aucune route sans l'action de l'utilisateur ; l'intervalle est une valeur de configuration.

## Pourquoi

Proposition du coordinateur à partir du rapport d'analyse 03, sur la décision 5 du cadrage ; à confirmer par le product owner. Écarté : le webhook signé et la relève à 15 minutes du code hérité, qui servaient la synchronisation en 30 secondes d'une chaîne de preuve (bmad-ihm:backend/src/main/java/tech/bank/bmadihm/application/sync/GitPollingScheduler.java). Remplace adr-011.

## Depuis

2026-10-20

## Décidé par

exécution headless
