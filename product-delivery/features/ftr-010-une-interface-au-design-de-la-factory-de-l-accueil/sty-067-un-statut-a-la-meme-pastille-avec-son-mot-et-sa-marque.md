---
id: sty-067
type: story
title: "Un statut a la même pastille, avec son mot et sa marque, dans tous les écrans"
status: draft
template_version: 4
requirements: [req-070]
depends_on: [sty-065]
role: builder
repositories: [agf-studio-front]
---

# sty-067 · Un statut a la même pastille, avec son mot et sa marque, dans tous les écrans

## Description

Le product owner lit un statut sous la même pastille dans l'aperçu, la liste, les liens et la comparaison de deux versions ; la pastille est un composant unique que les autres stories de la feature reprennent.

## Critères d'acceptation

- `req-070#ac1 « La même pastille partout »`
- `req-070#ac2 « La marque de chaque famille »`
- `req-070#ac3 « Un statut qui n'est dans aucune famille »`
- `req-070#ac4 « Un seul composant »`

## Limites

- À ne pas modifier : le code couleur par statut de `req-017` ; les identifiants de test des écrans déjà livrés (`sc-003`).

## Références

- ftr-010 — « Terminé quand » 3
- design#cp1 — « Familles de pastilles »
- agf-studio-front:src/app/artifacts — la pastille y existe en deux versions (audit `src-009`)
