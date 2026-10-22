---
id: sty-070
type: story
title: "La liste des artefacts montre un groupe replié par type, qui s'ouvre au clic ou au clavier"
status: draft
template_version: 4
requirements: [req-073]
depends_on: [sty-065, sty-067, sty-069]
role: builder
repositories: [agf-studio-front]
---

# sty-070 · La liste des artefacts montre un groupe replié par type, qui s'ouvre au clic ou au clavier

## Description

Le product owner lit la liste d'un espace en groupes repliés par type, ouvre celui qui l'intéresse et retrouve pour chaque artefact son type, son titre, son ID, sa pastille et son fichier source.

## Critères d'acceptation

- `req-073#ac1 « Les groupes sont repliés à l'ouverture »`
- `req-073#ac2 « Ouvrir et replier un groupe »`
- `req-073#ac3 « Une ligne d'artefact »`
- `req-073#ac4 « Survol et focus d'une ligne »`
- `req-073#ac5 « Un statut choisi réduit la liste »`

## Limites

- À ne pas modifier : le tri, le contenu et l'ouverture d'un artefact depuis une ligne (`req-015`, `req-016`, `req-019`) ; les identifiants de test de `sc-003`.
- Les critères de `req-015`, `req-016` et `req-030` qui lisent une ligne s'entendent sur les lignes d'un groupe ouvert (`ftr-010#d1`).

## Références

- ftr-010 — « Terminé quand » 5 ; ftr-010#d1
- design#cp3, design#cp30, design#d12
- experience#d18 — « Ligne d'artefact »

## Décisions

- **d1** · 2026-10-22 · Verdict global : bon. Revue de spécification : critères req-073#ac1 à ac5 cités et décidables, dépendance à sty-069 justifiée par req-073#ac5. Constat moyen : les groupes repliés font échouer les scénarios d'acceptation existants de req-015#ac1, ac2, ac4, req-016#ac1 et req-030#ac2 tant qu'ils n'ouvrent pas le groupe (ftr-010#d1), et la story, limitée à agf-studio-front, ne dit pas qui met ces scénarios à jour ; le nommer dans ses limites ou ses références.
  - Raison : Aucun constat élevé ; un risque de régression des tests existants sans responsable.
  - Décidé par : reviewer
