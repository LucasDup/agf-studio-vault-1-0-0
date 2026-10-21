---
id: sty-028
type: story
title: "La liste des conversations montre leur état et reprend une conversation abandonnée dont la rétention n'est pas échue"
status: draft
template_version: 3
requirements: [req-053]
depends_on: [sty-023]
role: builder
repositories: [agf-studio-back, agf-studio-front]
---

# sty-028 · La liste des conversations montre leur état et reprend une conversation abandonnée dont la rétention n'est pas échue

## Description

L'utilisateur voit ses conversations de l'espace avec leur état, reprend une conversation abandonnée sans « OK » et apprend quand sa rétention est échue, vers les trois critères de `req-053`.

## Critères d'acceptation

- `req-053#ac1`
- `req-053#ac2`
- `req-053#ac3`

1. **La durée de rétention est une valeur de configuration** (`sty-028#c1`)
   **Étant donné** une durée de rétention réglée dans la configuration du poste
   **Quand** une conversation abandonnée dépasse cette durée
   **Alors** elle est comptée comme échue
   **Et** changer la durée ne demande aucun changement de code

2. **Une conversation reprise retrouve ses messages et ses changements dans une nouvelle session** (`sty-028#c2`)
   **Étant donné** une conversation abandonnée, dont le conteneur de session a été détruit
   **Quand** l'utilisateur la reprend
   **Alors** une nouvelle session s'ouvre sur le worktree de la conversation
   **Et** les messages de la conversation sont affichés avec les changements proposés

## Références

- adr-048 — une branche abandonnée vit jusqu'à la fin de sa rétention
- adr-046 — le conteneur est détruit à la fin de la conversation
- contrat conversations (`conversations.yaml`) — liste et état d'une conversation
- `experience#sc16`
- jrn-013#q1 — durée de rétention non fixée
- ftr-002#q3 — fin d'une conversation et reprise du contexte

## Questions ouvertes

- **q1** · 2026-10-21 · open · Quelle est la durée de rétention d'une conversation abandonnée (jrn-013#q1) ? [hypothèse] : une valeur de configuration, sans valeur par défaut fixée par cette story ; les tests la règlent.
  - Posée par : exécution headless
  - Responsable : product owner d'agf-studio
  - Bloquante : non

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
