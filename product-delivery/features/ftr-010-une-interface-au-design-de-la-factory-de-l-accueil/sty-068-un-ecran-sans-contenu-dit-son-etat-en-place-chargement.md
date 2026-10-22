---
id: sty-068
type: story
title: "Un écran sans contenu dit son état en place : chargement, artefact introuvable, adresse inconnue, lecture en échec"
status: draft
template_version: 4
requirements: [req-071]
depends_on: [sty-065, sty-066]
role: builder
repositories: [agf-studio-front]
---

# sty-068 · Un écran sans contenu dit son état en place : chargement, artefact introuvable, adresse inconnue, lecture en échec

## Description

Le product owner ne voit jamais une page blanche : un chargement montre des blocs aux dimensions du contenu, et un artefact introuvable, une adresse inconnue ou une lecture en échec montrent le même message d'état avec une sortie.

## Critères d'acceptation

- `req-071#ac1 « Le chargement montre une forme »`
- `req-071#ac2 « L'arrivée du contenu ne décale rien »`
- `req-071#ac3 « Un artefact introuvable »`
- `req-071#ac4 « Une adresse inconnue »`
- `req-071#ac5 « Un seul message d'état »`
- `req-071#ac6 « La lecture échoue »`

## Limites

- À ne pas modifier : les phrases fixées par `req-016#ac2`, `req-015#ac3` et `req-028#ac3` à `req-028#ac5` ; les identifiants de test des écrans déjà livrés (`sc-003`).

## Références

- ftr-010 — « Terminé quand » 4
- design#cp8, design#cp29, design#d12
- experience — règles « Une attente montre ce qui charge, à sa place » et « Un état vide dit ce que l'écran montrera »

## Décisions

- **d2** · 2026-10-22 · Verdict global : excellent. Seconde revue de spécification, story inchangée : critères req-071#ac1 à ac6 cités et décidables, dépendances à sty-065 et sty-066 justes. Constat faible : le squelette de req-071#ac1 suit les dimensions des tuiles et des lignes d'avant sty-069 et sty-070, qui devront le reprendre.
  - Raison : Aucun constat élevé ni moyen.
  - Remplace : sty-068#d1
  - Décidé par : reviewer
_1 décision remplacée, voir l'historique._
