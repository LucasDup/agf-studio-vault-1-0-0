---
id: sty-021
type: story
title: "Un super agent qui ne peut pas répondre le dit dans la conversation en nommant la cause"
status: done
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
- **d9** · 2026-11-01 · Preuves et exceptions pour le passage à done. [observé] c1 : OpenFailureCauseTest (chaînes réelles du rapport 51 : modèle refusé, CLI absent par chemin ou conteneur mort au lancement code 127/126, connexion refusée et hôte inconnu restent la cause générale), CopilotSdkAgentSessionAdapterTest (code nommé, aucun message ni jeton bruts, conteneur fermé une fois, aucune attente de réessai), DockerContainerEngineTest (code de sortie et fin de sortie expurgée), LocalChatTest (trois codes dans l'événement d'erreur, aucun texte brut) et la spec du front (une phrase par cause, aucun texte brut) ; vérification avec le jeton du product owner (rapport 51) : le message réel d'un modèle refusé est reconnu, un conteneur sans copilot est maintenant reconnu comme CLI absent. c2 : agent.close appelé, conteneur retiré, git status vide, rien de proposé (LocalChatTest). Back main 68ed6b5, front main bd584ba. Phrases confirmées par le product owner le 2026-11-01 [déclaré]. Exception acceptée [déclaré] : la cause « politique de l'organisation » reste une hypothèse, aucun texte d'erreur réel n'existe dans le SDK 1.0.25 ni le CLI 1.0.102 ; un modèle interdit par politique apparaîtrait probablement comme un modèle refusé ; à tester avec un compte dont l'organisation bloque Copilot. Exception : le lancement avec un réseau configuré ne vérifie pas que le processus est vivant, donc un conteneur mort s'y voit comme des connexions refusées répétées (cause générale).
  - Raison : Enregistre les preuves et les exceptions demandées pour confirmer le passage à done.
  - Décidé par : analyst
- **d10** · 2026-11-01 · Passage au statut done confirmé : Chaque critère cité et chaque vérification propre à la story a été vérifié, ou une exception acceptée est enregistrée dans une décision. ; La story n'est jamais remise au goût d'un template plus récent une fois `done`.
  - Raison : confirmé par analyst (mandat du product owner, phrases confirmées)
  - Décidé par : analyst (mandat du product owner, phrases confirmées)
