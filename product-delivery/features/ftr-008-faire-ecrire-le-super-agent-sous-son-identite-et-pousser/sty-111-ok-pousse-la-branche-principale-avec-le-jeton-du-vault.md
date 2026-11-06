---
id: sty-111
type: story
title: "« OK » pousse la branche principale avec le jeton du vault et ne dit la fusion faite qu'après le push accepté"
status: done
template_version: 4
requirements: [req-059]
depends_on: [sty-109, sty-101, sty-108]
role: builder
repositories: [agf-studio-back]
---

# sty-111 · « OK » pousse la branche principale avec le jeton du vault et ne dit la fusion faite qu'après le push accepté

## Description

Un membre connecté qui clique sur « OK » voit sa conversation fusionnée et la branche principale du vault poussée avec le jeton du vault de l'espace, la fusion n'étant dite faite qu'après le push, vers `req-059`.

## Critères d'acceptation

- `req-059#ac3`
  Cité sans son titre : il contient « OK » entre guillemets, et `agf-method check` coupe un titre au premier ».
- `req-059#ac9` « Un push sans réponse »

1. **Le push s'authentifie par le jeton du vault sans le laisser dans le clone** (`sty-111#c1`)
   **Étant donné** un remote du vault qui exige le jeton du vault de l'espace
   **Quand** « OK » relit la branche distante puis la pousse
   **Alors** la relecture et le push sont acceptés avec ce jeton
   **Et** ni la configuration du dépôt du pod, ni un journal, ni une réponse de l'API ne contiennent le jeton

2. **Le clone de lecture s'authentifie par le port et porte le résultat avant l'annonce** (`sty-111#c2`)
   **Étant donné** un espace du profil connecté dont le jeton du vault est enregistré, et un push de la branche principale accepté
   **Quand** la fusion est annoncée
   **Alors** le clone de lecture de l'espace contient déjà le résultat poussé
   **Et** il a lu le remote avec le jeton rendu par le port de sty-108, sans consulter de variable d'environnement nommée par espace

3. **Un jeton refusé à la relecture ne pousse rien** (`sty-111#c3`)
   **Étant donné** un jeton du vault que le remote refuse dès la relecture de la branche distante
   **Quand** « OK » est demandé
   **Alors** aucun push n'est tenté
   **Et** l'opération reste bloquée avec sa cause, sans fusion annoncée

## Limites

- À ne pas modifier : le rebase, la confirmation de la nouvelle base, le contrôle de cohérence et la reprise après redémarrage, livrés par sty-101, sty-102 et sty-103.
- À ne pas modifier : le clone de lecture des espaces du profil éphémère, qui garde son jeton lu par le nom de variable déclaré.
- À ne pas modifier : le push de la branche de conversation à chaque commit approuvé, et la règle qu'un commit de fusion est refusé.
- Les échecs affichés à l'utilisateur (push refusé, branche illisible) sont sty-112.

## Références

- adr-028 — « OK » : relire `origin/main`, rebaser, avancer `main` en avance rapide, pousser avec garde, annoncer après la preuve du remote
- adr-025 — « OK » exécuté par l'auxiliaire avec le jeton du vault ; la fusion n'est jamais faite sans push
- sty-101 — la fin de conversation publie une avance rapide contrôlée ; une réponse perdue laisse l'opération inconnue jusqu'à la relecture du remote
- sty-108 — port des jetons GitLab
- `agf-studio-back:src/main/java/fr/bpifrance/agfstudio/domain/readclone/VaultCredentialsPort.java` — port du clone de lecture, dont l'unique adapter lit une variable d'environnement
- sc-014#st3, sc-014#st7
- `agf-studio-back:src/main/java/fr/bpifrance/agfstudio/infrastructure/auxiliary/runtime/AuxiliaryCompletion.java` — push de la branche principale avec garde de bail et relecture du remote
- `agf-studio-back:src/main/java/fr/bpifrance/agfstudio/infrastructure/auxiliary/runtime/AuxiliaryProcess.java` — le jeton n'existe que dans l'environnement de l'appel git, par un en-tête, jamais dans la configuration du dépôt
- `agf-studio-back:docs/runtime-completion.md` — les preuves existantes de sty-101 utilisent des remotes bare locaux, sans authentification par jeton

## Décisions

- **d1** · 2026-11-05 · adr-028 remplace adr-024 (acceptée le 2026-11-05) ; les règles citées sont inchangées, seul l'ordre de la clôture change. Décidé par : Analyst.
  - Raison : adr-024 est devenu superseded à l'acceptation d'adr-028 (VLT-07) ; la citation du ticket suit l'ADR en vigueur.
  - Décidé par : analyst
- **d2** · 2026-11-05 · Passage au statut ready confirmé pour les stories de ftr-008 : Le titre dit ce qui existe ou fonctionne une fois la story terminée, et la description tient en une phrase. ; Le champ `requirements` n'est pas vide, ou la description dit pourquoi la story ne concerne que la livraison (migration, drapeau, mise en place). ; Les critères d'acceptation sont cités sous la forme `req-<nnn>#acN` (ils se résolvent dans les requirements liés, aucun n'est copié) ou sont des vérifications propres à la story écrites en Gherkin français ; l'un des deux au moins existe. ; La story est une tranche qu'une seule session peut planifier et terminer, et chaque critère est vérifiable sans avoir écrit le code. ; Chaque hypothèse est tranchée avec l'utilisateur ou gardée comme une décision étiquetée `[hypothèse]`. ; La checklist est validée.
  - Raison : confirmé par analyst (délégation du product owner, 2026-11-05)
  - Décidé par : analyst (délégation du product owner, 2026-11-05)
- **d3** · 2026-11-06 · Preuves et exceptions pour le passage à done. [observé] Back (agf-studio-back, commits f5ed435 pour c3, 2b316ea pour c1 et ba28f9d pour c2, fusionnés en 804a165 sur main, fusion --no-ff, base a387127) : sty-111#c1 à #c3 prouvés par des tests @Tag dans AuxiliaryCompletionTest (15 : c3, sous un ordre 1.3.0 un 401 à la relecture avant la poussée donne push-rejected avec remote token-rejected, mutation=none, aucune requête git-receive-pack, main du remote inchangée ; c1, git http-backend derrière un serveur HTTP simulé qui répond 401 sans l'en-tête Basic du jeton du vault, la relecture et la poussée réussissent avec lui, le jeton et son encodage Basic sont absents de la réponse, de la sortie capturée, de git config --list --show-origin du dépôt du pod et du worktree du vault, et des fichiers de configuration de la zone privée), RuntimeProductionConfigurationTest (6 : c2, RuntimeProductionConfiguration ligne 61 appelle service.tokens, aucun System.getenv), ManagedReadClonesTest (18 : le clone contient le commit poussé quand awaitPublished rend la main) et le test existant RuntimeCompletionTest.remoteProofAndRealReadClonePrecedeSuccess, étiqueté c2 et dépendant de Mongo, sauté sur ce Mac. Portes du coordinateur après la fusion, sur main 804a165 : ci/unit Tests run 1908, Failures 1 (l'unique échec est le test préexistant du bug-007, LocalEvolutionGitTest, theTokenReachesGitOnlyThroughTheAskpassChannelAndNowhereElse) ; ci/build rc=0 ; ci/contract sort en 2 sur ce Mac faute de yq, le contrat est prouvé par OpenApiContractTest, ContractCoverageTest et RuntimeV2ContractTest. Revue indépendante R14 : fusionner, aucun P0 ni P1. Conception : la cause publique Operation.cause reste le push-rejected fermé du contrat, le refus du jeton est le détail remote de la 1.3.0 ; le code public vault-token-rejected attend la copie du supplément de sty-110. Exceptions acceptées [déclaré] (P2 de R14) : « bloqué avec sa cause, aucune fusion annoncée » repose sur la lecture de RuntimeConversations lignes 1454 à 1530, pas sur une exécution (AGF_TEST_MONGO_URI non posée) ; la garde avant poussée n'est testée qu'avec un 401 sous 1.3.0, les formes 403, 1.2.0, 1.1.0 et injoignable se lisent correctes sans test. Rien n'est poussé.
  - Raison : Passage à done après la fusion de back 804a165 sur main et la revue indépendante R14, sur la délégation du product owner.
  - Décidé par : analyst (délégation du product owner, 2026-11-06)
- **d4** · 2026-11-06 · Passage au statut done confirmé : Chaque critère cité et chaque vérification propre à la story a été vérifié, ou une exception acceptée est enregistrée dans une décision. ; La story n'est jamais remise au goût d'un template plus récent une fois `done`.
  - Raison : confirmé par analyst (délégation du product owner, 2026-11-06)
  - Décidé par : analyst (délégation du product owner, 2026-11-06)

## Questions ouvertes
