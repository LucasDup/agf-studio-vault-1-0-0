---
id: sty-025
type: story
title: "Un conflit ou une erreur du contrôle de cohérence bloque la fusion et la conversation dit pourquoi"
status: ready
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

1. **L'agent tente de résoudre le conflit avant de bloquer** (`sty-025#c1`)
   **Étant donné** une conversation en conflit avec la branche principale du vault
   **Quand** un participant clique « OK »
   **Alors** l'agent tente de résoudre le conflit dans le worktree de la conversation
   **Et** le blocage n'est dit qu'après cet essai
   **Et** si l'agent a résolu le conflit, la fusion s'arrête `bloquee` avec la cause `conflict-resolved` : rien n'est fusionné
   **Et** la conversation montre en diff le contenu résolu, à relire
   **Et** les changements ne sont fusionnés qu'après un nouveau « OK » sur ce contenu
2. **Une conversation bloquée reste ouverte et corrigeable** (`sty-025#c2`)
   **Étant donné** une fusion bloquée par un identifiant en double
   **Quand** le participant demande à l'agent de corriger l'identifiant
   **Alors** les changements corrigés sont proposés de nouveau et un nouveau « OK » est possible

## Limites

- À ne pas modifier : la branche principale du vault, qui reste telle qu'elle était après un blocage.

## Références

- adr-086 — un identifiant en double ou une erreur du contrôle bloque la fusion (la version locale suit encore la règle remplacée telle qu'écrite : ARCHITECTURE.md, Écarts)
- adr-084 — la fusion se fait dans le clone de l'espace (la version locale suit encore la règle remplacée telle qu'écrite : ARCHITECTURE.md, Écarts)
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
- **d9** · 2026-10-23 · Verdict global : excellent — seconde passe de la revue de spécification de ftr-002, sur la correction sty-025#d8 : req-050#ac4 est cité et sty-025#c1 dit l'arrêt `bloquee` avec la cause `conflict-resolved` (présente dans conversations.yaml), le diff du contenu résolu et le nouveau « OK » (ftr-002#d10) ; le constat élevé est levé. Restent deux constats faibles : la description dit « les trois critères de req-050 » alors que quatre sont cités, et la référence ftr-002#q1, répondue, est à remplacer par ftr-002#d10.
  - Raison : Revue de spécification de l'usine, seconde passe après la correction, exécution headless par le rôle reviewer, le 2026-10-23 (lentilles critique et cas limites).
  - Décidé par : reviewer
- **d10** · 2026-10-23 · Passage au statut ready confirmé pour les stories de ftr-002 : Le titre dit ce qui existe ou fonctionne une fois la story terminée, et la description tient en une phrase. ; Le champ `requirements` n'est pas vide, ou la description dit pourquoi la story ne concerne que la livraison (migration, drapeau, mise en place). ; Les critères d'acceptation sont cités sous la forme `req-<nnn>#acN` (ils se résolvent dans les requirements liés, aucun n'est copié) ou sont des vérifications propres à la story écrites en Gherkin français ; l'un des deux au moins existe. ; La story est une tranche qu'une seule session peut planifier et terminer, et chaque critère est vérifiable sans avoir écrit le code. ; Chaque hypothèse est tranchée avec l'utilisateur ou gardée comme une décision étiquetée `[hypothèse]`. ; La checklist est validée.
  - Raison : confirmé par reviewer
  - Décidé par : reviewer
