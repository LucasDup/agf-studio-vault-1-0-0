---
id: sty-108
type: story
title: "Le back end lit les jetons GitLab de l'espace par un seul port, depuis le document espace chiffré"
status: done
template_version: 1
requirements: []
depends_on: [sty-055]
role: builder
repositories: [agf-studio-back]
---

# sty-108 · Le back end lit les jetons GitLab de l'espace par un seul port, depuis le document espace chiffré

## Description

Mise en place sans requirement : la première conversation connectée ne peut remettre aucun jeton du vault à l'auxiliaire tant qu'un seul port ne lit pas, déchiffrés, les jetons GitLab que `ftr-007` enregistre dans le document de l'espace.

## Critères d'acceptation

1. **Le jeton du vault enregistré est lu déchiffré, en mémoire seulement** (`sty-108#c1`)
   **Étant donné** un espace dont le jeton du vault a été enregistré chiffré par la saisie de `ftr-007`
   **Quand** le runtime ou le clone de lecture demande le jeton du vault de cet espace
   **Alors** le port rend le jeton en clair pour cet usage seul
   **Et** aucune réponse de l'API, aucun journal ni aucune erreur ne le contient

2. **Chaque jeton inutilisable a son refus** (`sty-108#c2`)
   **Étant donné** un espace dont le jeton du vault est absent, expiré ou illisible avec la clé courante
   **Quand** le port est interrogé
   **Alors** il refuse en disant lequel des trois états s'applique
   **Et** le refus ne porte aucune valeur de jeton

3. **Le jeton remplacé est celui que l'on lit ensuite** (`sty-108#c3`)
   **Étant donné** un jeton du vault remplacé par la saisie de `ftr-007`
   **Quand** le port est interrogé de nouveau
   **Alors** il rend le jeton remplacé, jamais le précédent

4. **Le jeton du code reste distinct et facultatif** (`sty-108#c4`)
   **Étant donné** un espace sans jeton du code
   **Quand** le runtime demande les jetons de l'espace
   **Alors** il reçoit le jeton du vault seul et rien ne refuse
   **Et** quand les deux existent, le jeton du code n'est jamais rendu à la place de celui du vault

## À préserver

- À ne pas modifier : l'enregistrement, le chiffrement et l'affichage des jetons GitLab livrés par `ftr-007`.
- À ne pas modifier : le clone de lecture, dont le passage à ce port est sty-111.
- L'adapter qui lit les variables d'environnement connexion éteinte n'est pas livré ici, il vient avec la story de la connexion éteinte.

## Références

- adr-025 — un seul port `GitLabTokenPort`, deux adapters ; ici celui du document espace
- adr-019 — le jeton GitLab n'est jamais renvoyé par l'API ni journalisé
- sty-055 — les deux jetons GitLab sont enregistrés chiffrés
- `agf-studio-back:src/main/java/fr/bpifrance/agfstudio/domain/gitlab/GitlabCredentialsService.java` — chiffre et déchiffre les jetons pour la saisie et l'état ; ne rend jamais le jeton en clair à un consommateur
- `agf-studio-back:src/main/java/fr/bpifrance/agfstudio/domain/runtime/conversation/RuntimeCredentials.java` — le lot de jetons que le runtime attend (GitHub, vault, code facultatif)

## Décisions

- **d1** · 2026-11-05 · Passage au statut ready confirmé pour les stories de ftr-008 : Le titre dit ce qui existe ou fonctionne une fois la story terminée, et la description tient en une phrase. ; Le champ `requirements` n'est pas vide, ou la description dit pourquoi la story ne concerne que la livraison (migration, drapeau, mise en place). ; Les critères d'acceptation sont cités sous la forme `req-<nnn>#acN` (ils se résolvent dans les requirements liés, aucun n'est copié) ou sont des vérifications propres à la story écrites en Gherkin français ; l'un des deux au moins existe. ; La story est une tranche qu'une seule session peut planifier et terminer, et chaque critère est vérifiable sans avoir écrit le code. ; Chaque hypothèse est tranchée avec l'utilisateur ou gardée comme une décision étiquetée `[hypothèse]`. ; La checklist est validée.
  - Raison : confirmé par analyst (délégation du product owner, 2026-11-05)
  - Décidé par : analyst (délégation du product owner, 2026-11-05)
- **d3** · 2026-11-06 · Preuves et exceptions pour le passage à done. [observé] Back (agf-studio-back, commits b74fa34 et 0913ff5, fusionnés en 2b94aee sur main, fusion --no-ff, base a387127) : sty-108#c1 à #c4 prouvés par quatre tests @Tag dans GitLabTokenPortTest, avec des cas de ConfiguredRuntimeVaultsTest et de RuntimeProductionConfigurationTest ; GitlabCredentialsServiceTest (11) inchangé et vert. Après la fusion, ci/unit : Tests run 1858, Failures 1 (l'unique échec est le test préexistant du bug-007, LocalEvolutionGitTest, theTokenReachesGitOnlyThroughTheAskpassChannelAndNowhereElse) ; ci/build rc=0 ; ci/contract sort en 2 sur ce Mac faute de yq, le contrat est prouvé par OpenApiContractTest, ContractCoverageTest et RuntimeV2ContractTest. Revue indépendante R11 : fusionner, aucun P0 ni P1. Conception : GitLabTokenPort dans domain/port/outbound, GitLabTokenRefusal avec les raisons fermées ABSENT, EXPIRED et UNREADABLE sans valeur de jeton ; adaptateur GitLabDocumentTokens dans domain/gitlab (code de déchiffrement extrait de GitlabCredentialsService, dont get et replace sont inchangés) ; chiffrement UNKNOWN_KEY, AUTHENTICATION_FAILED ou mal formé donne UNREADABLE, UNAVAILABLE et INVALID_CONFIGURATION gardent le 503 credentials-unavailable ; le lot du runtime passe par le port ; refus en 503 credentials-absent, credentials-expired, credentials-unreadable. Exceptions acceptées [déclaré] : ces trois codes ne figurent dans aucun contrat (RuntimeV2Problem.code est une chaîne libre), à l'Architecte ; le clone de lecture reste sur consume (sty-111 l'a basculé) ; « jamais dans un journal » est prouvé sur les messages d'exception, toString et le document stocké, aucun journal n'existant sur le chemin ; le point P2 de R11 (GitlabFailure non traduit sur le chemin de conversation) est corrigé par le commit 3597869 de sty-109. Rien n'est poussé.
  - Raison : Passage à done après la fusion de back 2b94aee sur main et la revue indépendante R11, sur la délégation du product owner ; remplace sty-108#d2, dont une phrase de conception était mal formulée.
  - Remplace : sty-108#d2
  - Décidé par : analyst (délégation du product owner, 2026-11-06)
_1 décision remplacée, voir l'historique._

- **d4** · 2026-11-06 · Passage au statut done confirmé : Chaque critère cité et chaque vérification propre à la story a été vérifié, ou une exception acceptée est enregistrée dans une décision. ; La story n'est jamais remise au goût d'un template plus récent une fois `done`.
  - Raison : confirmé par analyst (délégation du product owner, 2026-11-06)
  - Décidé par : analyst (délégation du product owner, 2026-11-06)
