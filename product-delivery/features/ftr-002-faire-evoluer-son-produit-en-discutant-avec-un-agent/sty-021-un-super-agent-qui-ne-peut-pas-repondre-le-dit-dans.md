---
id: sty-021
type: story
title: "Un super agent qui ne peut pas répondre le dit dans la conversation en nommant la cause"
status: ready
template_version: 4
requirements: [req-029, req-056]
depends_on: [sty-020]
role: builder
repositories: [agf-studio-back, agf-studio-front]
---

# sty-021 · Un super agent qui ne peut pas répondre le dit dans la conversation en nommant la cause

## Description

Quand le harnais ne peut pas ouvrir une session, l'utilisateur lit la cause dans la conversation et garde l'artefact lisible, vers `req-029#ac3` et la seconde phrase de `req-056`.

## Critères d'acceptation

- `req-029#ac3`
- `req-056` — le cas où le harnais ne peut pas ouvrir une session

1. **Chaque cause d'échec est nommée** (`sty-021#c1`)
   **Étant donné** une session qui ne s'ouvre pas pour l'une de ces causes : politique de l'organisation, modèle refusé, Copilot CLI absent
   **Quand** l'utilisateur envoie un message
   **Alors** la conversation dit laquelle de ces causes s'applique
   **Et** aucun message technique brut n'est affiché
2. **L'échec ne laisse aucun conteneur ni aucun changement** (`sty-021#c2`)
   **Étant donné** une session qui ne s'ouvre pas
   **Quand** l'échec est affiché
   **Alors** aucun conteneur de session ne reste lancé pour cette conversation
   **Et** aucun changement n'est proposé

## Références

- adr-083 — un conteneur par session d'agent (la version locale suit encore la règle remplacée telle qu'écrite : ARCHITECTURE.md, Écarts)
- `sc-010`
- `sc-001#st4` — lecture en échec, hors cas décrits (formulation non décrite par les sources)

## Décisions

- **d1** · 2026-10-21 · The title says what exists or works when the story is done, and the description is one sentence.
  - Raison : Revue de spécification de ftr-002 (ftr-002#d6) : ligne de gate confirmée par le rôle reviewer.
  - Décidé par : reviewer
- **d2** · 2026-10-21 · `requirements` is not empty, or the description says why the story is delivery-only (migration, flag, set-up).
  - Raison : Revue de spécification de ftr-002 (ftr-002#d6) : ligne de gate confirmée par le rôle reviewer.
  - Décidé par : reviewer
- **d3** · 2026-10-21 · Acceptance criteria are cited as `req-<nnn>#acN` (they resolve in the linked requirements, none is copied) or are story-only checks written in French Gherkin; at least one of the two exists.
  - Raison : Revue de spécification de ftr-002 (ftr-002#d6) : ligne de gate confirmée par le rôle reviewer.
  - Décidé par : reviewer
- **d4** · 2026-10-21 · Each assumption is an open question offered to the user; no blocking question is open; every reference resolves.
  - Raison : Revue de spécification de ftr-002 (ftr-002#d6) : ligne de gate confirmée par le rôle reviewer.
  - Décidé par : reviewer
- **d5** · 2026-10-21 · The story is one slice that a single working session can plan and finish, and each criterion is checkable without having written the code.
  - Raison : Revue de spécification de ftr-002 (ftr-002#d6) : ligne de gate confirmée par le rôle reviewer.
  - Décidé par : reviewer
- **d6** · 2026-10-21 · The checklist passes, and for a story in a feature, the feature is not `dropped`.
  - Raison : Revue de spécification de ftr-002 (ftr-002#d6) : ligne de gate confirmée par le rôle reviewer.
  - Décidé par : reviewer
- **d7** · 2026-10-23 · Verdict global : bon — revue de spécification de ftr-002 (ftr-002#d23) : la story tient, ses critères se vérifient sans le code et suivent le contrat conversations ; il ne reste que des références périmées, constat faible.
  - Raison : Revue de spécification de l'usine, exécution headless par le rôle reviewer, le 2026-10-23.
  - Décidé par : reviewer
- **d8** · 2026-10-23 · Passage au statut ready confirmé pour les stories de ftr-002 : Le titre dit ce qui existe ou fonctionne une fois la story terminée, et la description tient en une phrase. ; Le champ `requirements` n'est pas vide, ou la description dit pourquoi la story ne concerne que la livraison (migration, drapeau, mise en place). ; Les critères d'acceptation sont cités sous la forme `req-<nnn>#acN` (ils se résolvent dans les requirements liés, aucun n'est copié) ou sont des vérifications propres à la story écrites en Gherkin français ; l'un des deux au moins existe. ; La story est une tranche qu'une seule session peut planifier et terminer, et chaque critère est vérifiable sans avoir écrit le code. ; Chaque hypothèse est tranchée avec l'utilisateur ou gardée comme une décision étiquetée `[hypothèse]`. ; La checklist est validée.
  - Raison : confirmé par reviewer
  - Décidé par : reviewer
