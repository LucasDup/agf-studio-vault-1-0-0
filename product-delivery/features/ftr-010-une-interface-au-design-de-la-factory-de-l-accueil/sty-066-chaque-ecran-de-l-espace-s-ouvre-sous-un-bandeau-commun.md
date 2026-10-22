---
id: sty-066
type: story
title: "Chaque écran de l'espace s'ouvre sous un bandeau commun, dans un contenu centré et borné"
status: draft
template_version: 4
requirements: [req-069]
depends_on: [sty-065]
role: builder
repositories: [agf-studio-front]
---

# sty-066 · Chaque écran de l'espace s'ouvre sous un bandeau commun, dans un contenu centré et borné

## Description

Le product owner voit, sur chaque écran construit de l'espace, le même bandeau qui nomme l'application, l'espace et ses écrans, au-dessus d'un contenu centré, et passe d'un écran à l'autre sans rechargement.

## Critères d'acceptation

- `req-069#ac1 « Le bandeau »`
- `req-069#ac2 « L'écran courant est marqué »`
- `req-069#ac3 « Un contenu centré et borné »`
- `req-069#ac4 « Le bandeau reste en place d'un écran à l'autre »`

## Limites

- À ne pas modifier : les identifiants de test des écrans déjà livrés (`sc-003`) ; le contenu des écrans.

## Références

- ftr-010 — « Terminé quand » 2
- design#d13, design#cp12
- experience — « Navigation de l'espace » et règle « Pas de rechargement dans un espace »

## Décisions

- **d2** · 2026-10-22 · Verdict global : excellent. Seconde revue de spécification, story inchangée : critères req-069#ac1 à ac4 cités et décidables, dépendance à sty-065 juste, une tranche ; aucun constat.
  - Raison : Toutes les dimensions tiennent, aucun constat.
  - Remplace : sty-066#d1
  - Décidé par : reviewer
_1 décision remplacée, voir l'historique._
