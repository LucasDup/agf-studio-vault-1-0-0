---
id: sty-044
type: story
title: "Une étape faite par un membre est faite pour tous et le setup reprend à la première étape non faite"
status: draft
template_version: 3
requirements: [req-046]
depends_on: [sty-043]
role: builder
repositories: [agf-studio-back, agf-studio-front]
---

# sty-044 · Une étape faite par un membre est faite pour tous et le setup reprend à la première étape non faite

## Description

Le setup garde l'état de l'espace, commun à tous ses membres, et un membre qui l'ouvre reprend là où l'équipe s'est arrêtée (`req-046`).

## Critères d'acceptation

- `req-046#ac2` — l'étape faite est montrée faite à un autre membre, et le setup reprend à la première étape non faite

1. **Deux membres qui font la même étape en même temps la rendent faite une seule fois** (`sty-044#c1`)
   **Étant donné** l'espace « ABC » dont l'étape inbox n'est pas faite
   **Quand** deux membres de l'espace font l'étape inbox en même temps
   **Alors** l'étape inbox est faite une seule fois, pour tous les membres
2. **L'étape inbox sans document à déposer est faite** (`sty-044#c2`)
   **Étant donné** l'espace « ABC » dont l'étape inbox n'est pas faite
   **Quand** un membre de l'espace dit qu'il n'a aucun document à déposer
   **Alors** l'étape inbox est montrée comme faite
   **Et** le setup reprend à l'étape configuration
3. **Une étape faite avant la précédente reste faite** (`sty-044#c3`)
   **Étant donné** l'espace « ABC » dont l'étape configuration est faite et l'étape inbox ne l'est pas
   **Quand** un membre de l'espace ouvre le setup
   **Alors** le setup reprend à l'étape inbox
   **Et** l'étape configuration reste montrée comme faite

## Limites

- À ne pas modifier : l'ordre des étapes de `sty-043`.

## Références

- `ftr-004#d2` — défauts tagués `[hypothèse]` pour la même étape faite en même temps et pour l'étape inbox sans document
- `ftr-004#q3`, `ftr-004#q4` — la définition d'une étape faite, les rôles et l'ordre restent à confirmer par le product owner
- `sc-012`, `sc-012#st3`, `sc-012#st4`
