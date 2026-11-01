---
id: sty-016
type: story
title: "Le diff en ligne compare deux versions"
status: done
template_version: 3
requirements: [req-025]
depends_on: [sty-007, sty-015, sty-032]
role: builder
repositories: [agf-studio-back, agf-studio-front]
---

# sty-016 · Le diff en ligne compare deux versions

## Description

Un product owner choisit deux versions dans l'historique d'un artefact et lit leur diff en ligne, avec les passages ajoutés et retirés dans le texte de l'artefact et aucun signe de git.

## Critères d'acceptation

- `req-025#ac1`
- `req-025#ac2`
- `req-025#ac3`
- `req-025#ac4` — le changement de statut seul ; les autres champs du frontmatter attendent la réponse à `ftr-003#q1`
- `req-025#ac5`

## Limites

- À ne pas modifier : la liste des modifications de l'artefact.

## Références

- adr-096 — le diff s'envoie au front mot à mot, l'auteur tel que git l'enregistre
- contrat artifact-diff (`artifact-diff.yaml`) — diff entre deux versions
- `sc-006`, `sc-006#st2`, `sc-006#st5`, `design#cp6`, `design#cp14`

## Décisions

- **d1** · 2026-10-21 · The title says what exists or works when the story is done, and the description is one sentence.
  - Raison : Revue de conception de ftr-003 (ftr-003#d5) : la ligne tient pour cette story.
  - Décidé par : reviewer
- **d2** · 2026-10-21 · `requirements` is not empty, or the description says why the story is delivery-only (migration, flag, set-up).
  - Raison : Revue de conception de ftr-003 (ftr-003#d5) : la ligne tient pour cette story.
  - Décidé par : reviewer
- **d3** · 2026-10-21 · Acceptance criteria are cited as `req-<nnn>#acN` (they resolve in the linked requirements, none is copied) or are story-only checks written in French Gherkin; at least one of the two exists.
  - Raison : Revue de conception de ftr-003 (ftr-003#d5) : la ligne tient pour cette story.
  - Décidé par : reviewer
- **d4** · 2026-10-21 · Each assumption is an open question offered to the user; no blocking question is open; every reference resolves.
  - Raison : Revue de conception de ftr-003 (ftr-003#d5) : la ligne tient pour cette story.
  - Décidé par : reviewer
- **d5** · 2026-10-21 · The checklist passes, and for a story in a feature, the feature is not `dropped`.
  - Raison : Revue de conception de ftr-003 (ftr-003#d5) : la ligne tient pour cette story.
  - Décidé par : reviewer
- **d6** · 2026-10-21 · The story is one slice that a single working session can plan and finish, and each criterion is checkable without having written the code.
  - Raison : Revue de conception de ftr-003 (ftr-003#d10) : le contrat revu par l architecte porte ce que les critères demandent, la ligne tient pour cette story.
  - Décidé par : reviewer
- **d7** · 2026-10-21 · Passage au statut ready confirmé pour les stories de ftr-003 : Le titre dit ce qui existe ou fonctionne une fois la story terminée, et la description tient en une phrase. ; Le champ `requirements` n'est pas vide, ou la description dit pourquoi la story ne concerne que la livraison (migration, drapeau, mise en place). ; Les critères d'acceptation sont cités sous la forme `req-<nnn>#acN` (ils se résolvent dans les requirements liés, aucun n'est copié) ou sont des vérifications propres à la story écrites en Gherkin français ; l'un des deux au moins existe. ; La story est une tranche qu'une seule session peut planifier et terminer, et chaque critère est vérifiable sans avoir écrit le code. ; Chaque hypothèse est une question ouverte proposée à l'utilisateur ; aucune question bloquante n'est ouverte ; chaque référence se résout. ; La checklist est validée, et pour une story d'une feature, la feature n'est pas `dropped`.
  - Raison : confirmé par coordinateur (délégation du product owner, 2026-10-21)
  - Décidé par : coordinateur (délégation du product owner, 2026-10-21)
- **d8** · 2026-10-21 · La question q1 est répondue par experience#d5 : sc-006 porte les identifiants de test artifact-history-diff-status (groupe) et artifact-history-diff-status-badge (pastille). La story cite adr-096, l'ADR en vigueur sur l'historique et le diff, dont la règle du diff mot à mot est inchangée. Le scénario TC-sty-016-04 est à réécrire sur ces identifiants par le tester au prochain run, en retour en conception. La story repasse ready pour que la factory reprenne ses branches sty-016 (back et acceptance) après la migration du vault.
  - Raison : Le retour en conception 1 du run du 2026-10-21 n'a rien changé faute d'identifiant de test dans l'expérience ; le coordinateur a arrêté le run et posé q1 au ux, répondue par le product owner (experience#d5).
  - Décidé par : coordinateur (délégation du product owner, 2026-10-21)
- **d9** · 2026-10-21 · Passage au statut ready confirmé : Le titre dit ce qui existe ou fonctionne une fois la story terminée, et la description tient en une phrase. ; Le champ `requirements` n'est pas vide, ou la description dit pourquoi la story ne concerne que la livraison (migration, drapeau, mise en place). ; Les critères d'acceptation sont cités sous la forme `req-<nnn>#acN` (ils se résolvent dans les requirements liés, aucun n'est copié) ou sont des vérifications propres à la story écrites en Gherkin français ; l'un des deux au moins existe. ; La story est une tranche qu'une seule session peut planifier et terminer, et chaque critère est vérifiable sans avoir écrit le code. ; Chaque hypothèse est une question ouverte proposée à l'utilisateur ; aucune question bloquante n'est ouverte ; chaque référence se résout. ; La checklist est validée, et pour une story d'une feature, la feature n'est pas `dropped`.
  - Raison : confirmé par coordinateur (délégation du product owner, 2026-10-21)
  - Décidé par : coordinateur (délégation du product owner, 2026-10-21)
- **d10** · 2026-10-22 · Revue du code : passed au tour 2 (run code-reviewer-1c310208) : Réussi. Retours du tour 1 : F1 corrigé, F2 corrigé, F3 non corrigé (il reste mineur). Un seul retour nouveau, mineur : l'historique compare l'arbre entier de chaque commit à celui de son parent pour suivre les renommages, ce qui coûte cher.
  - Raison : Every cited criterion and every story-only check has been verified, or an accepted exception is recorded as a decision. | The story is never reshaped to a newer template once `done`.
  - Décidé par : reviewer
- **d11** · 2026-10-22 · Passage au statut done confirmé : Chaque critère cité et chaque vérification propre à la story a été vérifié, ou une exception acceptée est enregistrée dans une décision. ; La story n'est jamais remise au goût d'un template plus récent une fois `done`.
  - Raison : confirmé par reviewer
  - Décidé par : reviewer

## Questions ouvertes

## Trace

- 2026-10-21 · sandbox-product-20261021t220645z-ftr-003-build-sty-016/build-10 · agf-studio-acceptance@01bfdba61433ae9f8e0bf943b866619b8d3c370f, agf-studio-back@4df2164883f85df7f08b4800c40879ff1d92b6f9, agf-studio-front@ca9d97cdb588dbd7a9ef5e6014502146501986bd · build passed, unit passed, contract passed, accessibility passed, acceptance passed
