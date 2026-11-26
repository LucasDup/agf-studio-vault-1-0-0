---
id: sty-068
type: story
title: "Un écran sans contenu dit son état en place : chargement, artefact introuvable, adresse inconnue, lecture en échec"
status: done
template_version: 1
requirements: [req-071]
depends_on: [sty-065, sty-066]
role: builder
repositories: [agf-studio-front]
---

# sty-068 · Un écran sans contenu dit son état en place : chargement, artefact introuvable, adresse inconnue, lecture en échec

## Description

Le product owner ne voit jamais une page blanche : un chargement montre des blocs aux dimensions du contenu, et un artefact introuvable, une adresse inconnue ou une lecture en échec montrent le même message d'état avec une sortie.

## Critères d'acceptation

- `req-071#ac1` « Le chargement montre une forme »
- `req-071#ac2` « L'arrivée du contenu ne décale rien »
- `req-071#ac3` « Un artefact introuvable »
- `req-071#ac4` « Une adresse inconnue »
- `req-071#ac5` « Un seul message d'état »
- `req-071#ac6` « La lecture échoue »

## À préserver

- À ne pas modifier : les phrases fixées par `req-016#ac2`, `req-015#ac3` et `req-028#ac3` à `req-028#ac5` ; les identifiants de test des écrans déjà livrés (`sc-003`).

## Références

- ftr-010 — « Terminé quand » 4
- design#cp8, design#cp29, design#d12
- experience — règles « Une attente montre ce qui charge, à sa place » et « Un état vide dit ce que l'écran montrera »

## Décisions

_2 décisions remplacées, voir l'historique._

- **d3** · 2026-10-23 · Passage au statut ready confirmé pour les stories de ftr-010 : Le titre dit ce qui existe ou fonctionne une fois la story terminée, et la description tient en une phrase. ; Le champ `requirements` n'est pas vide, ou la description dit pourquoi la story ne concerne que la livraison (migration, drapeau, mise en place). ; Les critères d'acceptation sont cités sous la forme `req-<nnn>#acN` (ils se résolvent dans les requirements liés, aucun n'est copié) ou sont des vérifications propres à la story écrites en Gherkin français ; l'un des deux au moins existe. ; La story est une tranche qu'une seule session peut planifier et terminer, et chaque critère est vérifiable sans avoir écrit le code. ; Chaque hypothèse est tranchée avec l'utilisateur ou gardée comme une décision étiquetée `[hypothèse]`. ; La checklist est validée.
  - Raison : confirmé par coordinateur
  - Décidé par : coordinateur
- **d4** · 2026-10-23 · Verdict global : excellent. Troisième revue de spécification, story inchangée : critères req-071#ac1 à ac6 cités et décidables, dépendances à sty-065 et sty-066 justes. Constat faible : le squelette de req-071#ac1 suit les dimensions des tuiles et des lignes d'avant sty-069 et sty-070, qui devront le reprendre.
  - Raison : Aucun constat élevé ni moyen.
  - Remplace : sty-068#d2
  - Décidé par : reviewer
- **d5** · 2026-10-23 · Verdict global : bon (revue du code, tour 1, run code-reviewer-deb0d8c3) : Passé : aucun blocker ni major, 2 minors (le titre du message d'état change d'un cas à l'autre alors que req-071#ac5 ne laisse varier que la phrase et la sortie ; la constante de délai de 10 s est dupliquée dans deux services). Les sept captures sont conformes à cp8 et cp29, et le diff n'introduit aucun problème de sécurité.
  - Raison : Every cited criterion and every story-only check has been verified, or an accepted exception is recorded as a decision. | The story is never reshaped to a newer template once `done`.
  - Décidé par : reviewer
- **d6** · 2026-10-23 · Passage au statut done confirmé : Chaque critère cité et chaque vérification propre à la story a été vérifié, ou une exception acceptée est enregistrée dans une décision. ; La story n'est jamais remise au goût d'un template plus récent une fois `done`.
  - Raison : confirmé par reviewer
  - Décidé par : reviewer

## Trace

- 2026-10-23 · sandbox-product-20261023t073215z-ftr-010-build-sty-068/build-5 · agf-studio-acceptance@8b8d0ec9d464a216ada1ec16f5d554a67c699773, agf-studio-front@9fd09591220b833ecb7404925a0f6923741c2da5 · build passed, unit passed, contract skipped, accessibility passed, acceptance passed
