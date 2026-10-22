---
id: sty-046
type: story
title: "L'équipe passe de l'espace branché au premier PRD fusionné en suivant le setup"
status: draft
template_version: 3
requirements: [req-046, req-047]
depends_on: [sty-039, sty-044]
role: builder
repositories: [agf-studio-back, agf-studio-front]
---

# sty-046 · L'équipe passe de l'espace branché au premier PRD fusionné en suivant le setup

## Description

Les étapes inbox, configuration et démarrage du setup mènent chacune à une conversation avec le super agent, et le premier PRD fusionné fait avancer la progression (`jrn-012#s5`, « terminé quand » 5 de `ftr-004`).

## Critères d'acceptation

1. **Le démarrage mène au premier PRD fusionné et la progression avance** (`sty-046#c1`)
   **Étant donné** l'espace « ABC » branché, dont les étapes repositories liés, inbox et configuration sont faites et dont le vault n'a aucun PRD
   **Quand** un membre de l'espace fait l'étape démarrage avec le super agent et donne son « OK » sur le PRD proposé
   **Alors** le PRD est fusionné dans le vault
   **Et** la progression montre le type PRD comme fait
   **Et** l'étape démarrage est montrée comme faite pour tous les membres
2. **Sans « OK », rien n'est fusionné et la progression ne change pas** (`sty-046#c2`)
   **Étant donné** l'espace « ABC » dont le vault n'a aucun PRD et une conversation d'étape démarrage dont le PRD n'a pas reçu d'« OK »
   **Quand** un membre de l'espace affiche la progression
   **Alors** le type PRD est à faire
   **Et** l'étape démarrage n'est pas montrée comme faite

## Limites

- À ne pas modifier : la relecture des changements et la fusion sur « OK » de `ftr-002`.

## Références

- jrn-012#s5 — démarrer avec l'agent la connaissance du produit
- `ftr-004#d2` — la progression ne compte que les artefacts fusionnés dans le vault `[hypothèse]`
- `ftr-004#q3` — ce qui rend faite chacune des cinq étapes reste à confirmer par le product owner
- `sc-012`, `sc-015`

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
