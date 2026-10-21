---
id: sty-012
type: story
title: "Le corps de l'artefact s'affiche en texte assaini"
status: draft
template_version: 3
requirements: [req-018]
depends_on: [sty-010]
role: builder
repositories: [agf-studio-front]
---

# sty-012 · Le corps de l'artefact s'affiche en texte assaini

## Description

Un product owner lit le corps markdown d'un artefact en texte mis en forme, sans les symboles du markdown, et un script ou du HTML actif dans le corps ne s'exécute pas ; le corps arrive déjà dans la réponse de l'artefact, le front le rend et l'assainit [hypothèse : assainissement par le front, `EXPERIENCE.md`].

## Critères d'acceptation

- `req-018#ac1`
- `req-018#ac2`
- `req-018#ac3`
- `req-018#ac4`

## Limites

- À ne pas modifier : le frontmatter de la page, rendu par une autre story.

## Références

- contrat artifact (`artifact.yaml`) — corps markdown
- `ck:7-securite#7-5-securite-frontend-typescript` (`43cd2ce`) — rendu d'un corps markdown sans HTML actif
- `experience#sc4`, `design#cp9`

## Décisions

- **d1** · 2026-10-21 · The title says what exists or works when the story is done, and the description is one sentence.
  - Raison : Revue de conception de ftr-003 (ftr-003#d5) : la ligne tient pour cette story.
  - Décidé par : reviewer
- **d2** · 2026-10-21 · `requirements` is not empty, or the description says why the story is delivery-only (migration, flag, set-up).
  - Raison : Revue de conception de ftr-003 (ftr-003#d5) : la ligne tient pour cette story.
  - Décidé par : reviewer
- **d3** · 2026-10-21 · Acceptance criteria are cited as `req-<nnn>#acN` (they resolve in the linked requirements, none is copied) or are story-only checks written in French Gherkin; at least one of the two exists.
  - Raison : Revue de conception de ftr-003 (ftr-003#d5) : la ligne tient pour cette story.
  - Décidé par : reviewer
- **d4** · 2026-10-21 · The story is one slice that a single working session can plan and finish, and each criterion is checkable without having written the code.
  - Raison : Revue de conception de ftr-003 (ftr-003#d5) : la ligne tient pour cette story.
  - Décidé par : reviewer
- **d5** · 2026-10-21 · The checklist passes, and for a story in a feature, the feature is not `dropped`.
  - Raison : Revue de conception de ftr-003 (ftr-003#d5) : la ligne tient pour cette story.
  - Décidé par : reviewer
