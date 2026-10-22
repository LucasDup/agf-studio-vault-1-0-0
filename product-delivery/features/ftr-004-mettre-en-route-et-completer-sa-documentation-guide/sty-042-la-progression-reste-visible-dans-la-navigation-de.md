---
id: sty-042
type: story
title: "La progression reste visible dans la navigation de tous les écrans de l'espace"
status: draft
template_version: 3
requirements: [req-047]
depends_on: [sty-039]
role: builder
repositories: [agf-studio-front]
---

# sty-042 · La progression reste visible dans la navigation de tous les écrans de l'espace

## Description

Un membre de l'espace retrouve la progression dans la navigation, sur tous les écrans, et pas seulement sur l'accueil (périmètre de `ftr-004`, `req-047`).

## Critères d'acceptation

- `req-047#ac1` — la même liste, depuis la navigation

1. **La progression est la même sur l'accueil et dans la navigation** (`sty-042#c1`)
   **Étant donné** l'espace « ABC » dont le vault a un PRD et des KPI, et aucun artefact des autres types
   **Quand** un membre de l'espace ouvre la page d'un artefact
   **Alors** la navigation montre la progression avec PRD et KPI faits et les huit autres types à faire

## Limites

- À ne pas modifier : la mise en page des écrans de lecture des artefacts.

## Références

- `sc-015`
- `ftr-004#q6` — l'endroit d'affichage, le vault illisible et la fraîcheur de la progression restent à décider par le UX designer

## Décisions

- **d1** · 2026-10-22 · The title says what exists or works when the story is done, and the description is one sentence.
  - Raison : Revue de spec de ftr-004 (ftr-004#d7) : la ligne tient pour cette story ; check.py ne relève rien sur le dossier de la feature.
  - Décidé par : reviewer
- **d2** · 2026-10-22 · `requirements` is not empty, or the description says why the story is delivery-only (migration, flag, set-up).
  - Raison : Revue de spec de ftr-004 (ftr-004#d7) : la ligne tient pour cette story ; check.py ne relève rien sur le dossier de la feature.
  - Décidé par : reviewer
- **d3** · 2026-10-22 · Acceptance criteria are cited as `req-<nnn>#acN` (they resolve in the linked requirements, none is copied) or are story-only checks written in French Gherkin; at least one of the two exists.
  - Raison : Revue de spec de ftr-004 (ftr-004#d7) : la ligne tient pour cette story ; check.py ne relève rien sur le dossier de la feature.
  - Décidé par : reviewer
- **d4** · 2026-10-22 · The story is one slice that a single working session can plan and finish, and each criterion is checkable without having written the code.
  - Raison : Revue de spec de ftr-004 (ftr-004#d7) : la ligne tient pour cette story ; check.py ne relève rien sur le dossier de la feature.
  - Décidé par : reviewer
- **d5** · 2026-10-22 · Each assumption is settled with the user or kept as a decision tagged `[hypothèse]`; no question is open; every reference resolves.
  - Raison : Revue de spec de ftr-004 (ftr-004#d7) : la ligne tient pour cette story ; check.py ne relève rien sur le dossier de la feature.
  - Décidé par : reviewer
