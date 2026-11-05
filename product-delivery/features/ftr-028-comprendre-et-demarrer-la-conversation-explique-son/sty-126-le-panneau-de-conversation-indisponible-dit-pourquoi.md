---
id: sty-126
type: story
title: "Le panneau de conversation indisponible dit pourquoi et quoi faire"
status: in-progress
template_version: 4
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

## Limites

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
