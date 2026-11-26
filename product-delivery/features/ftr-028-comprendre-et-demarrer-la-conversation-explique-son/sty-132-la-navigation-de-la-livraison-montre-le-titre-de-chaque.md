---
id: sty-132
type: story
title: "La navigation de la livraison montre le titre de chaque feature"
status: done
template_version: 1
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

## À préserver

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
- **d2** · 2026-11-05 · Preuves et exceptions pour le passage à done. [observé] Front (agf-studio-front, commit 63e5184, fusionné en 842d173) : tests req-108#ac1, #ac2 (28 fixtures) et #ac3 dans src/app/workspace/navigation.spec.ts et un test DOM dans workspace.component.spec.ts. Portes de la branche : profil compact `TOTAL: 1434 SUCCESS`, lint 0, build 0. Revue indépendante R5 : fusionner, aucun P0 à P2. Interprétation retenue : la « ligne » d'une feature est sa branche de dossier ; `shell-tree-artifact-title` (l'item `feature` directement dans le dossier) précède `shell-tree-artifact-name` (nom du dossier, `ink-muted`). Exceptions acceptées [déclaré] : pas de séparateur textuel entre les deux spans pour les lecteurs d'écran (P3) ; `8px` et `12px` écrits en dur dans le CSS ; avec deux items `feature` dans un même dossier, le premier dans l'ordre de tri l'emporte.
  - Raison : Passage à done après fusion de front 842d173 sur main, après revue indépendante.
  - Décidé par : analyst (délégation du product owner, 2026-11-05)
- **d3** · 2026-11-05 · Passage au statut done confirmé : Chaque critère cité et chaque vérification propre à la story a été vérifié, ou une exception acceptée est enregistrée dans une décision. ; La story n'est jamais remise au goût d'un template plus récent une fois `done`.
  - Raison : confirmé par analyst (délégation du product owner, 2026-11-05)
  - Décidé par : analyst (délégation du product owner, 2026-11-05)
