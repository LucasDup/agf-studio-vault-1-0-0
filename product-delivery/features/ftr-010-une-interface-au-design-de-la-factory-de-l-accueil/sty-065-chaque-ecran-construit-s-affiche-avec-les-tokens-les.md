---
id: sty-065
type: story
title: "Chaque écran construit s'affiche avec les tokens, les trois polices, un titre d'onglet et un focus du design"
status: draft
template_version: 4
requirements: [req-068]
depends_on: []
role: builder
repositories: [agf-studio-front]
---

# sty-065 · Chaque écran construit s'affiche avec les tokens, les trois polices, un titre d'onglet et un focus du design

## Description

Le product owner voit chaque écran construit dans les couleurs, les polices et les styles de texte du design, servis par l'application, avec un titre d'onglet propre à l'écran et un seul anneau de focus ; c'est la première tranche de `ftr-010` et le socle des autres, tous les requirements d'écran de la feature en dépendent.

## Critères d'acceptation

- `req-068#ac1 « Les trois polices, servies par l'application »`
- `req-068#ac2 « Les styles de texte du design »`
- `req-068#ac3 « Aucune valeur en dur hors du fichier de tokens »`
- `req-068#ac4 « Un titre d'onglet par écran »`
- `req-068#ac5 « Un seul anneau de focus »`

## Limites

- À ne pas modifier : les identifiants de test des écrans déjà livrés (`sc-003`) ; le contenu et le comportement des écrans.

## Références

- ftr-010 — « Terminé quand » 1 ; ftr-010#d1 et ftr-010#d2
- adr-025 — tokens, polices servies par l'application, pas de bibliothèque de composants
- design#d10, design#d11, design#cp1
- agf-studio-front:src/app — l'audit `src-009` y relève l'absence d'une feuille de style globale

## Décisions

- **d2** · 2026-10-22 · Verdict global : bon. Seconde revue de spécification, story inchangée : critères req-068#ac1 à ac5 cités et décidables, une tranche. Constat moyen toujours ouvert : l'état du front n'a pas été lu (sty-065#q1, clone absent), la référence agf-studio-front:src/app repose sur l'audit src-009.
  - Raison : Aucun constat élevé ni critique ; une réserve moyenne portée par la question ouverte.
  - Remplace : sty-065#d1
  - Décidé par : reviewer
_1 décision remplacée, voir l'historique._

## Questions ouvertes

- **q1** · 2026-10-22 · open · Le clone de agf-studio-front est absent du poste : son état (feuille de style globale, polices, structure des écrans) n'a pas été lu, et le découpage de ftr-010 repose sur l'audit src-009. Le builder confirme-t-il l'état du front avant de commencer ?
  - Posée par : exécution headless
  - Responsable : analyste
  - Bloquante : non
