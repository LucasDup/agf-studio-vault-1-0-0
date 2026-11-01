---
id: sty-025
type: story
title: "Un conflit ou une erreur du contrôle de cohérence bloque la fusion et la conversation dit pourquoi"
status: done
template_version: 4
requirements: [req-050]
depends_on: [sty-024]
role: builder
repositories: [agf-studio-back, agf-studio-front]
---

# sty-025 · Un conflit ou une erreur du contrôle de cohérence bloque la fusion et la conversation dit pourquoi

## Description

Quand « OK » ne peut pas aboutir, le participant lit la cause dans la conversation et rien n'est fusionné, vers les trois critères de `req-050`.

## Critères d'acceptation

- `req-050#ac1`
- `req-050#ac2`
- `req-050#ac3`
- `req-050#ac4`

1. **Un conflit arrête la fusion sans demander à l'agent de le résoudre** (`sty-025#c1`)
   **Étant donné** une conversation en conflit avec la branche principale du vault, à la synchronisation ou à la fusion de « Terminer et publier »
   **Quand** le participant demande « Terminer et publier »
   **Alors** l'agent n'est pas sollicité pour résoudre le conflit
   **Et** seule la tentative de fusion en cours est abandonnée, sans supprimer les commits de la conversation
   **Et** la conversation dit la phase, l'erreur et les chemins en conflit, sans secret
   **Et** rien n'est fusionné ni poussé
2. **Une conversation bloquée est libérée et reste corrigeable** (`sty-025#c2`)
   **Étant donné** une fin de workflow arrêtée par un conflit, ou par un identifiant en double trouvé par le contrôle de cohérence
   **Quand** l'arrêt est dit dans la conversation
   **Alors** la conversation est libérée et reste ouverte
   **Et** le participant peut demander à l'agent de corriger, et les changements corrigés sont à relire et à approuver comme un nouveau commit
   **Et** « Terminer et publier » est de nouveau possible

## Limites

- À ne pas modifier : la branche principale du vault, qui reste telle qu'elle était après un blocage.

## Références

- adr-024 — un identifiant en double ou une erreur du contrôle bloque la fusion (la version locale suit encore la règle remplacée telle qu'écrite : ARCHITECTURE.md, Écarts)
- adr-024 — la fusion se fait dans le clone de l'espace (la version locale suit encore la règle remplacée telle qu'écrite : ARCHITECTURE.md, Écarts)
- contrat conversation-review (`conversations.yaml`) — la réponse de « OK » dit ce qui bloque
- `sc-014`
- ftr-002#q1 — nouveau « OK » après une résolution de conflit par l'agent
- architecture#q27 — résolution d'un conflit sans casser le frontmatter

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
- **d5** · 2026-10-23 · Verdict global : faible — revue de spécification de ftr-002 (ftr-002#d23) : la story ne cite pas req-050#ac4, critère de son propre requirement, et sty-025#c1 fait résoudre le conflit par l'agent sans dire que la fusion s'arrête avec conflict-resolved et attend un nouveau « OK » (ftr-002#d10) : un contenu non relu pourrait être fusionné (critique) ; ftr-002#q1, répondue par ftr-002#d10, est encore citée (faible).
  - Raison : Revue de spécification de l'usine, exécution headless par le rôle reviewer, le 2026-10-23 ; transition.py rend req-050#ac4 sans story.
  - Décidé par : reviewer
- **d6** · 2026-10-23 · Verdict global : faible — revue de spécification de ftr-002 (ftr-002#d25), story inchangée depuis sty-025#d5 : req-050#ac4, critère de son propre requirement, n'est pas cité, et sty-025#c1 fait résoudre le conflit par l'agent sans dire que la fusion s'arrête avec conflict-resolved et attend un nouveau « OK » sur le contenu résolu (ftr-002#d10) (élevé) ; ftr-002#q1, répondue par ftr-002#d10, est encore citée (faible).
  - Raison : Revue de spécification de l'usine, exécution headless par le rôle reviewer, le 2026-10-23.
  - Décidé par : reviewer
- **d7** · 2026-10-23 · Verdict global : faible — revue de spécification de ftr-002, story inchangée depuis sty-025#d6 : req-050#ac4, critère de son propre requirement, n'est pas cité, et sty-025#c1 fait résoudre le conflit par l'agent sans dire que la fusion s'arrête avec conflict-resolved et attend un nouveau « OK » sur le contenu résolu (ftr-002#d10) (élevé) ; ftr-002#q1, répondue par ftr-002#d10, est encore citée (faible).
  - Raison : Revue de spécification de l'usine, exécution headless par le rôle reviewer, le 2026-10-23.
  - Décidé par : reviewer
- **d8** · 2026-10-23 · [déclaré] req-050#ac4 (un nouveau « OK » après une résolution de conflit par l'agent) est cité par la story, et sty-025#c1 dit que la fusion s'arrête `bloquee` avec la cause `conflict-resolved`, que le contenu résolu est montré en diff à relire, et que rien n'est fusionné avant un nouveau « OK » sur ce contenu (ftr-002#d10).
  - Raison : Correction de la revue de spécification de ftr-002 (ftr-002#d25 et ftr-002#d26) : req-050#ac4 n'est cité par aucune story et sty-025#c1 ne dit pas l'arrêt conflict-resolved.
  - Décidé par : exécution headless
- **d9** · 2026-10-23 · Verdict global : excellent — seconde passe de la revue de spécification de ftr-002, sur la correction sty-025#d8 : req-050#ac4 est cité et sty-025#c1 dit l'arrêt `bloquee` avec la cause `conflict-resolved` (présente dans conversations.yaml), le diff du contenu résolu et le nouveau « OK » (ftr-002#d10) ; le constat élevé est levé. Restent deux constats faibles : la description dit « les quatre critères de req-050 » alors que quatre sont cités, et la référence ftr-002#q1, répondue, est à remplacer par ftr-002#d10.
  - Raison : Revue de spécification de l'usine, seconde passe après la correction, exécution headless par le rôle reviewer, le 2026-10-23 (lentilles critique et cas limites).
  - Décidé par : reviewer
- **d10** · 2026-10-23 · Passage au statut ready confirmé pour les stories de ftr-002 : Le titre dit ce qui existe ou fonctionne une fois la story terminée, et la description tient en une phrase. ; Le champ `requirements` n'est pas vide, ou la description dit pourquoi la story ne concerne que la livraison (migration, drapeau, mise en place). ; Les critères d'acceptation sont cités sous la forme `req-<nnn>#acN` (ils se résolvent dans les requirements liés, aucun n'est copié) ou sont des vérifications propres à la story écrites en Gherkin français ; l'un des deux au moins existe. ; La story est une tranche qu'une seule session peut planifier et terminer, et chaque critère est vérifiable sans avoir écrit le code. ; Chaque hypothèse est tranchée avec l'utilisateur ou gardée comme une décision étiquetée `[hypothèse]`. ; La checklist est validée.
  - Raison : confirmé par reviewer
  - Décidé par : reviewer
- **d11** · 2026-11-01 · Amendé le 2026-11-01 sur décision du product owner (rapport 50, option « amender ») : le critère décrit la règle locale que les adr-024 à 087 laissent en vigueur sur le poste (relecture indexée, approbation d'un commit, « Terminer et publier » avec push vers origin, identité configurée, un conflit abandonne la fusion et libère la conversation) ; la moitié plateforme passe à la tranche plateforme de ftr-002. c1 et c2 : un conflit arrête la fusion sans solliciter l'agent ; une conversation bloquée est libérée et reste corrigeable ; la description cite les quatre critères de req-050.
  - Raison : L'audit des statuts (rapport 38) montre que le code livré est la tranche locale, relue et testée ; les critères d'origine décrivaient un autre parcours.
  - Décidé par : analyst
- **d12** · 2026-11-01 · Preuves et exceptions pour le passage à done. [observé] c1 : LocalEvolutionGitTest#conflictAbortsOnlyOwnedMergeAndCallsPointOnce (la tentative de fusion possédée est abandonnée, les commits sont gardés, rien n'est fusionné ni poussé) ; LocalEvolutionWorkflowTest#a_real_conflict_returns_phase_code_and_paths_without_asking_the_agent_and_frees_the_conversation (HTTP : code conflict, phase merging, chemins en conflit, aucun secret, l'agent n'a reçu ni open ni send) ; front end-of-workflow.spec.ts (« Conflit pendant la fusion », chemins, aucun détail brut). c2 : le même test HTTP libère la conversation ; un identifiant en double trouvé par le vrai contrôle d'agf-method après la fusion arrête la fin, annule la fusion locale, libère la conversation puis publie une fois corrigé (LocalEvolutionWorkflowTest#a_duplicate_id_found_by_the_real_check_after_the_merge_stops_the_end_frees_the_chat_and_publishes_once_corrected, relu en revue 57, mutations détectées) ; front : blocked puis nouvelle approbation puis publication (spec G8). Back main 77f00c8 (718 tests), front main bd584ba (443 specs). Exceptions acceptées [déclaré] : req-050#ac4 (le super agent résout le conflit, l'utilisateur approuve le contenu résolu) est la règle plateforme (adr-024, adr-024) et part dans ftr-014 ; sur le poste la fusion s'arrête sans solliciter l'agent ; les phrases du bandeau (« Conflit pendant la fusion… », « Arrêt à l'étape… ») sont des hypothèses d'EXPERIENCE.md à confirmer ; la fin de workflow reste bloquée sur ce poste par la version de la méthode figée à 0.11.0 (rapport 59).
  - Raison : Enregistre les preuves et les exceptions demandées pour confirmer le passage à done.
  - Décidé par : analyst
- **d13** · 2026-11-01 · Passage au statut done confirmé : Chaque critère cité et chaque vérification propre à la story a été vérifié, ou une exception acceptée est enregistrée dans une décision. ; La story n'est jamais remise au goût d'un template plus récent une fois `done`.
  - Raison : confirmé par analyst (mandat du product owner, après audit 54, revue 57 et exceptions sty-025#d12)
  - Décidé par : analyst (mandat du product owner, après audit 54, revue 57 et exceptions sty-025#d12)
