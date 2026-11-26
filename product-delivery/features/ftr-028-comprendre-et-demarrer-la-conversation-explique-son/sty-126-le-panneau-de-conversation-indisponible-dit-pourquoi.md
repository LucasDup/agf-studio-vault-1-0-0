---
id: sty-126
type: story
title: "Le panneau de conversation indisponible dit pourquoi et quoi faire"
status: done
template_version: 1
requirements: [req-102]
depends_on: [sty-123]
role: builder
repositories: [agf-studio-front]
---

# sty-126 · Le panneau de conversation indisponible dit pourquoi et quoi faire

## Description

Cette story remplace la phrase unique du panneau de conversation indisponible par la cause lue dans la découverte, ce qu'il y a à faire en mots simples et une action « Actualiser » seulement quand une nouvelle lecture peut changer la cause, pour tout membre de l'espace, vers req-102.

## Critères d'acceptation

- `req-102#ac1` « Le runtime est éteint : la cause est dite, et rien à actualiser »
- `req-102#ac2` « L'activation n'est pas terminée : la cause change, et « Actualiser » est proposé »
- `req-102#ac3` « Une cause inconnue n'est pas devinée »
- `req-102#ac4` « Des mots simples, le détail technique à la demande »
- `req-102#ac5` « Un refus sans effet de bord »
- `req-102#ac6` « La lecture de la découverte échoue »
- `req-102#ac7` « Le même panneau pour tout membre »

## À préserver

- À ne pas modifier : l'activation technique de la conversation et les réglages du serveur, qui restent à `ftr-015`.
- À ne pas modifier : la conversation disponible, ses messages et son champ de saisie.
- Le texte de la cause et de ce qu'il y a à faire est un texte du produit : `prd#d54` ne s'y applique pas, et le front ne le tire d'aucune table de la méthode.

## Références

- sc-010#st42 — runtime éteint ; sc-010#st43 — activation incomplète ; sc-010#st44 — cause inconnue ; sc-010#st45 — détail technique ouvert
- sc-010 — identifiants `conversation-unavailable-cause`, `conversation-unavailable-action`, `conversation-unavailable-detail`, `conversation-unavailable-refresh`, `conversation-input`
- ftr-028#d4 — le panneau s'adresse à un product owner seul, en mots simples
- ftr-028#d5 — la cause est le champ `reason` de la découverte, sans nouveau champ
- ftr-028#d14 — `dependency-unavailable` est traitée comme une cause inconnue tant qu'elle n'est pas émise
- ftr-028#d15 — le même panneau pour tout membre
- architecture#d119 — une cause est une observation du back end, jamais un texte du front
- interface conversations (`conversations-v2.json`) — schéma Capabilities, champ `reason`
- `agf-studio-front:src/app/workspace/workspace.component.ts` — endroit où le panneau dit aujourd'hui « Les conversations ne sont pas disponibles dans ce profil. »
- `agf-studio-front:src/app/runtime/runtime-model.ts` — valeur de `reason` déjà lue et validée

## Décisions

- **d1** · 2026-11-05 · Passage au statut ready confirmé pour les stories de ftr-028 : Le titre dit ce qui existe ou fonctionne une fois la story terminée, et la description tient en une phrase. ; Le champ `requirements` n'est pas vide, ou la description dit pourquoi la story ne concerne que la livraison (migration, drapeau, mise en place). ; Les critères d'acceptation sont cités sous la forme `req-<nnn>#acN` (ils se résolvent dans les requirements liés, aucun n'est copié) ou sont des vérifications propres à la story écrites en Gherkin français ; l'un des deux au moins existe. ; La story est une tranche qu'une seule session peut planifier et terminer, et chaque critère est vérifiable sans avoir écrit le code. ; Chaque hypothèse est tranchée avec l'utilisateur ou gardée comme une décision étiquetée `[hypothèse]`. ; La checklist est validée.
  - Raison : confirmé par analyst (délégation du product owner, 2026-11-05)
  - Décidé par : analyst (délégation du product owner, 2026-11-05)
- **d3** · 2026-11-06 · Preuves et exceptions pour le passage à done. [observé] Front (agf-studio-front, commits 411698b, c8b2886 et fef6add, fusionnés en c89458b) : req-102#ac1 à #ac7 prouvés par des tests purs dans src/app/shared/conversation-unavailable.component.spec.ts et par des tests d'intégration dans conversation-profiles.spec.ts (la cause `reason` pilote le panneau ; « Actualiser » fait une seule nouvelle requête des capacités ; l'adresse durable /vaults/{coffre}/conversations/{conversation} affiche le panneau ; un seul panneau par onglet de conversation). Portes sur main après la fusion : profil compact 1508 tests, profil large 13, ci/lint 0, ci/build 0 (bundle initial 1,01 Mo). Revue indépendante R6 : corriger d'abord puis fusionner après fef6add ; le P1 (adresse durable) et le P2 (un seul panneau à la fois) sont fermés. Conception : composant app-conversation-unavailable dans src/app/shared/ (ESLint interdit runtime/ vers workspace/) ; causes : runtime-disabled = désactivée sur ce serveur, sans actualisation ; activation-incomplete = actualisation proposée ; toute autre valeur = « La conversation n'est pas disponible pour le moment. » ; échec de lecture = état illisible. Exceptions acceptées [déclaré] : [hypothèse] le détail replié nomme le réglage serveur agf-studio.runtime / local-full, pris du RuntimeV2Controller du back (aucun artefact ne relie runtime-disabled à ce réglage ; ARCHITECTURE.md:159 le nomme) ; les textes d'action sont la formulation du builder, au designer UX de les confirmer ; le profil éphémère à l'adresse durable affiche encore « Les conversations durables ne sont pas disponibles dans ce profil. » (runtime-workspace.service.ts:286, hors de req-102#ac1 à #ac7, suite du P2 de R6) ; le runtime-notice du traceur de diagnostic affiche encore les avis du store (P3).
  - Raison : Passage à done après fusion de front c89458b sur main, après revue indépendante R6 ; remplace sty-126#d2, dont le chemin d'adresse portait des marqueurs que la règle de texte à remplir refuse.
  - Remplace : sty-126#d2
  - Décidé par : analyst (délégation du product owner, 2026-11-06)
_1 décision remplacée, voir l'historique._

- **d4** · 2026-11-06 · Passage au statut done confirmé : Chaque critère cité et chaque vérification propre à la story a été vérifié, ou une exception acceptée est enregistrée dans une décision. ; La story n'est jamais remise au goût d'un template plus récent une fois `done`.
  - Raison : confirmé par analyst (délégation du product owner, 2026-11-06)
  - Décidé par : analyst (délégation du product owner, 2026-11-06)
