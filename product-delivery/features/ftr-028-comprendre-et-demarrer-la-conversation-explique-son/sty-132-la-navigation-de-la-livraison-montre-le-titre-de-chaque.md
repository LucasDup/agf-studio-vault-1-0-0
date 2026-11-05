---
id: sty-132
type: story
title: "La navigation de la livraison montre le titre de chaque feature"
status: in-progress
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

## Décisions

- **d1** · 2026-11-05 · Passage au statut ready confirmé pour les stories de ftr-028 : Le titre dit ce qui existe ou fonctionne une fois la story terminée, et la description tient en une phrase. ; Le champ `requirements` n'est pas vide, ou la description dit pourquoi la story ne concerne que la livraison (migration, drapeau, mise en place). ; Les critères d'acceptation sont cités sous la forme `req-<nnn>#acN` (ils se résolvent dans les requirements liés, aucun n'est copié) ou sont des vérifications propres à la story écrites en Gherkin français ; l'un des deux au moins existe. ; La story est une tranche qu'une seule session peut planifier et terminer, et chaque critère est vérifiable sans avoir écrit le code. ; Chaque hypothèse est tranchée avec l'utilisateur ou gardée comme une décision étiquetée `[hypothèse]`. ; La checklist est validée.
  - Raison : confirmé par analyst (délégation du product owner, 2026-11-05)
  - Décidé par : analyst (délégation du product owner, 2026-11-05)
