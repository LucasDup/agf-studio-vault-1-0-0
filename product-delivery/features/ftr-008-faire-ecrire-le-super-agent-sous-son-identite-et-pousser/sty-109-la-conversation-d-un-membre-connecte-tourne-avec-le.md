---
id: sty-109
type: story
title: "La conversation d'un membre connecté tourne avec le jeton de sa session et ses commits portent son identité GitHub"
status: done
template_version: 4
requirements: [req-059]
depends_on: [sty-108, sty-099, sty-100]
role: builder
repositories: [agf-studio-back]
---

# sty-109 · La conversation d'un membre connecté tourne avec le jeton de sa session et ses commits portent son identité GitHub

## Description

Un membre connecté à l'espace démo ouvre une conversation durable, grâce au fournisseur de production du port `Vaults` de l'accès connecté, dont la session de l'agent tourne avec le jeton de sa propre session et dont les commits portent son identité GitHub, vers `req-059`.

## Critères d'acceptation

- `req-059#ac1` « La conversation tourne avec le jeton de son utilisateur »
- `req-059#ac6` « L'auteur des commits »
  Cette tranche livre le nom du compte, le repli sur le login et l'adresse noreply ; l'auteur de la configuration du poste, connexion éteinte, vient avec la story de la connexion éteinte.

1. **Chaque conteneur reçoit ses jetons par l'entrée standard, jamais par sa configuration** (`sty-109#c1`)
   **Étant donné** « dev-a » connecté, dans un espace dont le jeton du vault est enregistré
   **Quand** il crée une conversation
   **Alors** le conteneur du CLI reçoit le jeton de la session de « dev-a » et le conteneur de l'auxiliaire reçoit les jetons GitLab de l'espace, chacun par l'entrée standard
   **Et** aucun de ces jetons n'est lisible dans la configuration d'un conteneur

2. **Deux membres, deux jetons** (`sty-109#c2`)
   **Étant donné** « dev-a » et « dev-b » connectés dans le même espace, chacun avec sa conversation
   **Quand** les deux conversations tournent en même temps
   **Alors** le conteneur du CLI de chaque conversation ne porte que le jeton de la session de son membre
   **Et** aucun conteneur ne porte le jeton de l'autre

3. **Le fournisseur de production du port `Vaults` ouvre la conversation** (`sty-109#c3`)
   **Étant donné** un espace connecté, déclaré dans la configuration du poste avec le remote de son vault et ses repositories de code liés
   **Quand** un membre autorisé crée une conversation
   **Alors** le fournisseur rend la charge d'ouverture de l'auxiliaire (remote du vault, branche de la conversation, version de la méthode du vault, identité du membre, repositories de code liés), les jetons de l'espace par le port de sty-108 et le jeton de la session, et le chemin d'un artefact à la tête exacte de la conversation

4. **Seules les empreintes des jetons GitLab sont gardées, avec leur remise** (`sty-109#c4`)
   **Étant donné** une conversation qui s'ouvre avec les jetons du vault et du code de l'espace
   **Quand** les jetons sont remis à l'auxiliaire
   **Alors** l'agrégat garde une empreinte `gitlab-vault` et une empreinte `gitlab-code`, calculées avec le secret du pod, datées par un identifiant de remise écrit avant la remise
   **Et** il ne garde aucune empreinte `github`, ni aucun jeton, dans l'agrégat, l'API ou un journal

5. **Un artefact absent de la branche principale n'est pas lu par la route des artefacts** (`sty-109#c5`)
   **Étant donné** une conversation et un artefact présent au chemin de la branche principale du clone de lecture, puis un artefact créé par la conversation et absent de ce clone
   **Quand** le navigateur lit chacun par la route des artefacts de la conversation
   **Alors** le premier est lu à la tête exacte de la conversation par l'ordre `read` signé, au chemin que le back end a résolu
   **Et** le second répond 404 `not-found`, et se lit par la relecture

- À ne pas modifier : la connexion, la session et l'accès à l'espace livrés par `ftr-007`.
- À ne pas modifier : la conversation du profil éphémère, qui reste sans connexion ni jeton de session.
- Aucune story de front n'est écrite pour cette tranche : le parcours dans le navigateur attend le client durable de sty-105 `[hypothèse]`.
- La comparaison des empreintes et la rotation sont sty-118 et sty-112 ; cette tranche n'écrit que les empreintes, avec la fonction d'empreinte que sty-118 réutilise.
- Le jeton de la session n'est ni en base, ni dans un fichier, ni dans une réponse de l'API, ni dans un journal (`req-032`).

## Références

- adr-005 — le jeton GitHub passe au conteneur du CLI par l'entrée standard ; la première story qui livre `req-059#ac1` vérifie ce canal
- adr-025 — une empreinte HMAC par jeton GitLab remis, datée par la remise ; le jeton GitHub n'en a pas (ftr-008#d19, ftr-008#d22)
- ftr-008#d11, ftr-008#d18 — résolution du chemin d'un artefact et limite assumée
- adr-028 — l'auteur et le committer d'un commit approuvé sont l'utilisateur de la conversation
- adr-025 — identité connexion allumée : nom du compte GitHub ou login, adresse `<id>+<login>@users.noreply.github.com`
- sty-099 — la première conversation durable dans deux conteneurs isolés
- sty-108 — le port des jetons GitLab que le fournisseur appelle
- sty-100 — l'approbation produit un commit exact, à l'identité réservée avec l'intention
- sc-010
- `agf-studio-back:src/main/java/fr/bpifrance/agfstudio/infrastructure/runtime/LoginRuntimeAccess.java` — adaptateur réel de l'accès : son nom de principal est le login, jamais le nom du compte ; son port `Vaults` n'a aucune implémentation hors tests
- `agf-studio-back:src/main/java/fr/bpifrance/agfstudio/infrastructure/login/LoginRuntimeSessionConfiguration.java` — l'accès réel n'est créé que si un bean `Vaults` existe, donc jamais en production aujourd'hui
- `agf-studio-back:src/main/java/fr/bpifrance/agfstudio/infrastructure/runtime/DockerConversationPods.java` — remise des secrets à l'entrée standard au lancement des deux conteneurs

## Décisions

- **d1** · 2026-11-05 · adr-028 remplace adr-024 (acceptée le 2026-11-05) ; les règles citées sont inchangées, seul l'ordre de la clôture change. Décidé par : Analyst.
  - Raison : adr-024 est devenu superseded à l'acceptation d'adr-028 (VLT-07) ; la citation du ticket suit l'ADR en vigueur.
  - Décidé par : analyst
- **d2** · 2026-11-05 · Passage au statut ready confirmé pour les stories de ftr-008 : Le titre dit ce qui existe ou fonctionne une fois la story terminée, et la description tient en une phrase. ; Le champ `requirements` n'est pas vide, ou la description dit pourquoi la story ne concerne que la livraison (migration, drapeau, mise en place). ; Les critères d'acceptation sont cités sous la forme `req-<nnn>#acN` (ils se résolvent dans les requirements liés, aucun n'est copié) ou sont des vérifications propres à la story écrites en Gherkin français ; l'un des deux au moins existe. ; La story est une tranche qu'une seule session peut planifier et terminer, et chaque critère est vérifiable sans avoir écrit le code. ; Chaque hypothèse est tranchée avec l'utilisateur ou gardée comme une décision étiquetée `[hypothèse]`. ; La checklist est validée.
  - Raison : confirmé par analyst (délégation du product owner, 2026-11-05)
  - Décidé par : analyst (délégation du product owner, 2026-11-05)
- **d3** · 2026-11-06 · Preuves et exceptions pour le passage à done. [observé] Back (agf-studio-back, commits d84b1e1 pour c3, 399142f pour c4, 92c6ee6 pour c1 et c2, c14dc85 pour c5 et 3597869 pour le point reporté de R11, fusionnés en 905d853 sur main, fusion --no-ff, base a387127) : sty-109#c1 à #c5 prouvés par des tests @Tag dans DockerConversationPodsTest (45 : c1 et c2 sur un faux démon, le conteneur du CLI ne reçoit que le jeton de session de son membre sur l'entrée standard, l'auxiliaire reçoit les jetons GitLab sur l'entrée standard, aucun argument, variable d'environnement ni étiquette du démon ne porte de jeton, les entrées de deux membres sont disjointes), ConfiguredRuntimeVaultsTest (10 : c3, charge d'ouverture complète de sept champs, auteur = nom du compte sinon identifiant de connexion avec l'adresse {id}+{login}@users.noreply.github.com, identifiants par LoginSessions.consumeToken et le port de sty-108 ; c5, même chemin pour deux têtes, 404 not-found pour une clé absente, 400 pour une tête invalide), HandoverFingerprintsTest (2 : c4, RuntimeRefs.handover écrit avant l'attache, clés limitées à gitlab-vault et gitlab-code, une clé github refusée, aucun jeton stocké) et RuntimeV2ControllerTest (13 : GitlabFailure donne un 503 credentials-absent, credentials-expired ou credentials-unreadable). Portes du coordinateur après la fusion, sur main 905d853 : ci/unit Tests run 1917, Failures 1 (l'unique échec est le test préexistant du bug-007, LocalEvolutionGitTest, theTokenReachesGitOnlyThroughTheAskpassChannelAndNowhereElse) ; ci/build rc=0 ; ci/contract sort en 2 sur ce Mac faute de yq, le contrat est prouvé par OpenApiContractTest, ContractCoverageTest et RuntimeV2ContractTest ; aucun worktree ni branche non fusionnée dans agf-studio-back ; rien n'est poussé. Revue indépendante R15 : fusionner, aucun P0 ni P1. Conception : GitHubIdentity.authorName() et noreplyEmail() sans nouvel appel GitHub ; Journal.RuntimeRefs gagne handover, RuntimeJournalService.handoverRecorded et DockerConversationPods.beforeHandover ; artifactPath se résout sur la main du clone de lecture (l'ancienne garde d'égalité de tête, qui aurait refusé en 409 presque toute recherche, est retirée selon ftr-008#d11 et d18 ; la tête exacte reste garantie par le expectedHead de la lecture signée) ; les lignes 71 et 72 de Références de sty-109 étaient périmées (les Vaults de production existaient déjà). Exceptions acceptées [déclaré] (P2 et P3 de R15) : l'empreinte en mémoire n'inclut plus le jeton GitHub, donc un changement de jeton de session ne déclenche plus de ROTATE (adr-025, d19 et d22 ne couvrent que les empreintes GitLab persistées), à noter pour sty-118 et sty-112 ; RuntimeRecovery.java lignes 291 et 774 et RuntimeConversations.java ligne 378 écrivent encore handover 0 à la reprise et à la rotation, c'est l'incrément de sty-118 ; l'appel de production de l'écriture du handover, TurnLeaseRenewalTest et MongoRuntimeJournalTest dépendent de Mongo et sont sautés sur ce Mac.
  - Raison : Passage à done après la fusion de back 905d853 sur main et la revue indépendante R15, sur la délégation du product owner.
  - Décidé par : analyst (délégation du product owner, 2026-11-06)
- **d4** · 2026-11-06 · Passage au statut done confirmé : Chaque critère cité et chaque vérification propre à la story a été vérifié, ou une exception acceptée est enregistrée dans une décision. ; La story n'est jamais remise au goût d'un template plus récent une fois `done`.
  - Raison : confirmé par analyst (délégation du product owner, 2026-11-06)
  - Décidé par : analyst (délégation du product owner, 2026-11-06)

## Questions ouvertes
