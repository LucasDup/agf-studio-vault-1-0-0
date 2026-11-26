---
id: sty-044
type: story
title: "Une étape faite par un membre est faite pour tous et le setup reprend à la première étape non faite"
status: draft
template_version: 1
requirements: [req-046]
depends_on: [sty-043]
role: builder
repositories: [agf-studio-back, agf-studio-front]
---

# sty-044 · Une étape faite par un membre est faite pour tous et le setup reprend à la première étape non faite

## Description

Le guide calcule les étapes à partir de l'état actuel de l'espace, commun aux utilisateurs, et les remet à faire si leur cause disparaît (`req-046`).

## Critères d'acceptation

- `req-046#ac2` — l'étape faite est montrée faite à un autre membre, et le setup reprend à la première étape non faite
- `req-046#ac5` — une étape redevient à faire quand sa cause disparaît
- `req-046#ac8` — connexions éteintes, jetons issus de la configuration du poste
- `req-046#ac9` — connexions allumées, état des jetons de l'espace
- `req-046#ac10` — état calculé des repositories, de l'inbox et du démarrage
- `req-046#ac11` — aucun repli sur les credentials git du poste

1. **Deux membres qui font la même étape en même temps la rendent faite une seule fois** (`sty-044#c1`)
   **Étant donné** l'espace « ABC » dont l'étape inbox n'est pas faite
   **Quand** deux membres de l'espace font l'étape inbox en même temps
   **Alors** l'étape inbox est faite une seule fois, pour tous les membres
2. **~~L'étape inbox sans document à déposer est faite~~** (`sty-044#c2`)
   Retiré : remplacé par req-046#ac10 et ftr-004#d25 ; aucune étape configuration n'existe et l'inbox n'est pas déclarée faite sans sa cause.
3. **Une étape faite avant la précédente reste faite** (`sty-044#c3`)
   **Étant donné** l'espace « ABC » dont l'étape démarrage est faite et l'étape inbox ne l'est pas
   **Quand** un membre de l'espace ouvre le setup
   **Alors** le setup reprend à l'étape inbox
   **Et** l'étape démarrage reste montrée comme faite

## À préserver

- À ne pas modifier : l'ordre des étapes de `sty-043`.

## Références

- `ftr-004#d25`, `ftr-004#d29`, `ftr-004#d32` — causes calculées, jeton du vault obligatoire et utilisateur de l'espace
- `contracts/space-setup.yaml` (ftr-004) — contrat à réconcilier avec ces décisions avant validation du découpage
- `sc-012`, `sc-012#st3`, `sc-012#st4`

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
- **d5** · 2026-11-01 · Les critères de req-046 actualisés remplacent les anciennes hypothèses : pas d'étape configuration, l'inbox ne se déclare pas faite sans sa cause, les étapes se recalculent et le jeton du vault est requis ; le redécoupage reste à reprendre. [déclaré]
  - Raison : Remise en cohérence explicitement demandée par le coordinateur ; les décisions historiques restent traçables et une nouvelle revue est requise.
  - Décidé par : exécution headless
