---
id: sty-045
type: story
title: "Le setup peut être sauté et les étapes déjà faites restent faites"
status: draft
template_version: 1
requirements: [req-046]
depends_on: [sty-043]
role: builder
repositories: [agf-studio-back, agf-studio-front]
---

# sty-045 · Le setup peut être sauté et les étapes déjà faites restent faites

## Description

Un utilisateur saute son guide pour lui seul et le reprend depuis la navigation sans changer les étapes calculées pour l'espace (`req-046`).

## Critères d'acceptation

- `req-046#ac3` — le saut du setup et les étapes déjà faites qui restent faites
- `req-046#ac4` — reprise du guide propre au membre

1. **Le setup sauté peut reprendre** (`sty-045#c1`)
   **Étant donné** l'espace « ABC » dont l'utilisateur a sauté le guide et dont la première étape non faite est inbox
   **Quand** un membre de l'espace reprend le setup
   **Alors** son guide reprend à l'étape inbox
   **Et** les étapes déjà faites restent montrées comme faites
2. **La progression reste visible après le saut** (`sty-045#c2`)
   **Étant donné** l'espace « ABC » dont le setup a été sauté
   **Quand** un membre de l'espace ouvre l'accueil
   **Alors** la progression de l'espace est visible

## À préserver

- À ne pas modifier : l'état des étapes faites, que le saut ne défait pas.

## Références

- jrn-012 — variante « Setup sauté »
- `ftr-004#d15`, `ftr-004#d32` — guide personnel de l'utilisateur de l'espace
- `contracts/space-setup.yaml` (ftr-004) — opérations du guide et du saut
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
- **d7** · 2026-11-01 · Le guide est personnel : son saut et sa reprise suivent req-046#ac3/ac4 ; la référence à l'étape configuration retirée est remplacée par la première étape non faite. [déclaré]
  - Raison : Remise en cohérence explicitement demandée par le coordinateur ; les décisions historiques restent traçables et une nouvelle revue est requise.
  - Décidé par : exécution headless
