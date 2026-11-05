---
id: sty-132
type: story
title: "La navigation de la livraison montre le titre de chaque feature"
status: draft
template_version: 4
requirements: [req-108]
depends_on: []
role: builder
repositories: [agf-studio-front]
---

# sty-132 · La navigation de la livraison montre le titre de chaque feature

## Description

Cette story écrit dans la section de livraison de l'arbre de navigation le titre de chaque feature avant son nom de dossier, avec le titre déjà servi par le catalogue, et le nom de dossier seul quand le titre est illisible, vers req-108.

## Critères d'acceptation

- `req-108#ac1` « Le titre précède le nom de dossier »
- `req-108#ac2` « Chaque feature a son titre »
- `req-108#ac3` « Un titre illisible n'est pas inventé »

## Limites

- À ne pas modifier : l'ordre et le regroupement des features, les autres sections de l'arbre et la recherche (`req-077`).
- À ne pas modifier : l'ouverture d'une ligne de l'arbre, identique pour toutes.

## Références

- sc-017#st20 — livraison : titre d'une feature illisible ; identifiants `shell-tree-artifact-title`, `shell-tree-artifact-name`
- `agf-studio-front:src/app/workspace/workspace.component.html` — ligne de l'arbre, qui écrit le nom de dossier
- `agf-studio-front:src/app/workspace/workspace.component.ts` — nom de la ligne de l'arbre pour chaque artefact
