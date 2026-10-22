---
id: sty-071
type: story
title: "La page d'un artefact montre son titre une fois, son corps en colonne et son panneau de liens à côté"
status: draft
template_version: 4
requirements: [req-074]
depends_on: [sty-065, sty-066, sty-067]
role: builder
repositories: [agf-studio-front]
---

# sty-071 · La page d'un artefact montre son titre une fois, son corps en colonne et son panneau de liens à côté

## Description

Le product owner lit la page d'un artefact avec son titre une seule fois, une ligne de repères, un corps en colonne de lecture et le panneau de ses liens qui reste en vue.

## Critères d'acceptation

- `req-074#ac1 « Le titre n'apparaît qu'une fois »`
- `req-074#ac2 « La ligne de repères »`
- `req-074#ac3 « La colonne de lecture et le panneau forment un groupe »`
- `req-074#ac4 « Le panneau reste en vue »`
- `req-074#ac5 « Les blocs de code se lisent en entier »`
- `req-074#ac6 « La hiérarchie des titres du corps »`

## Limites

- À ne pas modifier : le contenu de la page, les liens sortants et entrants (`req-017` à `req-021`) ; les identifiants de test de `sc-003`.
- Une ligne de lien ne s'ouvre pas (`experience#d10`).

## Références

- ftr-010 — « Terminé quand » 6
- design#cp2, design#cp4, design#cp9, design#cp13, design#cp16, design#d8
