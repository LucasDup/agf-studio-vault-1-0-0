---
id: sty-024
type: story
title: "« OK » fusionne les changements dans la branche principale du vault avec l'identité de celui qui clique"
status: ready
template_version: 4
requirements: [req-049]
depends_on: [sty-023]
role: builder
repositories: [agf-studio-back, agf-studio-front]
---

# sty-024 · « OK » fusionne les changements dans la branche principale du vault avec l'identité de celui qui clique

## Description

Un participant clique « OK » dans l'écran de relecture et retrouve les changements dans le vault de son espace, après le contrôle de cohérence, sans rien fusionner avant ce clic, vers `req-049#ac2` et `req-049#ac3`.

## Critères d'acceptation

- `req-049#ac2` — dans la tranche locale, le seul participant est l'utilisateur du poste ; la preuve avec un participant invité attend la tranche partagée (`ftr-002#q2`)
- `req-049#ac3`

1. **La branche principale est ramenée dans la conversation et le contrôle passe avant la fusion** (`sty-024#c1`)
   **Étant donné** une conversation aux changements valides, sans conflit ni identifiant en double
   **Quand** un participant clique « OK »
   **Alors** la branche principale du vault est ramenée dans la branche de la conversation et le contrôle de cohérence d'agf-method passe
   **Et** la branche de la conversation est fusionnée dans la branche principale du clone de l'espace
2. **La fusion se fait dans le clone du poste, sans push** (`sty-024#c2`)
   **Étant donné** le profil local, sans jeton GitLab
   **Quand** la fusion est faite
   **Alors** aucune branche ni aucun commit n'est poussé vers un remote
   **Et** la branche de la conversation est supprimée
3. **La page de l'artefact montre l'artefact fusionné** (`sty-024#c3`)
   **Étant donné** une conversation fusionnée par « OK »
   **Quand** l'utilisateur ouvre la page de l'artefact touché
   **Alors** la page montre le contenu fusionné, sans actualisation manuelle
4. **Deux « OK » en même temps ne se fusionnent pas ensemble** (`sty-024#c4`)
   **Étant donné** deux conversations de l'espace dont les participants cliquent « OK » au même moment
   **Quand** les deux fusions démarrent
   **Alors** une seule fusion tourne à la fois dans l'espace
   **Et** l'autre attend puis se fait avec la branche principale mise à jour
5. **Un diff qui contient un secret n'est pas commité et la conversation le dit** (`sty-024#c5`)
   **Étant donné** une conversation dont le diff contient le jeton de la session ou une valeur qui suit un motif de secret d'adr-051
   **Quand** le back end prépare le commit de la conversation
   **Alors** le diff est contrôlé contre le jeton de la session et les motifs de secrets d'adr-051 avant le commit
   **Et** le commit est refusé, sans fusion de ce diff
   **Et** la conversation dit quel fichier a été refusé et quel contrôle l'a refusé, sans afficher la valeur du secret

## Limites

- À ne pas modifier : les repositories de code, qui ne sont jamais écrits.

## Références

- adr-084 — seul le back end fait les commits et fusionne (la version locale suit encore la règle remplacée telle qu'écrite : ARCHITECTURE.md, Écarts)
- adr-086 — la branche principale est ramenée avant chaque fusion (la version locale suit encore la règle remplacée telle qu'écrite : ARCHITECTURE.md, Écarts)
- adr-087 — sans aucun credential qui ouvre le remote du vault, fusion dans le clone du poste, sans push (la version locale suit encore la règle remplacée telle qu'écrite : ARCHITECTURE.md, Écarts)
- contrat conversation-review (`conversations.yaml`) — route de « OK »
- `sc-014`
- ftr-002#q2 — preuve de l'identité avec un participant invité
- ftr-002#q1 — fusion après résolution d'un conflit par l'agent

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
- **d7** · 2026-10-23 · Verdict global : faible — revue de spécification de ftr-002 (ftr-002#d23) : aucun critère ne contrôle le diff contre le jeton de la session et les motifs de secrets d'adr-051 avant chaque commit, ni ne refuse un diff qui en contient un en le disant dans la conversation, exigé par ftr-002#d18 (critique) ; sty-024#c2 « aucun push » ne dit pas que, avec un jeton du vault, « OK » relit la branche distante et pousse (ftr-002#d21, req-059#ac12) (moyen) ; adr-053 et ftr-002#q1 sont des références périmées (faible).
  - Raison : Revue de spécification de l'usine, exécution headless par le rôle reviewer, le 2026-10-23.
  - Décidé par : reviewer
- **d8** · 2026-10-23 · Verdict global : faible — revue de spécification de ftr-002 (ftr-002#d25), story inchangée depuis sty-024#d7 : aucun critère ne contrôle le diff contre le jeton de la session et les motifs de secrets d'adr-051 avant chaque commit, ni ne refuse un tel diff en le disant dans la conversation (ftr-002#d18) (critique) ; sty-024#c2 « aucun push » ne tient pas compte d'un jeton du vault (ftr-002#d21, req-059#ac12) (moyen) ; adr-053 et ftr-002#q1 sont des références périmées (faible).
  - Raison : Revue de spécification de l'usine, exécution headless par le rôle reviewer, le 2026-10-23.
  - Décidé par : reviewer
- **d9** · 2026-10-23 · Verdict global : bon — revue de spécification de ftr-002 : sty-024#c5 contrôle désormais le diff contre le jeton de la session et les motifs de secrets d'adr-051 avant le commit, refuse un tel diff et le dit dans la conversation (ftr-002#d18), constat critique de sty-024#d8 corrigé ; reste sty-024#c2 « aucun push » qui ne tient pas compte d'un jeton du vault (ftr-002#d21, req-059#ac12) (moyen) ; adr-053 et ftr-002#q1 sont des références périmées (faible).
  - Raison : Revue de spécification de l'usine, exécution headless par le rôle reviewer, le 2026-10-23.
  - Décidé par : reviewer
- **d10** · 2026-10-23 · Passage au statut ready confirmé pour les stories de ftr-002 : Le titre dit ce qui existe ou fonctionne une fois la story terminée, et la description tient en une phrase. ; Le champ `requirements` n'est pas vide, ou la description dit pourquoi la story ne concerne que la livraison (migration, drapeau, mise en place). ; Les critères d'acceptation sont cités sous la forme `req-<nnn>#acN` (ils se résolvent dans les requirements liés, aucun n'est copié) ou sont des vérifications propres à la story écrites en Gherkin français ; l'un des deux au moins existe. ; La story est une tranche qu'une seule session peut planifier et terminer, et chaque critère est vérifiable sans avoir écrit le code. ; Chaque hypothèse est tranchée avec l'utilisateur ou gardée comme une décision étiquetée `[hypothèse]`. ; La checklist est validée.
  - Raison : confirmé par reviewer
  - Décidé par : reviewer
- **d11** · 2026-10-23 · Verdict global : bon — septième revue de spécification de ftr-002 (ftr-002#d32), après le passage de la référence d'adr-053 à adr-072 : sty-024#c2 « aucun push » se limite au profil « sans jeton GitLab » alors qu'adr-072, sa référence, fait pousser « OK » avec les credentials git du poste et ne garde la fusion sans push que sans aucun credential qui ouvre le remote du vault, dès la livraison de ftr-004 (moyen) ; sty-024#c5 ne contrôle le diff que contre le jeton de la session et les motifs d'adr-051, alors qu'adr-070, repris par adr-072, exige le contrôle contre tous les jetons du poste (moyen) ; ftr-002#q1 est une référence périmée (faible).
  - Raison : Revue de spécification de l'usine, exécution headless par le rôle reviewer, le 2026-10-23.
  - Décidé par : reviewer
