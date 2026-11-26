---
id: sty-022
type: story
title: "Le super agent écrit l'artefact demandé par le skill d'agf-method dans le worktree de la conversation"
status: done
template_version: 1
requirements: [req-048, req-056]
depends_on: [sty-020]
role: builder
repositories: [agf-studio-back]
---

# sty-022 · Le super agent écrit l'artefact demandé par le skill d'agf-method dans le worktree de la conversation

## Description

Quand l'utilisateur demande un artefact, le super agent prend la voix de l'agent concerné et exécute le skill d'agf-method qui couvre ce type, sans approbation d'outil à la main, dans le worktree de la conversation, vers `req-048#ac1` et les points (3) et (4) du seuil de `req-056`.

## Critères d'acceptation

- `req-048#ac1`
- `req-056` — les points (3) et (4) du seuil : l'écriture par le skill sans approbation à la main, et aucun fichier du vault écrit par le code d'agf-studio

1. **Le worktree de la conversation est créé sur sa propre branche** (`sty-022#c1`)
   **Étant donné** une nouvelle conversation de l'espace
   **Quand** sa session s'ouvre
   **Alors** un worktree du vault existe pour cette conversation, sur une branche qui lui est propre
   **Et** la branche principale du vault est inchangée
2. **L'agent ne commit pas, le back end ne commit que ce que l'utilisateur approuve** (`sty-022#c2`)
   **Étant donné** un tour de l'agent qui a écrit un artefact dans le worktree
   **Quand** le tour se termine, puis que l'utilisateur approuve la relecture des changements indexés
   **Alors** le tour s'est terminé sans aucun commit et les fichiers écrits attendaient dans le worktree
   **Et** le back end crée sur la branche de la conversation un seul commit, celui de l'instantané relu, avec l'identité configurée de l'utilisateur
   **Et** l'agent n'a fait aucun commit lui-même
3. **Aucun appel d'outil n'attend une approbation à la main** (`sty-022#c3`)
   **Étant donné** une demande d'écriture d'artefact
   **Quand** l'agent exécute le skill et ses commandes `uv run agf-method/scripts/…`
   **Alors** aucun appel d'outil de la session n'attend l'approbation d'une personne

## À préserver

- À ne pas modifier : la branche principale du vault, que seule la fin de workflow « Terminer et publier » change (sty-024).

## Références

- adr-007 — le code d'agf-studio n'écrit jamais un artefact
- adr-024 — le back end fait les commits (la version locale suit encore la règle remplacée telle qu'écrite : ARCHITECTURE.md, Écarts)
- adr-025 — l'identité des commits en profil local (la version locale suit encore la règle remplacée telle qu'écrite : ARCHITECTURE.md, Écarts)
- adr-020 — le super agent prend la voix des autres agents
- spk-001 — la politique d'approbation des outils retenue
- ftr-002#q4 — politique d'approbation automatique des outils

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
- **d9** · 2026-10-23 · Verdict global : bon — septième revue de spécification de ftr-002 (ftr-002#d32), après le passage des références à adr-025 et adr-007 : les références se résolvent sur des adr accepted et sty-022#c2 suit l'identité de la configuration git du poste d'adr-025, reprise par adr-025 ; ftr-002#q4 reste une référence périmée (faible).
  - Raison : Revue de spécification de l'usine, exécution headless par le rôle reviewer, le 2026-10-23.
  - Décidé par : reviewer
- **d10** · 2026-11-01 · Amendé le 2026-11-01 sur décision du product owner (rapport 50, option « amender ») : le critère décrit la règle locale que les adr-024 à 087 laissent en vigueur sur le poste (relecture indexée, approbation d'un commit, « Terminer et publier » avec push vers origin, identité configurée, un conflit abandonne la fusion et libère la conversation) ; la moitié plateforme passe à la tranche plateforme de ftr-002. c2 : l'agent ne commit pas, le back end ne commit que ce que l'utilisateur approuve, avec l'identité configurée ; la Limites suit.
  - Raison : L'audit des statuts (rapport 38) montre que le code livré est la tranche locale, relue et testée ; les critères d'origine décrivaient un autre parcours.
  - Décidé par : analyst
- **d11** · 2026-11-01 · Preuves et exceptions pour le passage à done. [observé] c1 : LocalChatTest#real_worktree_no_commit_split_mask_replay_and_retry et LocalGit.create (worktree et branche propres, branche principale inchangée) ; c2 : le tour se termine sans commit (LocalChat.finish vérifie que la tête n'a pas bougé, LocalChatTest) et le commit unique de l'instantané relu est créé à l'approbation avec l'identité configurée (req-088, sty-085 done) ; c3 : HeadlessPermissionPolicyTest. Back main 35c10fd, 688 tests verts. Exception acceptée [déclaré] : req-048#ac1 (le skill écrit un artefact qui passe le contrôle) n'a pas de preuve automatisée en conditions réelles ; elle est portée par sty-086#c4, la démonstration réelle.
  - Raison : Enregistre les preuves et les exceptions demandées pour confirmer le passage à done.
  - Décidé par : analyst
- **d12** · 2026-11-01 · Passage au statut done confirmé : Chaque critère cité et chaque vérification propre à la story a été vérifié, ou une exception acceptée est enregistrée dans une décision. ; La story n'est jamais remise au goût d'un template plus récent une fois `done`.
  - Raison : confirmé par analyst (mandat du product owner, après audit 38 et amendement de la story)
  - Décidé par : analyst (mandat du product owner, après audit 38 et amendement de la story)
