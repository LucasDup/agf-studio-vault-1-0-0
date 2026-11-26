---
id: sty-023
type: story
title: "Les changements proposés s'affichent en diff en ligne, un par artefact touché"
status: done
template_version: 1
requirements: [req-049]
depends_on: [sty-022, sty-019]
role: builder
repositories: [agf-studio-back, agf-studio-front]
---

# sty-023 · Les changements proposés s'affichent en diff en ligne, un par artefact touché

## Description

Un product owner ou un business analyst relit, dans l'écran de relecture de la conversation, les changements que l'agent propose, sans que la branche principale du vault change, vers `req-049#ac1`.

## Critères d'acceptation

- `req-049#ac1`

1. **La relecture montre les changements indexés avant tout commit, un diff par artefact touché** (`sty-023#c1`)
   **Étant donné** une conversation dont l'agent a modifié un artefact existant et créé un autre artefact
   **Quand** l'utilisateur demande la relecture
   **Alors** les changements du worktree sont indexés après le contrôle des secrets et montrés en diff, un par artefact touché
   **Et** l'artefact modifié montre ses passages ajoutés et retirés
   **Et** l'artefact créé est montré en entier comme ajouté
   **Et** la branche principale du vault est inchangée
2. **Une conversation sans changement n'a rien à relire** (`sty-023#c2`)
   **Étant donné** une conversation où l'agent n'a rien écrit
   **Quand** l'utilisateur demande la relecture
   **Alors** l'écran dit qu'il n'y a aucun changement à relire
   **Et** ni « Valider et enregistrer le commit » ni « Terminer et publier » ne peuvent être déclenchés

## À préserver

- À ne pas modifier : la branche principale du vault, qui ne change qu'à « Terminer et publier » (sty-024).

## Références

- adr-024 — la vue d'une conversation lit son worktree (la version locale suit encore la règle remplacée telle qu'écrite : ARCHITECTURE.md, Écarts)
- adr-017 — le diff est envoyé au front mot à mot
- contrat conversation-review (`conversations.yaml`) — lecture des changements proposés
- `sc-014`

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
- **d9** · 2026-11-01 · Amendé le 2026-11-01 sur décision du product owner (rapport 50, option « amender ») : le critère décrit la règle locale que les adr-024 à 087 laissent en vigueur sur le poste (relecture indexée, approbation d'un commit, « Terminer et publier » avec push vers origin, identité configurée, un conflit abandonne la fusion et libère la conversation) ; la moitié plateforme passe à la tranche plateforme de ftr-002. c1 et c2 : relecture des changements indexés, un diff par artefact touché ; aucun geste de commit ou de publication sans changement. Le diff local se calcule depuis le commit de création de la branche.
  - Raison : L'audit des statuts (rapport 38) montre que le code livré est la tranche locale, relue et testée ; les critères d'origine décrivaient un autre parcours.
  - Décidé par : analyst
- **d10** · 2026-11-01 · Preuves et exceptions pour le passage à done. [observé] c1 : GET /review et POST /staged-reviews (LocalEvolutionController), LocalCumulativeReviewTest, LocalEvolutionWorkflowTest (changements indexés, instantané relu), specs workflow.spec.ts et cumulative-review.spec.ts du front (un diff par artefact) ; c2 : back, LocalEvolutionGitTest et LocalEvolutionWorkflowTest (relecture vide : hasChanges faux, complete vrai), front change-review.component.html « Aucun changement à enregistrer. » et « Aucun changement approuvé ». Back main 35c10fd, front main a6492d2. Exceptions acceptées [déclaré] : la phrase de l'écran est « Aucun changement à enregistrer. » et non « à relire » ; le blocage des deux gestes sans changement est porté par l'absence de relecture indexée et par la désactivation du bouton de publication, sans spec dédiée à chaque bouton ; le diff local se calcule depuis le commit de création de la branche.
  - Raison : Enregistre les preuves et les exceptions demandées pour confirmer le passage à done.
  - Décidé par : analyst
- **d11** · 2026-11-01 · Passage au statut done confirmé : Chaque critère cité et chaque vérification propre à la story a été vérifié, ou une exception acceptée est enregistrée dans une décision. ; La story n'est jamais remise au goût d'un template plus récent une fois `done`.
  - Raison : confirmé par analyst (mandat du product owner, après audit 38 et amendement de la story)
  - Décidé par : analyst (mandat du product owner, après audit 38 et amendement de la story)
