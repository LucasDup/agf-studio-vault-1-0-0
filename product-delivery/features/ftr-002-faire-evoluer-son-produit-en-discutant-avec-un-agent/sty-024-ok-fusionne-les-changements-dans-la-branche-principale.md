---
id: sty-024
type: story
title: "« Terminer et publier » fusionne les changements approuvés dans la branche principale du vault, la publie vers origin et porte l'identité configurée"
status: done
template_version: 1
requirements: [req-049]
depends_on: [sty-023]
role: builder
repositories: [agf-studio-back, agf-studio-front]
---

# sty-024 · « Terminer et publier » fusionne les changements approuvés dans la branche principale du vault, la publie vers origin et porte l'identité configurée

## Description

Un participant demande « Terminer et publier » dans l'écran de relecture et retrouve ses changements approuvés dans la branche principale du vault de son espace, publiée vers origin, après le contrôle de cohérence, sans rien fusionner avant cette demande, vers req-049#ac2 et req-049#ac3.

## Critères d'acceptation

- `req-049#ac2` — dans la tranche locale, le seul participant est l'utilisateur du poste ; la preuve avec un participant invité attend la tranche partagée (`ftr-002#q2`)
- `req-049#ac3`

1. **La branche principale est synchronisée, les changements sont fusionnés et le contrôle passe avant la publication** (`sty-024#c1`)
   **Étant donné** une conversation dont tous les changements sont approuvés en commits, sans conflit ni identifiant en double
   **Quand** le participant demande « Terminer et publier » sur la tête de branche qu'il a relue
   **Alors** le back end synchronise la branche principale du clone sur origin en avance rapide seule
   **Et** la branche de la conversation est fusionnée dans la branche principale
   **Et** le contrôle de cohérence d'agf-method passe sur les artefacts concernés
   **Et** la branche principale n'est poussée vers origin qu'après ce contrôle
2. **La fin de workflow publie par un push vers origin avec l'identité configurée** (`sty-024#c2`)
   **Étant donné** un origin et, pour une adresse https, le jeton de publication configuré côté back end, jamais dans le conteneur de session ni dans l'adresse du remote
   **Quand** la fusion est faite
   **Alors** la branche principale est poussée vers origin et le succès n'est annoncé qu'une fois prouvé que origin porte le résultat
   **Et** les commits portent l'identité configurée de l'utilisateur
   **Et** un push rejeté laisse le résultat local en place et annonce qu'il n'est pas publié, sans retour arrière destructeur
   **Et** le worktree propre de la conversation est retiré, sa branche conservée
3. **La page de l'artefact montre l'artefact fusionné** (`sty-024#c3`)
   **Étant donné** une conversation fusionnée par « OK »
   **Quand** l'utilisateur ouvre la page de l'artefact touché
   **Alors** la page montre le contenu fusionné, sans actualisation manuelle
4. **Deux publications en même temps ne se fusionnent pas ensemble** (`sty-024#c4`)
   **Étant donné** deux conversations de l'espace dont les participants demandent « Terminer et publier » au même moment
   **Quand** les deux fins de workflow démarrent
   **Alors** une seule fin de workflow tourne à la fois dans l'espace
   **Et** l'autre est refusée en disant qu'une publication est en cours, puis peut être redemandée
5. **Un diff qui contient un secret n'est pas commité et la conversation le dit** (`sty-024#c5`)
   **Étant donné** une conversation dont le diff contient le jeton de la session ou une valeur qui suit un motif de secret d'adr-019
   **Quand** le back end prépare le commit de la conversation
   **Alors** le diff est contrôlé contre le jeton de la session et les motifs de secrets d'adr-019 avant le commit
   **Et** le commit est refusé, sans fusion de ce diff
   **Et** la conversation dit quel fichier a été refusé et quel contrôle l'a refusé, sans afficher la valeur du secret
6. **Sans origin ou sans jeton de publication, la fin est refusée** (`sty-024#c6`)
   **Étant donné** aucun origin, ou une adresse https sans jeton de publication configuré
   **Quand** le participant demande « Terminer et publier »
   **Alors** la demande est refusée en disant ce qui manque
   **Et** rien n'est fusionné et aucun mode « local seul » n'est activé

## À préserver

- À ne pas modifier : les repositories de code, qui ne sont jamais écrits.

## Références

- adr-024 — seul le back end fait les commits et fusionne (la version locale suit encore la règle remplacée telle qu'écrite : ARCHITECTURE.md, Écarts)
- adr-024 — la branche principale est ramenée avant chaque fusion (la version locale suit encore la règle remplacée telle qu'écrite : ARCHITECTURE.md, Écarts)
- adr-025 — sans aucun credential qui ouvre le remote du vault, fusion dans le clone du poste, sans push (la version locale suit encore la règle remplacée telle qu'écrite : ARCHITECTURE.md, Écarts)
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
- **d7** · 2026-10-23 · Verdict global : faible — revue de spécification de ftr-002 (ftr-002#d23) : aucun critère ne contrôle le diff contre le jeton de la session et les motifs de secrets d'adr-019 avant chaque commit, ni ne refuse un diff qui en contient un en le disant dans la conversation, exigé par ftr-002#d18 (critique) ; sty-024#c2 « aucun push » ne dit pas que, avec un jeton du vault, « OK » relit la branche distante et pousse (ftr-002#d21, req-059#ac12) (moyen) ; adr-025 et ftr-002#q1 sont des références périmées (faible).
  - Raison : Revue de spécification de l'usine, exécution headless par le rôle reviewer, le 2026-10-23.
  - Décidé par : reviewer
- **d8** · 2026-10-23 · Verdict global : faible — revue de spécification de ftr-002 (ftr-002#d25), story inchangée depuis sty-024#d7 : aucun critère ne contrôle le diff contre le jeton de la session et les motifs de secrets d'adr-019 avant chaque commit, ni ne refuse un tel diff en le disant dans la conversation (ftr-002#d18) (critique) ; sty-024#c2 « aucun push » ne tient pas compte d'un jeton du vault (ftr-002#d21, req-059#ac12) (moyen) ; adr-025 et ftr-002#q1 sont des références périmées (faible).
  - Raison : Revue de spécification de l'usine, exécution headless par le rôle reviewer, le 2026-10-23.
  - Décidé par : reviewer
- **d9** · 2026-10-23 · Verdict global : bon — revue de spécification de ftr-002 : sty-024#c5 contrôle désormais le diff contre le jeton de la session et les motifs de secrets d'adr-019 avant le commit, refuse un tel diff et le dit dans la conversation (ftr-002#d18), constat critique de sty-024#d8 corrigé ; reste sty-024#c2 « aucun push » qui ne tient pas compte d'un jeton du vault (ftr-002#d21, req-059#ac12) (moyen) ; adr-025 et ftr-002#q1 sont des références périmées (faible).
  - Raison : Revue de spécification de l'usine, exécution headless par le rôle reviewer, le 2026-10-23.
  - Décidé par : reviewer
- **d10** · 2026-10-23 · Passage au statut ready confirmé pour les stories de ftr-002 : Le titre dit ce qui existe ou fonctionne une fois la story terminée, et la description tient en une phrase. ; Le champ `requirements` n'est pas vide, ou la description dit pourquoi la story ne concerne que la livraison (migration, drapeau, mise en place). ; Les critères d'acceptation sont cités sous la forme `req-<nnn>#acN` (ils se résolvent dans les requirements liés, aucun n'est copié) ou sont des vérifications propres à la story écrites en Gherkin français ; l'un des deux au moins existe. ; La story est une tranche qu'une seule session peut planifier et terminer, et chaque critère est vérifiable sans avoir écrit le code. ; Chaque hypothèse est tranchée avec l'utilisateur ou gardée comme une décision étiquetée `[hypothèse]`. ; La checklist est validée.
  - Raison : confirmé par reviewer
  - Décidé par : reviewer
- **d11** · 2026-10-23 · Verdict global : bon — septième revue de spécification de ftr-002 (ftr-002#d32), après le passage de la référence d'adr-025 à adr-025 : sty-024#c2 « aucun push » se limite au profil « sans jeton GitLab » alors qu'adr-025, sa référence, fait pousser « OK » avec les credentials git du poste et ne garde la fusion sans push que sans aucun credential qui ouvre le remote du vault, dès la livraison de ftr-004 (moyen) ; sty-024#c5 ne contrôle le diff que contre le jeton de la session et les motifs d'adr-019, alors qu'adr-025, repris par adr-025, exige le contrôle contre tous les jetons du poste (moyen) ; ftr-002#q1 est une référence périmée (faible).
  - Raison : Revue de spécification de l'usine, exécution headless par le rôle reviewer, le 2026-10-23.
  - Décidé par : reviewer
- **d12** · 2026-11-01 · Amendé le 2026-11-01 sur décision du product owner (rapport 50, option « amender ») : le critère décrit la règle locale que les adr-024 à 087 laissent en vigueur sur le poste (relecture indexée, approbation d'un commit, « Terminer et publier » avec push vers origin, identité configurée, un conflit abandonne la fusion et libère la conversation) ; la moitié plateforme passe à la tranche plateforme de ftr-002. Titre, description, c1, c2, c4 (la seconde publication est refusée et peut être redemandée, option A), nouveau c6 (sans origin ou credential, refus) ; c3 et c5 inchangés.
  - Raison : L'audit des statuts (rapport 38) montre que le code livré est la tranche locale, relue et testée ; les critères d'origine décrivaient un autre parcours.
  - Décidé par : analyst
- **d13** · 2026-11-01 · c2 et c6 précisés le 2026-11-01 sur décision du product owner (option B) : le push s'authentifie par un jeton de publication dédié, lu par le back dans son environnement (AGF_STUDIO_GIT_TOKEN), jamais dans l'adresse du remote (adr-010), jamais en argument, jamais dans le conteneur de session ; il n'est exigé que pour une adresse https. Sans jeton pour une adresse https, ou sans origin, la fin est refusée avant toute fusion en disant ce qui manque (origin-missing livré, credentials-required en cours de construction). Aucun mode local seul.
  - Raison : Le critère parlait d'un « credential » sans dire comment le back le reçoit ; les jetons portent les droits (product owner) et le moteur git isole sa configuration.
  - Décidé par : analyst
- **d14** · 2026-11-01 · Preuves et exceptions pour le passage à done. [observé] c1 : LocalEvolutionGitTest#remoteMainAdvanceIsFastForwardedBeforeMerging, #publishesToBareRemoteAndRepeatedCompletionDoesNotMergeAgain, #productCheckDuringCompletionReceivesExactlyTheMergedPaths (rapport 54, 55) ; c2 : #lostPushResponseIsUnknownThenInspectedWithoutDuplicateMerge, #rejectedPushPreservesResultAndRetryUsesSameCommit, #approvedAndMergeCommitsCarryTheEngineIdentityNotTheRepositoryConfig, LocalEvolutionWorkflowTest#two_real_edit_approve_cycles_continue_chat_then_publish_and_remove_only_owned_tree (worktree retiré, branche gardée), front « Push refusé : non publié, résultat local conservé » et publication affichée seulement une fois prouvée par le serveur ; le jeton de publication (sty-024#d13) arrive à git par un script GIT_ASKPASS temporaire, preuve par valeur-canari contre un vrai git et un serveur HTTP local (jamais en argument, en fichier de configuration, en journal ni en message ; revue de sécurité indépendante 65 et correctifs 66) ; c3 : WorkflowService.published et rechargement des pages ouvertes (specs et mutations du rapport 53) ; c4 : LocalEvolutionWorkflowTest#a_second_conversation_is_refused_while_a_publication_runs_and_the_same_request_is_accepted_once_it_is_published et message « Une publication est en cours dans l'espace » ; c5 : refus d'un secret nommant le fichier et le contrôle sans la valeur (LocalEvolutionWorkflowTest, LocalWorkflowChecksTest, specs front) ; c6 : 409 origin-missing et 409 credentials-required avant toute fusion, sans mode local seul. Back main 049b773 (741 tests), front main 3d6224d puis fusion du message credentials-required. Exceptions acceptées [déclaré] : l'authentification https réelle n'a pas été exercée contre un vrai serveur (seulement un serveur HTTP local) : essai manuel du product owner avec AGF_STUDIO_GIT_TOKEN sur une évolution jetable ; si un secret est trouvé pendant « Terminer et publier » lui-même, le bandeau reste générique (le résultat de fin ne porte ni fichier ni contrôle) ; les phrases « Push refusé… », « Une publication est en cours… » et « Le jeton de publication n'est pas configuré… » sont des hypothèses d'EXPERIENCE.md à confirmer ; la fin de workflow réelle sur ce poste dépend de la méthode acceptée (0.11.0 ou 0.12.0, back 68ed6b5).
  - Raison : Enregistre les preuves et les exceptions demandées pour confirmer le passage à done.
  - Décidé par : analyst
- **d15** · 2026-11-01 · Passage au statut done confirmé : Chaque critère cité et chaque vérification propre à la story a été vérifié, ou une exception acceptée est enregistrée dans une décision. ; La story n'est jamais remise au goût d'un template plus récent une fois `done`.
  - Raison : confirmé par analyst (mandat du product owner, après audit 54, revues 57 et 65 et décision sty-024#d14)
  - Décidé par : analyst (mandat du product owner, après audit 54, revues 57 et 65 et décision sty-024#d14)
