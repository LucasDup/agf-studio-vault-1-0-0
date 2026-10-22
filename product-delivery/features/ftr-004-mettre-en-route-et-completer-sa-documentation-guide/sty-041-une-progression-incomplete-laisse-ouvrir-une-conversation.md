---
id: sty-041
type: story
title: "Une progression incomplète laisse ouvrir une conversation et créer une feature"
status: draft
template_version: 3
requirements: [req-047]
depends_on: [sty-039]
role: builder
repositories: [agf-studio-front]
---

# sty-041 · Une progression incomplète laisse ouvrir une conversation et créer une feature

## Description

La progression guide et ne bloque rien : tant qu'un type est à faire, un membre de l'espace peut encore ouvrir une conversation et créer une feature (`req-047`, partie « ne doit empêcher ni une conversation ni la création d'une feature » qu'aucun critère du requirement ne couvre).

## Critères d'acceptation

1. **Un type à faire n'empêche pas d'ouvrir une conversation** (`sty-041#c1`)
   **Étant donné** l'espace « ABC » dont le vault a un PRD et aucun artefact des autres types
   **Quand** un membre de l'espace ouvre une conversation avec le super agent
   **Alors** la conversation s'ouvre
   **Et** la progression montre toujours les neuf autres types à faire
2. **Un type à faire n'empêche pas de créer une feature** (`sty-041#c2`)
   **Étant donné** l'espace « ABC » dont le vault a un PRD et aucun artefact des autres types
   **Quand** un membre de l'espace demande la création d'une feature
   **Alors** la demande est acceptée comme si la documentation était complète
3. **Un type à faire ouvre une conversation sur ce type** (`sty-041#c3`)
   **Étant donné** l'espace « ABC » dont le type journey est à faire
   **Quand** un membre de l'espace choisit le type journey dans la progression
   **Alors** une conversation avec le super agent s'ouvre pour ce type

## Limites

- À ne pas modifier : l'ouverture d'une conversation et la création d'une feature de `ftr-002`, que cette tranche ne fait que laisser ouvertes.

## Références

- `sc-015`, `sc-015#st4`
- jrn-014 — compléter la documentation de notre produit
- `ftr-004#q1` — aucun critère de `req-047` ne prouve que la progression ne bloque rien
