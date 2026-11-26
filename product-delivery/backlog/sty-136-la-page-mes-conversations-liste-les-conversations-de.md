---
id: sty-136
type: story
title: "La page Mes conversations liste les conversations de l'espace et leur état"
status: done
template_version: 1
requirements: [req-053]
depends_on: []
role: builder
repositories: [agf-studio-front]
---

# sty-136 · La page Mes conversations liste les conversations de l'espace et leur état

## Description

Le membre ouvre une page « Mes conversations » qui liste les conversations durables de l'espace avec leur état et leur dernière activité, et reprend l'une d'elles depuis sa ligne (req-053) ; la date de rétention et le refus de reprise échue restent à sty-028.

## Critères d'acceptation

- `req-053#ac1` « La liste montre l'état de chaque conversation » — la liste et l'état, sans la date de rétention

1. **Une ligne par conversation** (`sty-136#c1`)
   **Étant donné** un espace avec des conversations durables
   **Quand** la page « Mes conversations » s'affiche
   **Alors** chaque conversation a une ligne avec son sujet, son état écrit en français (en cours, en attente de « OK », fusionnée, abandonnée, perdue) et sa dernière activité en JJ/MM/AAAA HH:MM
   **Et** la liste se complète page après page par « Voir la suite »
2. **Aucune conversation** (`sty-136#c2`)
   **Étant donné** un espace sans conversation
   **Alors** la page dit « Aucune conversation pour l'instant. » en place, sans liste
3. **Reprendre depuis la ligne** (`sty-136#c3`)
   **Étant donné** la liste affichée
   **Quand** le membre choisit une ligne, à la souris ou au clavier
   **Alors** la conversation s'ouvre ou se reprend comme depuis le rail
4. **Accès** (`sty-136#c4`)
   **Étant donné** l'espace ouvert
   **Alors** la page s'atteint depuis la section Conversations du rail et depuis le menu des conversations du panneau de conversation
5. **Profil sans conversations durables** (`sty-136#c5`)
   **Étant donné** un profil où les conversations durables ne sont pas disponibles
   **Alors** la page le dit en place, avec le même panneau que le panneau de conversation

## À préserver

- À ne pas modifier : l'ouverture d'une conversation par son adresse ; la rétention et le refus de reprise échue (sty-028) ; le rail.

## Références

- sc-016 (st1 ; st2 et st3 restent à sty-028), jrn-013, design#cp24 (ligne de conversation)
- `agf-studio-front:src/app/runtime/runtime-workspace.service.ts` — la liste paginée du rail
- `agf-studio-front:src/app/runtime/runtime-model.ts` — les cinq états

## Décisions

- **d1** · 2026-11-06 · [hypothèse] La page « Mes conversations » a sa propre route dans l'espace, et les cinq états s'écrivent « en cours », « en attente de « OK » », « fusionnée », « abandonnée » et « perdue », dans l'ordre de leur définition côté front.
  - Raison : Le coordinateur fixe les libellés français pour le builder ; la route exacte suit le routage existant de l'espace.
  - Décidé par : analyst, sous délégation du product owner, 2026-11-06
- **d2** · 2026-11-06 · Passage au statut ready confirmé : Le titre dit ce qui existe ou fonctionne une fois la story terminée, et la description tient en une phrase. ; Le champ `requirements` n'est pas vide, ou la description dit pourquoi la story ne concerne que la livraison (migration, drapeau, mise en place). ; Les critères d'acceptation sont cités sous la forme `req-<nnn>#acN` (ils se résolvent dans les requirements liés, aucun n'est copié) ou sont des vérifications propres à la story écrites en Gherkin français ; l'un des deux au moins existe. ; La story est une tranche qu'une seule session peut planifier et terminer, et chaque critère est vérifiable sans avoir écrit le code. ; Chaque hypothèse est tranchée avec l'utilisateur ou gardée comme une décision étiquetée `[hypothèse]`. ; La checklist est validée.
  - Raison : confirmé par analyst, sous délégation du product owner, 2026-11-06
  - Décidé par : analyst, sous délégation du product owner, 2026-11-06
- **d3** · 2026-11-06 · Preuve de clôture de sty-136 : merge front `0688b57` (route `vaults/:vault/my-conversations`, page dans `src/app/shared/`, cinq libellés français dans `runtime/conversation-state.ts`, pagination « Voir la suite », la ligne s'ouvre par le chemin du rail, lien dans le rail et dans le menu du panneau ; le profil éphémère affiche « Les conversations durables ne sont pas disponibles dans ce profil. »). Revue R6 : merge, avec un tour de correction pour l'état éphémère. Question produit [hypothèse] : le menu du panneau de conversation écrit encore « En cours / À relire / Publiée / Abandonnée / Indisponible » alors que la page écrit les cinq libellés de la story ; un seul vocabulaire doit l'emporter (product owner). Suite : le rail ne colore que `en-cours`, `fusionnee` et un état `bloquee` que l'analyseur n'émet jamais.
  - Raison : Les critères de la story sont tenus par les tests de la branche et par la revue R6 après correction ; le désaccord de vocabulaire est une décision du product owner, pas un défaut de la tranche.
  - Décidé par : analyst (délégation du product owner, 2026-11-06)
- **d4** · 2026-11-06 · Passage au statut done confirmé : Chaque critère cité et chaque vérification propre à la story a été vérifié, ou une exception acceptée est enregistrée dans une décision. ; La story n'est jamais remise au goût d'un template plus récent une fois `done`.
  - Raison : confirmé par analyst (délégation du product owner, 2026-11-06)
  - Décidé par : analyst (délégation du product owner, 2026-11-06)
- **d5** · 2026-11-06 · Répond à la question produit de d3 : les cinq libellés de sty-136#c1 l'emportent ; le menu du panneau de conversation s'aligne par sty-140#c1.
  - Raison : Décision du product owner du 2026-11-06, consignée avec design#d33.
  - Décidé par : analyst, sous délégation du product owner, 2026-11-06
