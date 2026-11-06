---
id: sty-145
type: story
title: "Finitions back de la vague 2"
status: in-progress
template_version: 4
requirements: [req-046, req-023]
depends_on: []
role: builder
repositories: [agf-studio-back]
---

# sty-145 · Finitions back de la vague 2

## Description

Le back end reprend les écarts restés après la vague 2 : le saut du guide n'est écrit qu'après la lecture, le guide connexion allumée est prouvé en HTTP, et les tests et le README sont corrigés (req-046, req-023).

## Critères d'acceptation

- `req-046#ac1` « L'utilisateur de l'espace voit et fait chaque étape »
- `req-046#ac3` « Chaque membre peut sauter son guide »
- `req-023#ac1` « Un point par artefact, un trait par lien »

1. **Le saut n'est écrit qu'après la lecture** (`sty-145#c1`)
   **Étant donné** un `PATCH /api/v1/spaces/{trigramme}/setup` dont la lecture du vault échoue
   **Alors** la réponse est 503 et le saut du membre n'a pas été écrit, comme le contrat le dit
2. **Le guide connexion allumée est prouvé par HTTP** (`sty-145#c2`)
   **Étant donné** la connexion allumée
   **Alors** des tests HTTP prouvent 401 sans session, 403 hors de la liste de l'espace, et un saut rangé par pseudonyme
3. **Le libellé du délai dépassé du graphe est testé** (`sty-145#c3`)
   **Étant donné** le refus du graphe global pour délai dépassé
   **Alors** un test prouve le libellé renvoyé
4. **Le test de budget de la résolution auxiliaire ne dépend plus de la charge** (`sty-145#c4`)
   **Étant donné** `AuxiliaryResolutionTest` et son test des cent fichiers en conflit
   **Alors** il reste vert sous charge sans affaiblir ce qu'il prouve, ou le rapport dit pourquoi c'est impossible
5. **README** (`sty-145#c5`)
   **Étant donné** la section « Lancement local sans Docker »
   **Alors** elle dit `./mvnw` là où le script le lance

## Limites

- À ne pas modifier : tout nouveau comportement ; les contrats.

## Références

- sty-137#d2, sty-141#d2

## Décisions

- **d1** · 2026-11-06 · Passage au statut ready confirmé : Le titre dit ce qui existe ou fonctionne une fois la story terminée, et la description tient en une phrase. ; Le champ `requirements` n'est pas vide, ou la description dit pourquoi la story ne concerne que la livraison (migration, drapeau, mise en place). ; Les critères d'acceptation sont cités sous la forme `req-<nnn>#acN` (ils se résolvent dans les requirements liés, aucun n'est copié) ou sont des vérifications propres à la story écrites en Gherkin français ; l'un des deux au moins existe. ; La story est une tranche qu'une seule session peut planifier et terminer, et chaque critère est vérifiable sans avoir écrit le code. ; Chaque hypothèse est tranchée avec l'utilisateur ou gardée comme une décision étiquetée `[hypothèse]`. ; La checklist est validée.
  - Raison : confirmé par analyst (délégation du product owner, 2026-11-06)
  - Décidé par : analyst (délégation du product owner, 2026-11-06)
