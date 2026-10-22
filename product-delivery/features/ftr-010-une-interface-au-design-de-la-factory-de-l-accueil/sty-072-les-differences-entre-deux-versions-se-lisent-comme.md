---
id: sty-072
type: story
title: "Les différences entre deux versions se lisent comme du texte rendu, sous une phrase qui date les changements"
status: draft
template_version: 4
requirements: [req-075]
depends_on: [sty-065, sty-066, sty-067]
role: builder
repositories: [agf-studio-front]
---

# sty-072 · Les différences entre deux versions se lisent comme du texte rendu, sous une phrase qui date les changements

## Description

Le product owner lit les différences entre deux versions d'un artefact comme le texte rendu, avec les passages changés marqués en place, et retrouve la frise des modifications au design de la factory.

## Critères d'acceptation

- `req-075#ac1 « La phrase qui date les changements »`
- `req-075#ac2 « Du texte rendu, sans syntaxe »`
- `req-075#ac3 « Les passages changés sont marqués en place »`
- `req-075#ac4 « Aller au passage changé suivant »`
- `req-075#ac5 « La frise garde le design »`

## Limites

- À ne pas modifier : le diff en ligne, ses pastilles de changement de statut et le cas sans différence (`req-025`) ; les dates de la frise en JJ/MM/AAAA (`req-064`) ; les identifiants de test de `sc-003`.

## Références

- ftr-010 — « Terminé quand » 6 ; ftr-010#d2
- design#cp6, design#cp7, design#cp14, design#cp22, design#d8
- contrat artifact-diff (`openapi.yaml`) — segments au mot lus tels quels ; aucune évolution de contrat dans cette feature

## Décisions

- **d2** · 2026-10-22 · Verdict global : bon. Seconde revue de spécification, story inchangée : critères req-075#ac1 à ac5 cités et décidables, dépendances justes. Constats moyens toujours ouverts : la faisabilité du rendu sur les segments au mot reste ouverte (sty-072#q1), sans spike, et son repli serait une évolution de contrat hors de ftr-010 ; le passage ajouté de req-075#ac3 n'est marqué que par la couleur (navy-tint), cas reporté par ftr-010#d3 et repris par aucun critère de story.
  - Raison : Aucun constat élevé ; un risque technique suivi par une question à l'architecte et une lacune d'accessibilité.
  - Remplace : sty-072#d1
  - Décidé par : reviewer
_1 décision remplacée, voir l'historique._

## Questions ouvertes

- **q1** · 2026-10-22 · open · Le contrat artifact-diff renvoie des segments au mot qui peuvent couper un « ** » ou une clôture de bloc de code (ftr-010#d2). Le front peut-il rendre req-075#ac2 et req-075#ac3 sur ces segments ? Hypothèse retenue : oui. Sinon le back doit envoyer des limites de bloc, ce qui est une évolution de contrat à écrire par l'architecte.
  - Posée par : exécution headless
  - Responsable : architecte
  - Bloquante : non
