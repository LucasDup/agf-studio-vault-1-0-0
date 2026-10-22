---
id: sty-045
type: story
title: "Le setup peut être sauté et les étapes déjà faites restent faites"
status: draft
template_version: 3
requirements: [req-046]
depends_on: [sty-043]
role: builder
repositories: [agf-studio-back, agf-studio-front]
---

# sty-045 · Le setup peut être sauté et les étapes déjà faites restent faites

## Description

Un membre de l'espace saute le setup et entre dans l'espace sans le tutoriel, la progression restant visible (`req-046`).

## Critères d'acceptation

- `req-046#ac3` — le saut du setup et les étapes déjà faites qui restent faites

1. **Le setup sauté peut reprendre** (`sty-045#c1`)
   **Étant donné** l'espace « ABC » dont le setup a été sauté à l'étape configuration
   **Quand** un membre de l'espace reprend le setup
   **Alors** le setup reprend à l'étape configuration
   **Et** les étapes déjà faites restent montrées comme faites
2. **La progression reste visible après le saut** (`sty-045#c2`)
   **Étant donné** l'espace « ABC » dont le setup a été sauté
   **Quand** un membre de l'espace ouvre l'accueil
   **Alors** la progression de l'espace est visible

## Limites

- À ne pas modifier : l'état des étapes faites, que le saut ne défait pas.

## Références

- jrn-012 — variante « Setup sauté »
- `ftr-004#q2` — qui peut sauter, pour qui, et le saut avant les connexions restent à décider par le product owner
- `sc-012`, `sc-012#st1`, `sc-012#st5`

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
- **d6** · 2026-10-22 · The checklist passes, and for a story in a feature, the feature is not `dropped`.
  - Raison : Revue de spec de ftr-004 (ftr-004#d7) : la ligne tient pour cette story ; check.py ne relève rien sur le dossier de la feature.
  - Décidé par : reviewer
