---
type: architecture
title: Architecture d'agf-studio
status: draft
template_version: 7
---

# Architecture d'agf-studio

## Paradigme

**La cible, et la marche qui y mène.** agf-studio est une plateforme partagée : le back end tourne sur Kubernetes (EKS), l'état des espaces, des conversations et de l'usage vit dans MongoDB (`adr-018`), le front est servi par CloudFront, et chaque conversation qui écrit a son pod de session, un conteneur Copilot CLI qui exécute le super agent de la méthode avec les crédits Copilot de l'utilisateur et un conteneur git auxiliaire qui tient seul les jetons GitLab (`adr-024`, `adr-020`) `[déclaré]` (product owner d'agf-studio, 2026-10-31). La **première version locale** est une marche vers cette cible, pas une autre architecture : le même back end sous son profil local (`adr-025`), sur Docker, conversations en mémoire et sans MongoDB sous l'exception bornée `adr-009` (à revoir avant le 2026-11-15) ; ce que la version locale fait encore autrement que la cible est tenu dans `## Écarts`.

Architecture hexagonale (ports et adapters) en back end Spring Boot qui sert un front Angular : le domaine ne dépend d'aucun framework, les services d'application orchestrent, les adapters branchent le vault (commande `agf-method`, fichiers, git) `[observé]` (`agf-studio-back:src/main/java/fr/bpifrance/agfstudio/infrastructure/out/vault/`) ; les adapters de la plateforme (MongoDB, pods de session, espaces git) restent à créer, et le workflow local vit dans `infrastructure/local` `[observé]`.
Le vault reste la seule source des artefacts : un artefact n'y change que par les skills d'agf-method que l'agent exécute, le back end ne déposant lui-même que les fichiers joints, après ses contrôles (`adr-007`) : dans `inbox/` du worktree sur la marche locale, et dans le pod d'une façon que l'ADR qui remplacera `adr-007` décidera (`adr-025`, `architecture#q44`) ; chaque conversation travaille dans un clone frais sur sa branche, poussée après chaque commit approuvé, fusionnée en avance rapide sur « OK » (`adr-024`), et le back end garde par espace un clone de lecture de `main` pour l'interface (`adr-024`, `adr-023`).
Le même back end tourne sous un profil local et un profil partagé ; le profil local a deux réglages, connexion éteinte par défaut, ou connexion allumée par un jeton GitHub fine-grained collé sur le poste (`adr-025`, `adr-005`) ; sur le poste, le pod de session devient deux conteneurs Docker sur un réseau propre à la conversation, et l'API locale n'est ouverte qu'au navigateur qui a échangé le jeton de lancement (`adr-025`).
Les accès externes nouveaux passent par des ports sortants : `AgentRuntimePort`, `SpaceRepositoryGitPort`, `SecretCipherPort`, `IdentityPort`, `UsageEventPort` (`adr-012`), `FactoryRunPort` `[hypothèse]` (`adr-014`), `GitLabTokenPort` (deux adapters, `adr-025`) et ceux du pod de session et de l'auxiliaire git (`adr-024`) ; aucun n'existe encore dans `domain/port/outbound/`, qui porte huit ports de lecture (`IncomingLinksPort`, `DecisionLogPort`, `ArtifactHistoryPort`, `AgentSessionPort`, `ArtifactVersionPort`, `VaultRepositoriesPort`, `VaultCatalogPort`, `ArtifactReaderPort`) `[observé]`.
Le back end et le front end ne se rencontrent que par l'API HTTP du back end (« Interfaces »).
Aucun test d'architecture ne garde les sens de dépendance dans `agf-studio-back` `[observé]` (`agf-studio-back:pom.xml`, `agf-studio-back:src/test/java/`), alors qu'`adr-012` le demande (`architecture#q1`).

| Couche | Emplacement |
|---|---|
| Domaine : modèle, exceptions et ports (entrants, sortants) | `agf-studio-back:src/main/java/fr/bpifrance/agfstudio/domain/` |
| Services d'application (un cas d'usage par service) | `agf-studio-back:src/main/java/fr/bpifrance/agfstudio/application/` |
| Adapters entrants (web) | `agf-studio-back:src/main/java/fr/bpifrance/agfstudio/infrastructure/in/web/` |
| Adapters sortants (vault : commande `agf-method`, git, fichiers ; runtime d'agents ; aide de la méthode ; workflow d'évolution) | `agf-studio-back:src/main/java/fr/bpifrance/agfstudio/infrastructure/out/vault/`, `…/infrastructure/out/agent/`, `…/infrastructure/out/method/`, `…/infrastructure/out/evolution/` `[observé]` |
| Workflow local (marche locale, `adr-009`, `adr-024`) : branche, index relu, commit, fin de workflow | `agf-studio-back:src/main/java/fr/bpifrance/agfstudio/infrastructure/local/` `[observé]` ; remplacé par l'auxiliaire git du pod de session (`adr-024`) quand il sera porté |
| Configuration Spring | `agf-studio-back:src/main/java/fr/bpifrance/agfstudio/infrastructure/config/` |
| Interface web (Angular) | `agf-studio-front:src/app/` (`artifacts/`, `conversation/`, `workspace/`) `[observé]` |

La couche externe s'appelle `infrastructure` (`infrastructure/in`, `infrastructure/out`), comme `ck:2-architecture#2-1-architecture-hexagonale-java@4853a77` la nomme.

```mermaid
flowchart LR
  entrants["infrastructure/in (web)"] --> app["application"]
  app --> dom["domain"]
  sortants["infrastructure/out (vault, git)"] --> dom
  dom -.->|"interdit"| fw["Spring, JPA, servlet"]
  front["front Angular"] -->|"API HTTP"| entrants
```

## Standards hérités

Contraintes d'entreprise lues le 2026-10-20 par `agf-company-knowledge`, épinglées par version.

| Standard | Version | S'applique à | Suivi par |
|---|---|---|---|
| `ck:2-architecture#2-1-architecture-hexagonale-java` | `4853a77` | Paradigme du back end (l'application ne dépend que du domaine, tout accès externe passe par un port) | Paradigme et `adr-012`, suivi en partie (`architecture#q1`) ; `adr-012` cite la sous-section des règles non négociables (`…/regles-non-negociables@336af2a`) |
| `ck:2-architecture#2-3-conception-d-api-rest` | `a02aa42` | Conventions de l'API HTTP (noms, enveloppe `data`, erreurs, pagination, OpenAPI) | Conventions, `[hypothèse]` ; identifiant dans les URI non suivi (`architecture#q19`) ; pour les seules lectures locales de ftr-013, exception `adr-008` (UUID et délai synchrone), à revoir avant partage ou le 2026-11-15. |
| `ck:3-developpement-backend-java#3-1-stack-technique` | `636d758` | Versions du back end (Java 25, Spring Boot 4.x) | non suivi : exception `adr-002` (Java 21, Spring Boot 3.5) |
| `ck:6-developpement-frontend-angular` | `7599d1c` | Version d'Angular (19.x) et design system de l'entreprise | non suivi : exception `adr-002` (Angular 20) ; design system : exception du PRD `prd#d6`, `adr-001` |
| `ck:7-securite#7-5-securite-frontend-typescript` | `43cd2ce` | Rendu d'un corps markdown sans HTML actif (`req-018#ac4`) | `[hypothèse]` : assainissement par le front (`EXPERIENCE.md`), à fixer dans le fichier OpenAPI (`adr-004`) |
| `ck:7-securite#7-6-oidc-oauth2` | `6630f5f` | Authorization Code avec PKCE, dès qu'il y a un OIDC | `adr-003` (profil partagé, conformité à prouver, `architecture#q31`) ; exception `adr-005` sur le poste |
| `ck:4-bases-de-donnees-offre-de-service` | `3988ff9` | Choix et provisionnement d'une base validés par l'équipe ABD, TLS, pas de compte d'administration | `adr-018` ; accord d'ABD à obtenir (`architecture#q29`) |
| `ck:7-securite#7-1-architecture-reseau/principe-du-moindre-privilege` | `49c6674` | Chaque composant n'a que les droits nécessaires | `adr-024` (un pod par conversation, jetons GitLab dans le seul auxiliaire git, conteneur du CLI sans privilège, compte de service minimal), `adr-025` (sur le poste : conteneurs sans privilège, réseau par conversation, socket Docker au seul back end, jetons au seul auxiliaire), `adr-022`, `adr-024` (jeton du code en lecture seule, `main` protégée) |
| `ck:7-securite#7-3-chiffrement-des-donnees-en-base/approche-recommandee-chiffrement-cote-client-cse` | `3ef49c0` | Chiffrement des données côté application avant la base | `adr-019` (jetons, conversations) ; durée de conservation : `prd#q22` |
| `ck:7-securite#7-4-securite-backend-java/gestion-des-secrets` | `9a26e31` | Secrets jamais commités, par variable d'environnement ou Vault | `adr-019` (clés par variable d'environnement, jamais dans un conteneur de session) |
| `ck:7-securite#7-2-cryptographie/chiffrement-symetrique-aes-gcm-256-obligatoire` | `1fa9067` | Chiffrement authentifié seul, AES-256-GCM recommandé | `adr-019` (nonce de 96 bits unique par chiffrement, version de la clé écrite avec la donnée) |
| `ck:7-securite#7-7-journalisation-securite/ce-qu-il-ne-faut-jamais-journaliser` | `32371ae` | Aucun jeton ni secret dans les journaux | `adr-019`, `adr-005` |
| `ck:7-securite#7-4-securite-backend-java/securite-http-en-tetes-obligatoires` | `265a822` | En-têtes HTTP de sécurité obligatoires | Conventions |

## Conventions

| Sujet | Convention |
|---|---|
| Nommage (entités, fichiers, interfaces, événements) | Ports en `...Port` sous `domain/port/inbound` et `domain/port/outbound`, adapters en `...Adapter`, cas d'usage entrant en `...UseCase` et son service en `...Service` `[ADOPTÉ]` (`agf-studio-back:src/main/java/fr/bpifrance/agfstudio/domain/port/`, `agf-studio-back:src/main/java/fr/bpifrance/agfstudio/application/`). Un artefact s'adresse par son ID (`req-014`), un document vivant par son nom de type (`prd`, `architecture`, `design`, `experience`, `product-glossary`) `[hypothèse]` (`adr-016`, `adr-015`, `architecture#q19`). Une branche de conversation s'appelle `agf-studio/conv-{id}-{slug}`, nom calculé une fois par le back end et persisté ; le préfixe `agf-studio/` est réservé au produit et protégé dans GitLab (`adr-024`) ; un espace se désigne par son trigramme, paramètre `{trigramme}` (`adr-018`) ; `{vault}` est le nom que la configuration donne au dossier d'un vault, unique. |
| Données et formats (identifiants, dates, erreurs, enveloppes) | Erreurs en `application/problem+json` avec `code` et `reference` `[ADOPTÉ]` (`agf-studio-back:src/main/java/fr/bpifrance/agfstudio/infrastructure/in/web/ApiExceptionHandler.java`). Préfixe `/api/v1`, ressources au pluriel en minuscules, réponse `{ "data": … }` `[ADOPTÉ]` (`agf-studio-back:src/main/java/fr/bpifrance/agfstudio/infrastructure/in/web/DataResponse.java`), d'après `ck:2-architecture#2-3-conception-d-api-rest@a02aa42` ; les formes sont celles du fichier OpenAPI (`adr-004`). La date d'une entrée reste `AAAA-MM-JJ` ; celle de git garde son fuseau ; le format affiché est une question du design (`experience#q20`). |
| État et transverse (mutation, erreurs, journalisation, configuration, authentification) | Le vault ne change que par les skills d'agf-method exécutés par les agents, et par les fichiers joints que le back end dépose après ses contrôles (`adr-007` ; dans le pod, à décider, `architecture#q44`) ; un changement entre dans la branche de la conversation par un commit exact que l'utilisateur a relu et approuvé, poussé aussitôt, et dans `main` par « OK » : rebase, confirmation si `main` a bougé, `agf-method check` sur l'arbre rebasé comparé à celui de `main`, avance rapide seule, auteur et committer à l'identité de l'utilisateur (`adr-024`, `adr-017`) ; les opérations sont durables et reprises par identifiant sous un verrou de conversation et un verrou d'espace tenus par le back end (`adr-024`) ; la marche locale suit encore la règle d'avant `adr-024` (voir `## Écarts`) ; là où le remote se lit, le back end relit le clone de lecture au moins toutes les 30 s et l'avance en avance rapide (`adr-023`) ; l'état de la plateforme ne change que dans ses agrégats MongoDB, chacun avec un seul écrivain (`adr-018`). Un script d'agf-method qui échoue ou dépasse son délai est dit pour la partie concernée, jamais par les artefacts d'un autre vault (`req-028#ac5`, `adr-015`). Aucun secret dans la configuration commitée ; jetons GitLab et conversations chiffrés, jamais renvoyés ni journalisés (`adr-019`) ; jeton GitHub en mémoire de session, passé au seul conteneur du CLI par un secret monté du pod sur EKS et par son entrée standard sur le poste (`adr-024`), et diff contrôlé contre les secrets avant chaque commit, connexion allumée ou éteinte (`adr-005`, `adr-025`, `architecture#d10`). Connexion éteinte, le profil complet lit cinq variables d'environnement du back end et aucun fichier : `COPILOT_GITHUB_TOKEN`, `AGF_STUDIO_GITLAB_VAULT_TOKEN` et `AGF_STUDIO_GITLAB_CODE_TOKEN` (`adr-025`), puis l'identité git du poste, `AGF_STUDIO_GIT_USER_NAME` et `AGF_STUDIO_GIT_USER_EMAIL`, que la commande de démarrage lit dans la configuration git du poste (`ftr-008#d15`). Sur le poste, un seul jeton du vault en lecture et en écriture, jamais les credentials git du poste ; toute route du back end exige le cookie du jeton de lancement, à usage unique, et toute requête qui modifie un `Origin` exact (`adr-025`) ; au plus 8 pods de session simultanés par instance locale `[hypothèse]`, à mesurer à la première story qui construit le pod (plages d'adresses du moteur Docker, `adr-025`). Toute réponse HTTP porte les en-têtes de sécurité obligatoires (CSP `default-src 'self'`, `nosniff`, `X-Frame-Options: DENY`, HSTS, `Cache-Control: no-store` pour les données sensibles) `[document]` (`ck:7-securite#7-4-securite-backend-java/securite-http-en-tetes-obligatoires@265a822`). |
| Lectures de la méthode, relecture du clone et flux (valeurs) | Limiteur `AgfMethodProcessLimiter` (`adr-015`) : 4 processus actifs, file FIFO de 16 demandes, une agrégation soumet 4 lectures non terminées au plus, 8 agrégations de vaults distincts, 16 clients par agrégation ; échéance absolue de 10 s par opération agrégée (20 s pour `getVaultResumption` et `getArtifactQuestion` en profil local, `adr-011`), arrêt 500 ms avant (soit 9,5 s), délai maximal de 10 s par appel de la commande, 500 clés au plus avant les lectures de questions de la reprise ; le contrôle de démarrage de la méthode garde ses 10 s (`architecture#d63`). Le coût d'une résolution au clic est une recherche typée plus deux lectures pour un type éligible ; celui de la liste, l'inventaire des clés plus N lectures éligibles, N au plus égal au nombre total de clés. Clone de lecture : intervalle d'au plus 30 s, relecture de `space-setup` et `space-progress` par le front toutes les 30 s, d'où au plus 60 s avant qu'une fusion d'un autre poste se voie (`adr-023`). Flux de conversation : commentaire `:hb` toutes les 15 s sans identifiant ni donnée, curseur `Last-Event-ID`, erreur `cursor-unavailable` en `409`, `Cache-Control: no-store` (`adr-021`). Verrous d'espace : collection `space-locks`, un document par espace (`adr-018`, `adr-024`). |

## Repositories

| Repository | Rôle | Contenu | Intégration continue |
|---|---|---|---|
| agf-studio-acceptance | acceptance | Le repository de tests d'acceptation, celui du tester : les scénarios Gherkin des requirements et leurs page objects, lus par la CI de la factory `[déclaré]` ; il ne porte encore qu'un `README.md` `[observé]` (`agf-studio-acceptance:README.md`). Remote `https://github.com/sandbox/agf-studio-acceptance.git`, branche `main` (`agf-method/config.toml`). | — |
| agf-studio-back | back end | Le back end Spring Boot qui lit le vault et sert l'API HTTP décrite par `contracts/openapi.yaml` (`adr-004`) `[déclaré]` ; il a déjà ses routes de lecture des artefacts `[observé]` (`agf-studio-back:src/main/java/fr/bpifrance/agfstudio/infrastructure/in/web/`, `agf-studio-back:contracts/openapi.yaml`). Remote `https://github.com/sandbox/agf-studio-back.git`, branche `main` (`agf-method/config.toml`). | — |
| agf-studio-front | front end | Le front Angular, l'interface web qui appelle l'API du back end et affiche les artefacts du vault `[déclaré]` ; il a déjà l'affichage de la liste, de la page, des liens et de l'historique d'un artefact `[observé]` (`agf-studio-front:src/app/artifacts/`). Remote `https://github.com/sandbox/agf-studio-front.git`, branche `main` (`agf-method/config.toml`). | — |

## Interfaces

Le contrat HTTP est `agf-studio-back:contracts/openapi.yaml`, chemin que le contrôle de contrat attend `[observé]` (`agf-studio-back:ci/contract`) ; il décrit aujourd'hui `listVaults`, `listArtifacts`, `getArtifact`, `getArtifactLinks`, `getArtifactHistory`, `getArtifactDiff` et `getVaultOverview` `[observé]`.
Pour une route qu'il ne décrit pas encore, la source est le dossier `contracts/` de la feature qui la crée, un fichier par contrat, complet, avec un schéma `Problem` identique dans chacun (`adr-004`, `architecture#d11`).

| Interface | Sens | Type | Propriétaire | Emplacement | Version | Authentification | Double de test |
|---|---|---|---|---|---|---|---|
| `cli-continuity-control` | fournie | protocole interne local signé | back end et processus PID1 de l'image CLI | `agf-studio-back:contracts/cli-continuity-control-v1.json` ; supplément `contracts/cli-continuity-control-v1.json` de ftr-015 | 1.0.0 | Clé technique volatile distincte du secret de pod ; HMAC requête/réponse, génération/incarnation/numéro (`adr-027`) | Vecteurs hors ligne et preuve PID1 isolée ; intégration HTTP et courses encore à prouver par sty-107 |
| `git-auxiliary` | fournie | protocole interne | back end et image auxiliaire | enveloppe dans `agf-studio-back:src/main/java/fr/bpifrance/agfstudio/infrastructure/auxiliary/protocol/` ; évolution dans `contracts/git-auxiliary.yaml` de ftr-015 ; suppléments 1.2.0 (ftr-015) et 1.3.0 (`contracts/git-auxiliary-secret-scan-1.3.0.yaml` de ftr-008 : détection de secret et raison du remote) | enveloppe 1.0 livrée ; payloads 1.1 proposés | HMAC par secret de pod, génération et numéro monotone (`adr-024`) | vecteurs signés, anti-rejeu, clôture concurrente livrés par sty-090 ; handlers métier à construire |
| `vaults` | fournie | API | back end | `agf-studio-back:contracts/openapi.yaml` | — | — | — |
| `vault-overview` | fournie | API | back end | `agf-studio-back:contracts/openapi.yaml` | — | — | — |
| `artifact-list` | fournie | API | back end | `agf-studio-back:contracts/openapi.yaml` | — | — | — |
| `artifact` | fournie | API | back end | `agf-studio-back:contracts/openapi.yaml` | — | — | — |
| `artifact-links` | fournie | API | back end | `agf-studio-back:contracts/openapi.yaml` | — | — | — |
| `artifact-history` | fournie | API | back end | `agf-studio-back:contracts/openapi.yaml` | — | — | — |
| `artifact-diff` | fournie | API | back end | `agf-studio-back:contracts/openapi.yaml` | — | — | — |
| `vault-graph` | fournie | API | back end | à écrire par la feature qui le porte (`adr-004`) | — | — | — |
| `artifact-graph` | fournie | API | back end | `agf-studio-back:contracts/openapi.yaml` | — | — | — |
| `decision-log` | fournie | API | back end | `agf-studio-back:contracts/openapi.yaml` | — | — | — |
| `repositories` | fournie | API | back end | `agf-studio-back:contracts/openapi.yaml` | — | — | — |
| `refresh` | fournie | API | back end | à écrire par la feature qui le porte (`adr-004`) | — | — | — |
| `evolution-workflow` | fournie | API | back end | ftr-011:evolution-workflow.yaml | — | espace local lié | snapshots périmés, publication et conflits sur remote jetable |
| `local-spaces` | fournie | API | back end | ftr-011:local-spaces.yaml | — | mode local explicite uniquement | liaison exacte et refus de mode |
| `method-help` | fournie | API | back end | ftr-011:method-help.yaml | — | accès de l’espace | fixtures des définitions installées |
| `conversations` | fournie | API | back end | `agf-studio-back:contracts/openapi.yaml` | — | — | — |
| `conversation-stream` | fournie | API (SSE) | back end | `agf-studio-back:contracts/openapi.yaml` | — | — | — |
| `conversation-review` | fournie | API | back end | `agf-studio-back:contracts/openapi.yaml` | — | — | — |
| `space-setup` | fournie | API | back end | `agf-studio-back:contracts/openapi.yaml` | — | — | — |
| `space-progress` | fournie | API | back end | `agf-studio-back:contracts/openapi.yaml` | — | — | — |
| `space-code-repositories` | fournie | API | back end | `agf-studio-back:contracts/openapi.yaml` | — | — | — |
| `conversation-attachments` | fournie | API | back end | `agf-studio-back:contracts/openapi.yaml` | — | — | — |
| `runs` | fournie | API | back end | à écrire par la feature qui le porte (`adr-004`) | — | — | — |
| `session` | fournie | API | back end | `agf-studio-back:contracts/openapi.yaml` | — | — | — |
| `spaces` | fournie | API | back end | `agf-studio-back:contracts/openapi.yaml` | — | — | — |
| `space-gitlab-tokens` | fournie | API | back end | `agf-studio-back:contracts/openapi.yaml` | — | — | — |
| `neurones-token` | fournie | API | back end | `[hypothèse]` à écrire, `adr-006` proposed | — | — | — |
| `neurones-links` | fournie | API | back end | `[hypothèse]` à écrire, `adr-006` proposed | — | — | — |
| Sorties JSON de la commande `agf-method` (`links`, `resolve`, `check`, `ids`, `catalogue`) | consommée | données | agf-method (le back end ne les écrit pas) | commande installée sur le poste et dans les images du back end et de l'auxiliaire git, `https://github.com/sandbox/agentic-factory` (`repositories/agf-method`) | 0.11.0 (`agf-method/manifest.toml` du vault) ; le back end prend en charge 0.11.0 et 0.12.0 (`SupportedMethodVersions`, `adr-016`) ; il lit aussi `resolve --artefact`, `entries list` et `links artefacts`, `incoming`, `resolve` (`adr-016`) ; types qui portent des questions : architecture, bug, capability, design, experience, feature, journey, kpi, opportunity, prd, screen, spike, story ; décisions seules : requirement, product-glossary ; aucune entrée : adr, source | — | — |

- `vaults` : `GET /api/v1/vaults`, les vaults configurés ; un vault qui ne s'ouvre pas le dit sur `artifact-list` et `vault-overview`, en `404` (`req-028#ac3`) ou `422` (`req-028#ac4`) ; `repositories` (`ftr-005`) : `GET …/vaults/{vault}/repositories`, nom, remote sans credential, branche et rôle ; le rôle est le champ `kind` de l'artefact repository de `product-knowledge/architecture/repositories/`, joint par `links.py repositories`, `null` sans artefact ou sans `kind` (`req-027#d2`).
- `artifact-list` : `GET …/vaults/{vault}/artifacts`, avec `?type=` et `?status=` (`req-015`, `req-019`, `req-030`) ; `vault-overview` : `…/overview`, les comptes par type et par statut (`req-030`, `experience#q17`) ; `artifact` : `…/artifacts/{key}` (`req-016` à `req-019`) ; `artifact-links` : `…/links` (`req-020`, `req-021`).
- `artifact-graph` (`ftr-006`) : `…/artifacts/{key}/graph`, nœuds et liens, nœud introuvable compris (`req-022`) ; `vault-graph` : `GET …/vaults/{vault}/graph` (`req-023`) ; `decision-log` (`ftr-006`) : `GET …/vaults/{vault}/decisions` (`req-026`) ; `refresh` : `POST …/vaults/{vault}/refresh`, qui relit aussi le remote (`adr-023`, `architecture#q22`).
- `artifact-history` : `…/history`, des commits ; `artifact-diff` : `…/diff?from=&to=`, un état (`changed`, `identical`, `first-version`) et des segments `added`, `removed` ou `kept` : le front ne lit jamais le YAML (`req-024`, `req-025`, `adr-017`).
- Une route de lecture dont le script ou la lecture git échoue ou dépasse le délai répond `503` avec `Retry-After` et un code `<contrat>-unavailable`, sauf les liens, qui le disent par sens dans une réponse `200` (`req-028#ac5`).
- `conversations`, `conversation-stream`, `conversation-review` (`ftr-002`) : conversations d'un espace, messages et interruptions ; les événements de la session en `text/event-stream` (`adr-021`), de types début, texte, résumé d'appel d'outil, changements proposés, fin et erreur ; la relecture en segments, puis « OK » asynchrone par `POST …/merges` et `GET …/merges/{mergeId}` (`req-048` à `req-053`, `req-056`), dont la séquence est celle d'`adr-024` et le contrôle celui d'`adr-024`. Aucun verbe dans les chemins, `202` et `Location` pour un traitement asynchrone (`ck:2-architecture#2-3-conception-d-api-rest@a02aa42`). La famille v2 de ftr-015 porte les conversations durables ; leurs refus nommés (Copilot, GitLab, jeton du vault, secret) et la reprise sous la session courante sont dans `contracts/conversations-v2-connected-v1.json` de ftr-008 (`ftr-008#d9`).
- `space-setup` (`ftr-004`) : `GET`, `PATCH …/spaces/{trigramme}/setup`, le guide de premier usage du membre qui le lit ; les quatre étapes se calculent à la lecture sur l'état de l'espace, seul le saut de chaque membre est enregistré dans l'agrégat espace ; connexion allumée, le membre est le login de la session, connexion éteinte l'utilisateur du poste (`req-046`, `ftr-004#d15` à `d17`, `adr-025`). `space-progress` : `GET …/spaces/{trigramme}/progress`, pour chaque type de la connaissance produit le compte « faits / total » lu sur les statuts, `503` et jamais « à faire » quand le vault ne se lit pas ; une fusion d'un autre poste se voit dans les 60 s (`req-047`, `ftr-004#d18`, `ftr-004#d19`, `adr-023`). `space-code-repositories` : `GET`, `POST …/spaces/{trigramme}/code-repositories`, `GET`, `DELETE …/code-repositories/{name}`, lier et délier un repository déclaré, après vérification de l'accès par le jeton du code ; le back end ne le clone pas, l'auxiliaire git le clone dans chaque pod (`req-066`, à relire, `adr-025`, `adr-024`). `conversation-attachments` : `GET`, `POST …/conversations/{id}/attachments`, `DELETE …/attachments/{attachmentId}`, un fichier ou une archive ZIP contrôlé par le back end, déposé dans `inbox/` du worktree sur la marche locale (`req-067`, `adr-007`) ; dans le pod, le dépôt est à décider (`architecture#q44`).
- `runs` `[hypothèse]` (`adr-014`) : lancer un run de la factory pour une feature d'un espace, lire son état et lister les runs de l'espace ; aucun détail de route avant la feature qui le porte (`architecture#q39`).
- `session`, `spaces`, `space-gitlab-tokens` (`ftr-007`) : la connexion par un jeton GitHub fine-grained collé (`adr-005`, `req-058`) ; connexion allumée, toute route sous `/api/v1/vaults` et `/api/v1/spaces` répond `401` (`session-required`) sans session et `403` (`space-forbidden`) hors de la liste de l'espace (`req-042`) ; les espaces du compte (`prd#d41`) ; l'état des deux jetons GitLab sans leur valeur et leur saisie (`req-043`, `req-045`) ; connexion éteinte, `session`, la liste `GET /api/v1/spaces` et `space-gitlab-tokens` répondent `404` `login-disabled`, les autres routes servent l'espace déclaré par son trigramme (`adr-025`).
- `neurones-token`, `neurones-links` (`ftr-009`) : le token Neurones du membre, sans sa valeur (`req-061`) ; les pages racines liées et leur lisibilité pour le membre (`req-060`) ; lier, délier et importer passent par `conversations` ; le token passe au seul conteneur du CLI du pod de session, connexion allumée (`adr-024`, `adr-025`), et se range dans le document du membre (`adr-006`, proposed, `adr-018`).
- Avant chaque fusion, l'auxiliaire git du pod de session extrait les deux arbres d'`adr-024` (la tête rebasée et `main`), contrôlés par `agf-method check` sous un autre utilisateur système : dans un conteneur de contrôle éphémère sur le poste (`adr-025`), d'une façon encore ouverte sur EKS (`architecture#q43`) ; method-help dans ftr-011 ajoute `catalogue agents`, `ids patterns` et `resolve --artefact` en lecture. Le back end n’appelle ni `entries verdict` ni `vault-git` ; `adr-015` reste.

- `method-help` et les compléments compatibles de conversations, conversation-stream et conversation-review sont spécifiés dans ftr-011 ; sources et limites dans ses quatre contrats.

## Pile technique

Versions lues dans les fichiers de build `[observé]` (`agf-studio-back:pom.xml`, `agf-studio-front:package.json`, `agf-studio-back:.agf/app.Dockerfile`, `agf-studio-front:.agf/app.Dockerfile`) ; le code en reste propriétaire.

| Nom | Version |
|---|---|
| Java | 21 (exception `adr-002`) |
| Spring Boot | 3.5.3 (exception `adr-002`) |
| JGit | 6.10.1 `[observé]` ; suivi des renommages : non vérifié |
| springdoc-openapi, swagger-parser (tests de contrat) | 2.8.9, 2.1.31 `[observé]` |
| diff2html (cœur : `parse`, `html`) | 3.4.56, licence MIT `[observé]` (`agf-studio-front:package.json`) ; options `outputFormat` line-by-line, `drawFileList` false, `matching` none, `renderNothingWhenEmpty` false ; feuille de style du paquet globale ; intégrité du tarball `sha512-u9gfn+BlbHcyO7vItCIC4z49LJDUt31tODzOfAuJ5R1E7IdlRL6KjugcB9zOpejD+XiR+dDZbsnHSQ3g6A/u8A==` `[document]` (`adr-017`) |
| Bibliothèque de diff mot à mot | absente du code `[observé]` ; `io.github.java-diff-utils:java-diff-utils`, version à vérifier `[hypothèse]` |
| Caffeine | absente du code `[observé]` ; aucun cache n'existe encore |
| Copilot SDK Java | 1.0.25 (`com.github:copilot-sdk-java`) `[observé]` (`inbox/spike-spk-001/java/`, `spk-001`, 2026-10-21, pilote en Java 21) ; disponibilité générale depuis le 2026-06-02 ; la documentation du SDK Java dit encore « Public Preview » `[document]` |
| Copilot CLI (image de session) | 1.0.102 `[observé]` (`inbox/spike-spk-001/container/Dockerfile`) ; 0.0.354 n'a ni mode serveur ni chargement des agents par `--add-dir`, exclue ; épinglée dans l'image de session (`adr-020`, `adr-024`) ; uv 0.13.6 et agf-method 0.11.0 dans la même image `[observé]` (`agf-studio-back:container/Dockerfile`, `agf-studio-back:container/attest.py`) |
| Image de l'auxiliaire git (git, agf-method, `uv`) | à épingler et vérifier au démarrage comme l'image du CLI (`adr-024`) ; agf-method 0.11.0 ; versions de git et d'`uv` à fixer à la première story qui construit l'image `[hypothèse]` |
| Kubernetes (EKS) | version à fixer avec l'équipe AWS (`architecture#q28`) ; profil Pod Security `restricted` pour l'espace de noms des sessions (`adr-024`) |
| Docker (poste) | Docker Desktop du poste, version non épinglée `[hypothèse]` ; essais de spk-003 sur Docker Desktop arm64 `[observé]` (src-012) ; à épingler à la première story qui construit le pod sur Docker (`adr-025`) |
| MongoDB, Spring Data MongoDB | à fixer avec l'équipe ABD et après la revue de Spring Boot (`adr-018`, `architecture#q29`, `architecture#q32`) |
| Maven (image de build) | wrapper du repository `[observé]` (`agf-studio-back:.mvn/wrapper/maven-wrapper.properties`) |
| Angular | 20.3 `[observé]` (exception `adr-002`) ; ni Angular CDK ni Angular Material dans `agf-studio-front:package.json` |
| TypeScript, marked (rendu du markdown) | 5.9, 15.0 `[observé]` |
| Image d'exécution du back end, du front | `eclipse-temurin:21-jre`, `nginx:1.27-alpine` `[observé]` ; Node de l'image de build non fixé |
| Python, uv (image du back end) | Python 3 de la distribution, uv non épinglé `[observé]` (`agf-studio-back:.agf/app.Dockerfile`) ; à épingler (`adr-020`) ; les scripts exigent Python 3.11 ou plus (`agf-method/scripts/links.py`) |

Le SDK Java lance le CLI lui-même (stdio, `setCliPath`), seul cas exercé par le spike, ou se connecte à un CLI lancé en serveur dans un autre conteneur (`setCliUrl(host:port)`), cas qu'`adr-024` exige : l'API existe `[observé]` mais n'a pas été exercée, et la story traceur `sty-020` l'exerce en premier ; la bibliothèque de graphe est une question datée (`architecture#q21`).

## Structure et déploiement

La continuation normale du fournisseur dans le profil Docker local suit adr-027 : superviseur non root, clé technique volatile inaccessible aux processus CLI/outils, clôture définitive des descendants avant revue, reprise native dans le même tmpfs. L'exception ne vaut ni transport Kubernetes ni persistance nouvelle ; les preuves de sty-107 restent nécessaires avant activation.

Contrats de réalisation préparés : `product-knowledge/architecture/documents/runtime-isole-durable.md` (protocole, agrégat conversation, verrous, cycle Docker et preuves avant activation) et `product-knowledge/architecture/documents/persistence-espaces-et-secrets.md` (service espace et chiffrement partagé). Ils appliquent adr-018, adr-019, adr-024 et adr-025 ; leurs formes d'interface restent des propositions à relire avant construction. ftr-015 porte l'activation du profil complet ; les enablers partagés sty-089, sty-090 et sty-091 n'activent rien seuls.

```mermaid
flowchart TB
  nav["Navigateur"] --> web["Front Angular (CloudFront ; nginx sur le poste)"]
  nav -->|"profil partagé : OAuth, SSO de l'entreprise"| gh["GitHub (comptes gérés)"]
  web -->|"/api ; sur le poste, cookie du jeton de lancement (et jeton GitHub collé connexion allumée)"| be["Back end Spring Boot (EKS, un exemplaire au MVP ; conteneur sur le poste)"]
  be -->|"Copilot SDK Java ; jeton GitHub par secret monté (EKS) ou entrée standard (poste)"| cli["Pod de session, conteneur Copilot CLI : super agent, skills d'agf-method ; vault/ en écriture, code/ en lecture seule"]
  be -->|"ordres signés : open, resume, read, check, commit, push, rebase, fusion"| aux["Pod de session, conteneur git auxiliaire : jetons GitLab, git/, agf-method"]
  cli --- vols[("Volumes éphémères du pod : vault/, code/, git/ ; check/ sur le poste")]
  aux --- vols
  be -->|"sur le poste : socket du moteur Docker"| ctl["Conteneur de contrôle éphémère (poste) : agf-method check, sans réseau ni secret, check/ en lecture seule"]
  ctl --- vols
  be -->|"commande agf-method, processus bornés"| cmd["agf-method (lecture)"]
  be --> mongo[("MongoDB : espaces, conversations chiffrées, verrous, usage")]
  be --- ro[("Clone de lecture de main par espace : volume EBS, ou ~/.agf-studio sur le poste")]
  aux -->|"clone, push de la branche, avance rapide de main ; jeton du vault en écriture, du code en lecture"| gl["GitLab"]
  be -->|"relecture de main toutes les 30 s"| gl
```

Le même conteneur de back end tourne en local et sur EKS (`adr-025`) ; chaque conversation qui écrit a son pod de session, deux conteneurs sur trois volumes éphémères, et le back end n'a aucun système de fichiers de conversation (`adr-024`) ; au MVP, un seul exemplaire du back end et dix espaces étanches sur le serveur, les clones de lecture sur un volume EBS (`adr-025`, `adr-022`, `adr-023`). Sur le poste (`adr-025`) : connexion éteinte par défaut, un espace, les jetons pris dans l'environnement du back end ; connexion allumée, le jeton GitHub fine-grained collé (`adr-005`) ; toutes les données locales dans `~/.agf-studio/` (ou `AGF_STUDIO_DATA_DIR`), `vaults/<trigramme>/` et `code/<trigramme>/<repository>/` y vivent, clonés et relus avec le jeton du vault et le jeton du code (`adr-023`) ; le pod de session devient deux conteneurs Docker (le CLI dans l'espace réseau de l'auxiliaire), un réseau Docker par conversation où seul le back end est relié, quatre volumes nommés `vault/`, `code/`, `git/`, `check/`, le contrôle avant fusion dans un conteneur de contrôle éphémère ; seul le back end atteint le moteur Docker, par sa socket. Ce profil entre en vigueur avec la feature qui construit l'auxiliaire sur Docker, sauf le jeton de lancement, en vigueur dès son acceptation.
L'image du back end est `eclipse-temurin:21-jre` avec Python 3, `git` et `uv` `[observé]` (`agf-studio-back:.agf/app.Dockerfile`) ; l'image de session du CLI existe en prototype (`spk-001`), l'image de l'auxiliaire git (`adr-024`) n'existe pas encore.
MongoDB : Atlas sur AWS en profil partagé, conteneur sans port publié sur le poste (`adr-018`, `adr-025`).
Les pratiques EKS et CloudFront de l'entreprise sont à obtenir (`architecture#q28`) ; un déploiement partagé attend la revue de l'exception `adr-002`.

## Carte capabilities → architecture

Les capabilities `retired` ne sont pas reprises ; un emplacement à créer est `[hypothèse]`.

| Capability ou zone | Vit dans | Régie par |
|---|---|---|
| `cap-acces` | à créer : un adapter d'IdentityPort sous `agf-studio-back:src/main/java/fr/bpifrance/agfstudio/infrastructure/` ; aucune connexion n'existe `[observé]` | `adr-003`, `adr-005`, `adr-025` |
| `cap-administration` | à créer : l'agrégat espace sous `agf-studio-back:src/main/java/fr/bpifrance/agfstudio/application/` ; aujourd'hui le catalogue des vaults configurés `[observé]` (`agf-studio-back:src/main/java/fr/bpifrance/agfstudio/infrastructure/out/vault/ConfiguredVaultCatalogAdapter.java`) | `adr-018`, `adr-019`, `adr-022`, `adr-015`, `adr-025` |
| `cap-consultation` (liste, page, aperçu) | `agf-studio-back:src/main/java/fr/bpifrance/agfstudio/application/` (`ListArtifactsService`, `GetArtifactService`, `GetVaultOverviewService`) `[observé]` et `agf-studio-front:src/app/artifacts/` | `adr-015`, `adr-016`, `adr-001`, `adr-004` |
| `cap-navigation` | `agf-studio-back:src/main/java/fr/bpifrance/agfstudio/application/GetArtifactLinksService.java` `[observé]` ; le graphe est à créer | `adr-015`, `adr-016`, `adr-001` |
| `cap-historique` | `agf-studio-back:src/main/java/fr/bpifrance/agfstudio/infrastructure/out/vault/JGitArtifactHistoryAdapter.java` `[observé]` ; le diff est à créer | `adr-017`, `adr-016` |
| `cap-super-agent` | `agf-studio-back:src/main/java/fr/bpifrance/agfstudio/infrastructure/out/agent/` (runtime, prototype) et `…/infrastructure/local/` (workflow de la marche locale) `[observé]` ; à créer : l'adapter des pods de session et de l'auxiliaire git, l'agrégat conversation | `adr-024`, `adr-007`, `adr-019`, `adr-021`, `adr-020`, `adr-014`, `adr-025` |
| `cap-mesure-usage` | à créer : un adapter d'UsageEventPort et les événements d'usage dans MongoDB | `adr-018`, `adr-019` |
| `cap-nfr` | transverse | conventions, `adr-012`, `adr-002`, `adr-015`, `adr-025` |

## Écarts

| adr | Composant | Plan de mise en conformité |
|---|---|---|
| `adr-027` | Continuation locale : prototype du processus PID1 et preuve mécanique isolée dans `agf-studio-back:container/continuity/` ; transport, intégration et contexte fournisseur réel non prouvés. | sty-107 lie le contrôle signé, les courses de révocation/génération, le retour de revue et la reprise native ; preuve réelle du harnais soumise à autorisation distincte. Aucun mécanisme EKS ni magasin persistant de contexte fournisseur n'est ajouté. |
| `adr-012` | `agf-studio-back` n'a aucun test d'architecture (ArchUnit) (`architecture#q1`) ; `infrastructure/local` (workflow local) et `infrastructure/config` restent hors des quatre couches ; aucun des ports sortants de la plateforme n'est dans `agf-studio-back:src/main/java/fr/bpifrance/agfstudio/domain/port/outbound/` (`AgentRuntimePort`, `SpaceRepositoryGitPort`, `SecretCipherPort`, `IdentityPort`, `UsageEventPort`, `GitLabTokenPort`), qui ne porte que les huit ports de lecture. | ArchUnit ajouté par la prochaine story du back end ; chaque port à la première story qui l'utilise (`ftr-002`, `ftr-007`) ; `infrastructure/local` disparaît quand l'auxiliaire git du pod le remplace (`adr-024`). |
| `adr-015` | `agf-studio-back:src/main/java/fr/bpifrance/agfstudio/infrastructure/out/vault/FileSystemArtifactReaderAdapter.java` lit lui-même le frontmatter, faute de script d'agf-method qui liste les artefacts (lecture provisoire). | Remplacé par le script quand agf-method l'aura ; lacune remontée. |
| `adr-016` | `FileSystemDecisionLogAdapter` lit encore les fichiers d'artefact et `product-delivery/history/*.md` lui-même, les statuts et familles viennent de `ArtifactFamily.ofStatus` (statique), et `resolve --artefact` n'est utilisé que par `MethodHelpProjection` et `LocalWorkflowChecks`. | Passer par `agf-method entries list` et `resolve --artefact` dans la prochaine story du back end qui touche le journal ou les statuts ; lacune remontée. |
| `adr-023` | Ni relecture du HEAD au démarrage ou à intervalle, ni route `refresh` dans `agf-studio-back` (`architecture#q22`). | La feature qui porte `refresh`, ou `ftr-004` pour la relecture après fusion. |
| `adr-001` | `agf-studio-front` n'a ni fichier de tokens du design system ni polices sous `public/fonts/` (`agf-studio-front:src/styles.css`, `architecture#q20`). | Écran par écran. |
| `adr-018`, `adr-019`, `adr-020`, `adr-021`, `adr-017`, `adr-024` | Le prototype e76f2c4 possède une session et un flux, mais son store reste en mémoire, la fin de tour libère seulement le verrou et la relecture retourne Review.empty : ni persistance chiffrée, ni contexte durable, ni reprise des événements, ni approbation, fusion ou relecture source durables. L’accord ABD reste architecture#q29. | sty-078 à sty-082, à relire contre `adr-024`, complètent ces invariants dans le moteur existant, avec preuves indépendantes avant livraison. |
| `adr-024` | La marche locale monte un worktree dans le conteneur et pilote git depuis le back end [observé] (`agf-studio-back:src/main/java/fr/bpifrance/agfstudio/infrastructure/out/agent/DockerContainerEngine.java`, `agf-studio-back:src/main/java/fr/bpifrance/agfstudio/infrastructure/local/LocalEvolutionWorkflow.java`) ; ni auxiliaire séparé ni agrégat conversation durable. | ftr-015 porte le pod Docker, l'approbation et la publication durables, le contrôle et la reprise ; contrat dans `product-knowledge/architecture/documents/runtime-isole-durable.md`. sty-090 prépare le protocole, sty-091 le chiffrement partagé ; les garanties locales existantes restent en vigueur avant activation complète. |
| `adr-003`, `adr-022` | Aucune connexion GitHub OAuth ; aucun pod ni volume d'espace. | Tranche partagée. |
| `adr-015` | Délai des scripts de 5 s par défaut (`agf-studio-back:src/main/java/fr/bpifrance/agfstudio/infrastructure/out/vault/AgfMethodIncomingLinksAdapter.java`), là où l'ADR demande 10 s. | 10 s par la prochaine story du back end. |
| `adr-025` | Port du back end publié sans restriction d'adresse à vérifier ; aucun déploiement EKS. | Publication du port du conteneur sur 127.0.0.1 du poste seulement, le back end écoutant sur ses interfaces dans son conteneur (`adr-025`, pas de `server.address` à 127.0.0.1) ; EKS avec la tranche partagée. |
| `adr-025`, `adr-023` | adr-025 écrit que le back end ne garde aucun clone de repository de code et que seul `vaults/<trigramme>/` vit dans le dossier des données ; adr-023 (architecture#d89, d92) lui donne un clone par repository lié, dans `code/<trigramme>/<repository>/` ; adr-023 prime sur ces points. Le back end ne clone pas encore le code, et le limiteur d'adr-015 (8 agrégations de vaults distincts) est inférieur aux dix espaces d'adr-022. | Un ADR qui remplace adr-025 reprend ce point ; la story qui lie un repository (`req-066`) construit les clones. |
| `adr-025` | Profil local hors pod : le back end lit et publie le vault par le clone du chemin du catalogue `agf-studio.vaults` (`adr-009`) ; ni `~/.agf-studio/vaults/<trigramme>/`, ni jeton du vault exigé et vérifié au démarrage, ni refus des credentials git du poste. `LocalEvolutionGit` pousse la branche principale du profil éphémère avec `AGF_STUDIO_GIT_TOKEN` (`agf-studio.workflow.git-token`) ; le profil complet ne lit jamais cette variable (`ftr-008#d10`). | ftr-015 construit le profil complet et son clone de lecture, y compris l'avance rapide après publication et la relecture au plus toutes les 30 secondes d'adr-023 ; cette preuve de fraîcheur conditionne celle de ftr-027. Les credentials et espaces ont leurs prérequis partagés sty-089 et sty-091. `AGF_STUDIO_GIT_TOKEN` et `LocalEvolutionGit` restent tels quels, pour le seul profil éphémère, et disparaissent avec `infrastructure/local` (écart d'`adr-012`), pas avec l'activation du profil complet (sty-106). |
| `adr-007` | Le dépôt des fichiers joints suppose un worktree que le pod de session n'a pas (`adr-024`). | L'ADR qui remplacera `adr-007` (`architecture#q44`) ; d'ici là, la marche locale dépose dans `inbox/` du worktree. |
| `adr-025` | Aucun jeton de lancement : l'API locale répond sans authentification connexion éteinte, et une session Docker la joint par l'hôte (`host.docker.internal`). | En vigueur dès l'acceptation : la prochaine story du back end et du front locaux (sty-078, sty-084) ajoute le jeton à usage unique, le cookie exigé sur toute route et le contrôle d'`Origin` ; `req-058` est à compléter par l'Analyst. |
| `adr-015` | Le validateur partagé de 00ede80 accepte encore un préfixe arbitraire de trois lettres ; les formes cap-* et sc-* sont déjà prises en charge. | `sty-076` : aligner le validateur et les cinq schémas OpenAPI existants sur les types enregistrés, avec les preuves 400 avant processus et 404 pour une forme connue absente. |
| `adr-015`, `adr-008` | `AgfMethodProcessLimiter` existe (57b4744) mais libère la place d'un contrôle de workflow local qui finit en `process-cleanup-unconfirmed` sans récolte confirmée (`agf-studio-back:src/main/java/fr/bpifrance/agfstudio/infrastructure/out/method/AgfMethodProcessLimiter.java`) ; les preuves de concurrence, de nettoyage et d'interface utilisateur ne sont pas acquises par l'acceptation documentaire. | `sty-076` : matrice 13+2+2, plafond partagé, échéances, mutualisation, annulation/récolte et parcours local ; mettre le contrôle de workflow en quarantaine comme une feuille, ou décider que le plafond est au mieux pour ce cas. Exception d'`adr-008` à revoir avant partage ou le 2026-11-15. |
| `adr-015`, `adr-022` | Le limiteur ne tient pas à dix espaces : mesuré le 2026-11-01 sur un vault de 190 artefacts à questions, une lecture d'accueil coûte environ 25 (0.11.0) à 45 (0.12.0) secondes-processus pour 4 places ; dix espaces chargés ensemble reçoivent 10 refus sur 10, deux espaces suffisent à échouer sur 0.12.0 (rapport 80). Les refus écrivent une trace d'erreur complète (jusqu'à 944 Mo de journal en 80 s), les espaces n'ont pas de part équitable, et les clients qui ignorent `Retry-After` gardent 100 % de refus. | Solution de fond (architecture#d99) : `agf-method entries list --all`, qui ramène la lecture d'accueil de ~190 appels à 4 (~1 s, rapport 61) ; demande déposée dans l'inbox de l'umbrella. Valeurs provisoires à poser [hypothèse] et à mesurer : 12 agrégations, file de 48, pool de questions de 12, places à mesurer à 12, 16 et 24 ; trace des refus sans pile ; part par agrégation ; attente de `Retry-After` par le front. |
| `adr-020`, `adr-024` | Le prototype e76f2c4 est démontré avec le vrai CLI (`sty-086#d5`) : agf-git désactivé, permissions refusées avec leur raison, version vérifiée au démarrage ; l'image de session épingle agf-method 0.11.0 alors que le back end prend en charge 0.11.0 et 0.12.0. | Deuxième étiquette d'image ou démarrage refusé sur une autre version : à décider (aucune question n'est encore posée) ; `sty-078` réutilise ce moteur. |
| `adr-018` | Aucun agrégat espace, membre ni pseudonyme. | `ftr-002`, `ftr-005`. |
| `adr-019` | Aucun `SecretCipherPort` ni AES dans `agf-studio-back` ; seul le masque du profil local existe (`agf-studio-back:src/main/java/fr/bpifrance/agfstudio/infrastructure/local/SecretMask.java`). | `ftr-002` (clé exigée au démarrage, `adr-025`), `ftr-007`. |
| `adr-004` | Les routes de conversation et l'aide Méthode de ftr-011 n'ont que leurs contrats `contracts/` ; aucune n'est dans `agf-studio-back:contracts/openapi.yaml`. | ftr-011 les porte dans le fichier OpenAPI en les construisant. |
| `adr-014` | Aucun FactoryRunPort. | La feature qui porte `runs` (`architecture#q39`). |
| `adr-005`, `adr-025` | Aucune route `session` ; `agf-studio-back:src/main/resources/application-local.yaml` cite encore l'ancienne règle du jeton Copilot, que `adr-005` remplace ; aucun réglage de connexion ni contrôle des secrets du diff. | `ftr-007` ; pour `adr-025`, aussi `ftr-002` (connexion éteinte, `architecture#d10`) et `ftr-008`. |

## Reporté

- Plus de deux rôles dans un espace : deux rôles, utilisateur et viewer, seul l'utilisateur lie (`prd#d51`) ; le périmètre du viewer reste à décider (`prd#q25`).
- La délégation GitLab par utilisateur : à décider quand l'outil s'ouvre au-delà du premier cercle (`prd#d30`).
- La réutilisation du runtime d'agf-orchestrator : à la revue d'`adr-014`, quand l'orchestrateur aura séparé son runtime de ses workflows.
- HashiCorp Vault pour les clés : à décider si la sécurité le demande (`adr-019`).
- Plusieurs exemplaires du back end : un seul au MVP, le volume EBS ne s'attachant qu'à un nœud et une zone ; un volume partagé (EFS) le permettrait (`adr-025`, `adr-022`).
- Un proxy de sortie pour les sessions sur le poste : écarté pour l'instant, la sortie reste ouverte et l'API locale est fermée par le jeton de lancement (`adr-025`) ; à reprendre si l'agent ne doit plus joindre les services du poste ni le réseau local.
- La recherche à grande échelle : la liste se filtre dans le back end (`?type=`, `?status=`) ; à décider au-delà de quelques milliers d'artefacts `[hypothèse]`.
- La supervision, les traces et les logs : à décider avec le déploiement partagé.
- Un pool de pods de session pré-démarrés : un pod se crée en quelques secondes `[hypothèse]` ; à décider quand le temps d'ouverture d'une conversation aura été mesuré (`adr-024`).

## Questions ouvertes

- **q1** · 2026-10-20 · open · Le test d'architecture d'agf-studio-back doit-il garder plus que la règle du domaine (le domaine ne dépend d'aucun framework), par exemple que l'application ne dépend que du domaine et qu'aucun adapter n'en importe un autre ? agf-studio-back nomme déjà sa couche externe infrastructure (infrastructure/in, infrastructure/out), comme ck:2-architecture#2-1-architecture-hexagonale-java@4853a77, mais n'a encore aucun test d'architecture (agf-studio-back:pom.xml, agf-studio-back:src/test/java/).
  - Posée par : exécution headless
  - Responsable : sponsor
  - Bloquante : non
  - À revoir le : 2026-11-20
- **q19** · 2026-10-20 · open · Les artefacts s'adressent-ils par leur ID dans les URI de l'API, malgré la contrainte ck:2-architecture#2-3-conception-d-api-rest@a02aa42 qui veut des identifiants techniques (UUID) et jamais d'identifiant fonctionnel ? Le vault n'a pas d'UUID : l'identité d'un artefact est son ID (req-014, opp-013) et les cinq documents vivants n'ont que leur nom de type. Les conventions de l'API (enveloppe data, format d'erreur, pagination, documentation OpenAPI) sont une [hypothèse] tant que cette question et celle des conventions ne sont pas tranchées.
  - Posée par : exécution headless
  - Responsable : Architect
  - Bloquante : non
  - À revoir le : 2026-11-20
- **q20** · 2026-10-20 · open · Quelle est la licence de Bricolage Grotesque et de Hanken Grotesk, et comment le front obtient-il leurs fichiers (design#q18) ? La copie du design system ne contient ni les fichiers ni la licence ; JetBrains Mono est sous SIL OFL 1.1 [observé] (bmad-ihm:frontend/public/fonts/LICENSE-JetBrainsMono-OFL.txt). Non vérifié tant que les fichiers ne sont pas obtenus et leurs licences lues.
  - Posée par : exécution headless
  - Responsable : product owner d'agf-studio
  - Bloquante : non
  - À revoir le : 2026-11-20
- **q21** · 2026-10-20 · open · Quelle bibliothèque de graphe pour le front ? Le code n'en a aucune (bmad-ihm:frontend/package.json) et le graphe local et le graphe global doivent rendre le nœud en radius-sm, le trait de 1,5 px et la flèche du design (design#cp5) ; le choix dépend de ce que le design autorise (design#q11, design#q12) et se fait à la première feature de graphe.
  - Posée par : exécution headless
  - Responsable : Architect
  - Bloquante : non
  - À revoir le : 2026-11-15
- **q22** · 2026-10-20 · open · L'action « actualiser » existe-t-elle dans l'expérience, ou faut-il retirer la route refresh ? adr-023 la garde comme relecture forcée du remote, mais EXPERIENCE.md ne la décrit pas et aucun requirement ne la demande.
  - Posée par : exécution headless
  - Responsable : UX Designer
  - Bloquante : non
  - À revoir le : 2026-11-15
- **q27** · 2026-10-20 · open · Le jeton du vault a-t-il le droit de pousser en avance rapide sur la branche principale protégée de GitLab, et avec quel rôle minimal de son compte ? adr-024 fixe les prérequis de protection (main et agf-studio/*), la fusion en avance rapide et la résolution des conflits par le super agent arbitrée par l'utilisateur ; adr-024 sérialise les fusions d'un espace par le verrou d'espace ; adr-024 fait corriger par le super agent une erreur du contrôle. Reste seulement ce droit, qu'adr-025 tient pour [hypothèse] faute de pouvoir le vérifier sans pousser.
  - Posée par : product owner d'agf-studio
  - Responsable : Architect
  - Bloquante : non
  - À revoir le : 2026-11-20
- **q28** · 2026-10-20 · open · Quelles sont les pratiques de l'entreprise pour EKS, Kubernetes et CloudFront (compte AWS, réseau, ingress, volumes persistants, images autorisées, sortie vers GitHub et GitLab) ? Elles sont non documentées dans les contraintes d'entreprise : à demander à l'équipe qui gère AWS avant le déploiement partagé (adr-025, adr-024, prd#q15).
  - Posée par : Architect
  - Responsable : Architect
  - Bloquante : non
  - À revoir le : 2026-11-20
- **q29** · 2026-10-20 · open · L'équipe ABD valide-t-elle MongoDB pour agf-studio (conteneur en local, MongoDB Atlas sur AWS, adr-018) ? La contrainte ck:4-bases-de-donnees-offre-de-service@3988ff9 impose de la contacter avant tout choix ou provisionnement.
  - Posée par : Architect
  - Responsable : product owner d'agf-studio
  - Bloquante : non
  - À revoir le : 2026-11-20
- **q31** · 2026-10-20 · open · La connexion par GitHub OAuth (adr-003) respecte-t-elle ck:7-securite#7-6-oidc-oauth2@6630f5f (Authorization Code avec PKCE, validation d'un jeton OIDC signé, durées de vie de la doctrine) ? GitHub OAuth n'est pas un fournisseur OIDC : si la conformité ne se prouve pas, il faut demander une dérogation à la sécurité de l'entreprise, enregistrée en décision de type exception, avant tout déploiement partagé.
  - Posée par : Architect
  - Responsable : product owner d'agf-studio
  - Bloquante : non
  - À revoir le : 2026-11-20
- **q32** · 2026-10-20 · open · Spring Boot 3.5 n'est plus maintenu en open source depuis le 2026-06-30 (3.5.16, dernière version) [document] (spring.io, 2026-06-25) : la revue de l'exception adr-002 du 2026-11-15 passe-t-elle à Spring Boot 4, et donc à la version de Spring Data MongoDB qui va avec (adr-018), avant la première story ?
  - Posée par : Architect
  - Responsable : Architect
  - Bloquante : non
  - À revoir le : 2026-11-15
- **q36** · 2026-10-21 · open · Le runtime des conversations (adr-024, adr-014) et le lanceur de la factory partagent-ils une même image de conteneur et un même profil de harnais ? Les deux font tourner un Copilot CLI dans un conteneur avec les skills d'agf-method ; l'orchestrateur construit une image de base et un harnais par recette, avec des profils d'identifiants nommés [document] (README d'agf-orchestrator, sections « Environment » et « The harness contract »), alors qu'agf-studio a sa propre image de session, en prototype seulement (spk-001), et une image d'auxiliaire git à construire. Les partager réduirait la duplication d'adr-014 mais lie le calendrier d'agf-studio à celui de l'orchestrateur ; à trancher avant d'écrire l'image de session définitive.
  - Posée par : exécution headless
  - Responsable : Architect
  - Bloquante : non
  - À revoir le : 2026-11-20
- **q38** · 2026-10-22 · open · Pour la tranche partagée (prd#d41), comment agf-studio lit-il l'habilitation « agf-studio » d'un trigramme, qui place la personne dans le groupe de l'annuaire attaché au trigramme (prd#d28), alors que la connexion passe par le compte GitHub géré et le SSO de l'entreprise (prd#d30, adr-003) ? Piste [hypothèse] : les groupes du fournisseur d'identité reliés à des équipes GitHub, lues avec le jeton de l'utilisateur ; sinon un accès en lecture à l'annuaire. Sur le poste, la liste de logins de la configuration en tient lieu (adr-005). À vérifier avec l'équipe qui administre l'entreprise GitHub et l'annuaire.
  - Posée par : Architect (agf-architecture, séance du product owner d'agf-studio)
  - Responsable : Architect
  - Bloquante : non
  - À revoir le : 2026-11-20
- **q39** · 2026-10-22 · open · Comment le back end d'agf-studio atteint-il l'orchestrateur pour lancer un run et en lire l'état, par le port FactoryRunPort d'adr-014 ? Aujourd'hui un run se lance par la commande `agf-run` sur Temporal et ses événements sont écrits dans des fichiers du dossier de run [document] (README d'agf-orchestrator, sections « Run a product queue » et « A run ») ; aucune API n'existe. Pistes [hypothèse] : la commande et la lecture des dossiers de run sur le poste (tranche locale, prd#d41), puis une API de l'orchestrateur ou le client Temporal depuis le réseau du back end sur EKS (réseau, authentification et identité de l'utilisateur demandeur à fixer, architecture#q28).
  - Posée par : Architect (agf-architecture, séance du product owner d'agf-studio)
  - Responsable : Architect
  - Bloquante : non
  - À revoir le : 2026-11-20
- **q40** · 2026-10-22 · open · Comment l'écran des repositories liés (sc-009) montre-t-il un `kind` que le contrat repositories envoie tel qu'il est écrit, en particulier la valeur machine `acceptance` d'agf-studio-acceptance ? [hypothèse] : le back end ne traduit pas le kind, l'experience dit le libellé affiché (par exemple « tests d'acceptation »), sans changer le contrat.
  - Posée par : exécution headless
  - Responsable : UX Designer
  - Bloquante : non
- **q41** · 2026-10-31 · open · « OK » est-il un seul geste dans l'écran de relecture, ou deux (« Valider et enregistrer le commit » pour chaque commit approuvé, puis « Terminer et publier » pour la fusion), et comment l'experience présente-t-elle la confirmation de « ce qui va entrer dans main » quand main a avancé (adr-024, étape 2) ? Le product glossary définit « OK » comme un clic unique, design#d22 et cp26 nomment deux actions, et sc-014 veut un seul bouton principal : à réconcilier dans l'experience et le glossaire.
  - Posée par : Architect
  - Responsable : UX Designer
  - Bloquante : non
  - À revoir le : 2026-11-15
- **q43** · 2026-10-31 · open · Comment le contrôle d'adr-024 tourne-t-il sous un autre utilisateur système que l'auxiliaire git sur EKS, comme adr-024 l'exige ? Sous le profil Pod Security restricted (toutes capacités retirées, pas d'escalade de privilège), un processus ne peut pas changer d'utilisateur : une unité lancerait le contrôle sous l'utilisateur de l'auxiliaire, qui lit le montage des secrets. adr-025 le règle sur le poste par un conteneur de contrôle éphémère sur un volume check/ ; sur EKS, pistes [hypothèse] : un conteneur de contrôle dans le pod, ou un Job éphémère, sans secret ni réseau, sur les arbres extraits par l'auxiliaire. Relevé par la troisième revue d'adr-025 (architecture#d57).
  - Posée par : Architect
  - Responsable : Architect
  - Bloquante : non
  - À revoir le : 2026-11-20
- **q44** · 2026-10-31 · open · Comment un fichier joint contrôlé par le back end arrive-t-il dans inbox/ de la copie de travail d'une conversation qui tourne dans un pod de session ? adr-007 le fait déposer par le back end dans le worktree, mais adr-024 ne donne au back end aucun système de fichiers de conversation et adr-025 exclut docker cp et tout montage ; piste notée par le product owner, non prioritaire : un dépôt dans la conversation puis un stockage avec empreinte, remis par un ordre de l'auxiliaire git. Mis de côté par le product owner le 2026-10-31 ; à trancher par l'ADR qui remplacera adr-007.
  - Posée par : Architect
  - Responsable : product owner d'agf-studio
  - Bloquante : non
  - À revoir le : 2026-11-20
- **q45** · 2026-11-01 · open · Comment l'architecture gère-t-elle le caractère éphémère des pods Kubernetes ? Deux points à régler : (1) le pod de session perd son clone frais du vault, le clone de chaque repository de code et sa branche non poussée à chaque redémarrage ou éviction (adr-024 : branche poussée et branche `wip`, reprise `resume`) ; le coût du clonage à chaque création de pod (temps, bande passante GitLab, jeton de lecture) et la perte d'un tour en cours restent à mesurer ; (2) le pod du back end lui-même est éphémère : son clone de lecture du vault par espace (volume EBS d'un seul nœud, adr-023) doit se reconstruire seul au redémarrage, et les verrous et opérations durables (adr-024) ne doivent dépendre d'aucun état du pod. À décider : ce qui est persisté ailleurs que dans le pod, ce qui se reconstruit, et le délai de reprise acceptable pour l'utilisateur.
  - Posée par : Architect
  - Responsable : Architect
  - Bloquante : non
  - À revoir le : 2026-11-20
- **q47** · 2026-11-01 · open · La revue indépendante du protocole git-auxiliary et des contrats de runtime de ftr-015 confirme-t-elle les octets signés, la barrière fence, les frontières de persistance et la matrice de reprise ? La préparation a vérifié les décisions et le code existants, mais la revue adversaire indépendante est confiée au prochain agent avant ready des enablers ; les payloads métier restent à spécifier avant les stories de runtime.
  - Posée par : exécution headless
  - Responsable : Architect
  - Bloquante : non
  - À revoir le : 2026-11-02

## Décisions

- **d3** · 2026-10-21 · Les trois repositories d'agf-studio gardent le rôle (`kind`) que la migration a lu : agf-studio-back est « back end », agf-studio-front est « front end », agf-studio-acceptance est `acceptance`. Les trois commentaires [hypothèse] de la migration sont retirés.
  - Raison : `kind` est du texte libre, et `acceptance` est la seule valeur que les scripts lisent : la migration l'a tirée du nom du repository agf-studio-acceptance, qui est bien le repository des tests d'acceptation `[observé]` (nom et contenu du fichier du repository). « back end » et « front end » reprennent le rôle déjà écrit dans l'architecture `[observé]`. Confirmation par le coordinateur, délégué du product owner.
  - Décidé par : coordinateur (délégation du product owner, 2026-10-21)
- **d7** · 2026-10-22 · Porte du relecteur sur adr-005 et adr-025 : acceptées après corrections. Trois revues en contexte neuf (vérification et adversariale) ; la première a refusé adr-005 (contradiction avec adr-025, jeton Copilot), la deuxième a refusé un jeton unique de l'organisation, la troisième a demandé le canal par l'entrée standard, le cycle de vie des conteneurs, le trigramme démo imposé, un trigramme par clone, « OK » refusé sans jeton du vault et le contrôle des secrets ; toutes les corrections sont faites (ftr-007#d5, ftr-007#d6).
  - Raison : Les règles sont vérifiables par un relecteur ; les faits GitHub viennent de la documentation de GitHub ; l'effet sur ftr-002 est la question architecture#q37.
  - Décidé par : Architect (agf-architecture, séance du product owner d'agf-studio)
- **d8** · 2026-10-22 · Passage de adr-025 au statut accepted confirmé : La règle est vérifiable par un relecteur ou un contrôle, pas un souhait, et les technologies qu'elle nomme ont une version vérifiée au moment de la rédaction. ; La revue du reviewer a eu lieu sur cette décision : l'angle de vérification et l'angle adversaire, avec le verdict donné en ligne.
  - Raison : confirmé par product owner d'agf-studio
  - Décidé par : product owner d'agf-studio
- **d9** · 2026-10-22 · Passage de adr-005 au statut accepted confirmé : La règle est vérifiable par un relecteur ou un contrôle, pas un souhait, et les technologies qu'elle nomme ont une version vérifiée au moment de la rédaction. ; La revue du reviewer a eu lieu sur cette décision : l'angle de vérification et l'angle adversaire, avec le verdict donné en ligne.
  - Raison : confirmé par product owner d'agf-studio
  - Décidé par : product owner d'agf-studio
- **d10** · 2026-10-22 · Les deux règles d'adr-025 communes au profil local valent pour ftr-002, connexion éteinte : le jeton Copilot passe au conteneur de session par son entrée standard (adr-005), et le diff d'une conversation est contrôlé contre les secrets avant chaque commit, un diff refusé le disant dans la conversation ; elles se livrent dans ftr-002, pas seulement dans ftr-007. Le contrat conversations de ftr-002 cite adr-025 d'avant le regroupement, et les stories sty-020, sty-022 et sty-024 sont à reprendre sur ces deux règles avant leur construction.
  - Raison : Réponse du product owner d'agf-studio à architecture#q37 [déclaré] (2026-10-22) : oui, les deux règles s'appliquent aussi connexion éteinte ; adr-025 les place déjà dans les deux réglages du profil local.
  - Alternatives écartées : Livrer les deux règles dans ftr-007 seulement : écarté, ftr-002 laisserait passer le jeton Copilot par la configuration du conteneur et commiterait un diff sans contrôle des secrets.
  - Décidé par : Architect (agf-architecture, séance du product owner d'agf-studio)
- **d11** · 2026-10-22 · Les contrats de la plateforme sont nommés dans la section Contrats de l'architecture, chacun avec la feature qui l'écrit dans son dossier contracts/ (adr-004) : conversations, conversation-stream et conversation-review par ftr-002 ; space-setup et space-progress par ftr-004 ; repositories par ftr-005 ; session, spaces et space-gitlab-tokens par ftr-007 ; neurones-token et neurones-links par ftr-009 ; vault-graph, refresh et runs restent à écrire par la feature qui les porte.
  - Raison : Les dossiers contracts/ de ces features existent et la section Contrats les liste avec leurs routes [observé] ; architecture#q33 citait adr-004, regroupée dans adr-004.
  - Décidé par : Architect (agf-architecture, séance du product owner d'agf-studio)
- **d12** · 2026-10-22 · Porte du relecteur sur adr-025 : acceptée après corrections, faites : un seul port GitLabTokenPort et ses deux adapters, noms des trois variables fixés, jeton du vault donné mais inutilisable refuse « OK », variable absente sans blocage au démarrage, droit de push sur branche protégée laissé en hypothèse liée à architecture#q27, pas d'écran des jetons connexion éteinte, push connexion éteinte rattaché à ftr-008 (req-059#ac12).
  - Raison : Revue en contexte neuf (vérification et adversariale) du 2026-10-22.
  - Décidé par : Architect (agf-architecture, séance du product owner d'agf-studio)
- **d13** · 2026-10-22 · Passage de adr-025 au statut accepted confirmé : La règle est vérifiable par un relecteur ou un contrôle, pas un souhait, et les technologies qu'elle nomme ont une version vérifiée au moment de la rédaction. ; La revue du reviewer a eu lieu sur cette décision : l'angle de vérification et l'angle adversaire, avec le verdict donné en ligne.
  - Raison : confirmé par product owner d'agf-studio
  - Décidé par : product owner d'agf-studio
- **d14** · 2026-10-22 · Porte du relecteur sur adr-024, adr-023, adr-025 et adr-007 : adr-023 et adr-007 acceptées ; adr-024 et adr-025 acceptées après corrections, faites : aucun jeton n'est écrit dans un clone monté (adr-025, adr-024), et la règle est portée par adr-025 pour toute la puce « Guide ». req-067#ac6 et ac12 vérifient le refus avant tout dépôt. ftr-004 et ses requirements : correcte.
  - Raison : Revues en contexte neuf du 2026-10-22 (deux passes : cas limites et porte, puis passe courte critique et élevée).
  - Décidé par : Architect (agf-architecture, séance du product owner d'agf-studio)
- **d15** · 2026-10-22 · Passage de adr-024 au statut accepted confirmé : La règle est vérifiable par un relecteur ou un contrôle, pas un souhait, et les technologies qu'elle nomme ont une version vérifiée au moment de la rédaction. ; La revue du reviewer a eu lieu sur cette décision : l'angle de vérification et l'angle adversaire, avec le verdict donné en ligne.
  - Raison : confirmé par product owner d'agf-studio
  - Décidé par : product owner d'agf-studio
- **d16** · 2026-10-22 · Passage de adr-023 au statut accepted confirmé : La règle est vérifiable par un relecteur ou un contrôle, pas un souhait, et les technologies qu'elle nomme ont une version vérifiée au moment de la rédaction. ; La revue du reviewer a eu lieu sur cette décision : l'angle de vérification et l'angle adversaire, avec le verdict donné en ligne.
  - Raison : confirmé par product owner d'agf-studio
  - Décidé par : product owner d'agf-studio
- **d17** · 2026-10-22 · Passage de adr-007 au statut accepted confirmé : La règle est vérifiable par un relecteur ou un contrôle, pas un souhait, et les technologies qu'elle nomme ont une version vérifiée au moment de la rédaction. ; La revue du reviewer a eu lieu sur cette décision : l'angle de vérification et l'angle adversaire, avec le verdict donné en ligne.
  - Raison : confirmé par product owner d'agf-studio
  - Décidé par : product owner d'agf-studio
- **d18** · 2026-10-22 · Passage de adr-025 au statut accepted confirmé : La règle est vérifiable par un relecteur ou un contrôle, pas un souhait, et les technologies qu'elle nomme ont une version vérifiée au moment de la rédaction. ; La revue du reviewer a eu lieu sur cette décision : l'angle de vérification et l'angle adversaire, avec le verdict donné en ligne.
  - Raison : confirmé par product owner d'agf-studio
  - Décidé par : product owner d'agf-studio
- **d19** · 2026-10-29 · Porte indépendante mission21 sur adr-015 : acceptée. Verdict global : bon. Checklist, vérification et adversarial exécutés séquentiellement sur a7156b4, indépendamment des auteurs11/19.
  - Raison : F4 corrigé : validation stricte des types enregistrés, adoption du validateur partagé et des cinq opérations OpenAPI explicitement confiée à sty-076 ; compatibilité cap/sc conservée. Méthode0.11.0 et motifs vérifiés. Les choix de déploiement et de borne d’adr-015 sont conservés ; adoption non déclarée réalisée.
  - Décidé par : reviewer
- **d20** · 2026-10-29 · Porte indépendante mission21 sur adr-015 : acceptée. Verdict global : bon. Checklist, vérification et adversarial exécutés séquentiellement sur a7156b4, indépendamment des auteurs11/19.
  - Raison : F1/F2 corrigés : matrice13+2+2 vérifiée dans le package0.11.0,500clés totales avant filtrage, erreurs distinctes ; AgfMethodProcessLimiter partagé quatre processus/FIFO16, coordination hors feuilles, admission8vaults/16clients, échéance absolue, annulation/récolte/quarantaine. Deux implémentations ne peuvent plus choisir un coordinateur bloquant les feuilles. Preuves runtime exigées de sty-076.
  - Décidé par : reviewer
- **d21** · 2026-10-29 · Porte indépendante mission21 sur adr-008 : acceptée. Verdict global : bon. Checklist, vérification et adversarial exécutés séquentiellement sur a7156b4, indépendamment des auteurs11/19.
  - Raison : F3 corrigé : source REST a02aa42 relue, route à deux collections et artifactKey obligatoire ; exception uniquement aux deux lectures GET locales pour identifiants fonctionnels et délai synchrone, risques/parades et réexamen avant partage ou2026-11-15. Aucune conformité globale ni activation partagée accordée.
  - Décidé par : reviewer
- **d22** · 2026-10-29 · Passage de adr-015 au statut accepted confirmé : La règle est vérifiable par un relecteur ou un contrôle, pas un souhait, et les technologies qu'elle nomme ont une version vérifiée au moment de la rédaction. ; La revue du reviewer a eu lieu sur cette décision : l'angle de vérification et l'angle adversaire, avec le verdict donné en ligne.
  - Raison : confirmé par reviewer
  - Décidé par : reviewer
- **d23** · 2026-10-29 · Passage de adr-015 au statut accepted confirmé : La règle est vérifiable par un relecteur ou un contrôle, pas un souhait, et les technologies qu'elle nomme ont une version vérifiée au moment de la rédaction. ; La revue du reviewer a eu lieu sur cette décision : l'angle de vérification et l'angle adversaire, avec le verdict donné en ligne.
  - Raison : confirmé par reviewer
  - Décidé par : reviewer
- **d24** · 2026-10-29 · Passage de adr-008 au statut accepted confirmé : La règle est vérifiable par un relecteur ou un contrôle, pas un souhait, et les technologies qu'elle nomme ont une version vérifiée au moment de la rédaction. ; La revue du reviewer a eu lieu sur cette décision : l'angle de vérification et l'angle adversaire, avec le verdict donné en ligne.
  - Raison : confirmé par reviewer
  - Décidé par : reviewer
- **d25** · 2026-10-29 · Mission 24 : adr-021 à adr-017 proposées et contrats ftr-011 rédigés sur backend 00ede80, prototype e76f2c4 inspecté. Les handlers repositories, journal, graphes et diff historique existent sur main distant ; aucune absence générale de ces handlers n’est affirmée. Les conversations y ont des contrats ; le prototype SDK/conteneur réutilisable n’est pas intégré et son stockage, contexte par tour, finalisation et relecture restent incomplets. Les nouvelles propositions attendent une revue indépendante.
  - Raison : Autocontrôle de source, aucune validation runtime ou acceptation ADR prétendue.
  - Décidé par : architecte
- **d26** · 2026-10-29 · Les tests runtime doivent exercer la frontière SDK acceptée, avec fixtures déterministes séparées d’un vrai aller-retour fournisseur. Le dry-run de 283 scénarios du repository acceptance à 0d0dd39 prouve compilation et bindings seulement ; /agent-script/{conversation}/{turn} de AgentStub reste une hypothèse non confirmée de spk-001. Aucun faux transport de production ne sera ajouté pour satisfaire cette hypothèse ; les assertions shell(uv:*) et check.py seront réconciliées avec adr-020 et la méthode actuelle.
  - Raison : Preuve en lecture seule du rapport 26 ; ne change ni le fournisseur ni les choix du rapport 18.
  - Décidé par : architecte
- **d27** · 2026-10-29 · Porte indépendante de mission 30 pour adr-021 : acceptée. Verdict global : bon. Checklist correcte, vérification solide et lentille adversaire correcte, exécutées séquentiellement dans cette revue distincte de l'auteur.
  - Raison : [document] Contexte CAS et instantané du tour, brouillons isolés, persistance chiffrée des IDs et curseurs, quota BSON avec réserve terminale, références explicites et source worktree : invariants vérifiables et cohérents avec adr-018/051. Le défaut F1 du tableau HTTP de conversations reste une correction de contrat, sans contradiction de cette règle. Acceptation documentaire uniquement ; aucun test fonctionnel, fournisseur ou statut done déduit.
  - Décidé par : reviewer
- **d28** · 2026-10-29 · Porte indépendante de mission 30 pour adr-024 : acceptée. Verdict global : bon. Checklist correcte, vérification solide et lentille adversaire correcte, exécutées séquentiellement dans cette revue distincte de l'auteur.
  - Raison : [document] Finalisation sous verrou durable, quiescence, masque/chiffrement et contrôle des secrets avant Git, reprise par intention/parent/marqueur, révision à deux têtes et génération, file de fusion et récupération après publication ambiguë : règles cohérentes avec adr-024/049 et req-059. Le profil local conditionnel d'adr-025 reste inactif. Acceptation documentaire uniquement ; aucun test fonctionnel, fournisseur ou statut done déduit.
  - Décidé par : reviewer
- **d29** · 2026-10-29 · Porte indépendante de mission 30 pour adr-020 : acceptée. Verdict global : bon. Checklist correcte, vérification solide et lentille adversaire correcte, exécutées séquentiellement dans cette revue distincte de l'auteur.
  - Raison : [document] Interfaces réelles du SDK Java 1.0.25 vérifiées : permission handler, arguments du hook avant outil, disabledSkills et skillDirectories. Analyse d'une seule commande exacte et stdin littéral possibles ; uv n'est pas le confinement. Installation épinglée et exclusion effective d'agf-git restent des contrôles de démarrage à construire. Remplacement limité d'adr-020 ; aucun ancien ticket terminé n'est réécrit. Acceptation documentaire uniquement ; aucun test fonctionnel, fournisseur ou statut done déduit.
  - Décidé par : reviewer
- **d30** · 2026-10-29 · Porte indépendante de mission 30 pour adr-017 : acceptée. Verdict global : bon. Checklist correcte, vérification solide et lentille adversaire correcte, exécutées séquentiellement dans cette revue distincte de l'auteur.
  - Raison : [document] Paquet publié diff2html 3.4.56 MIT et intégrité vérifiés ; parse/html exécutés. Hunk tronqué, texte invalide, renommage pur, binaire et perte du marqueur de fin de ligne confirment le besoin de manifeste et de texte original. Liaison innerHTML assainie et contrôles natifs cohérents avec Angular ; preuve accessible et hostile à fournir à l'implémentation. Acceptation documentaire uniquement ; aucun test fonctionnel, fournisseur ou statut done déduit.
  - Décidé par : reviewer
- **d31** · 2026-10-29 · Passage de adr-021 au statut accepted confirmé : La règle est vérifiable par un relecteur ou un contrôle, pas un souhait, et les technologies qu'elle nomme ont une version vérifiée au moment de la rédaction. ; La revue du reviewer a eu lieu sur cette décision : l'angle de vérification et l'angle adversaire, avec le verdict donné en ligne.
  - Raison : confirmé par reviewer
  - Décidé par : reviewer
- **d32** · 2026-10-29 · Passage de adr-024 au statut accepted confirmé : La règle est vérifiable par un relecteur ou un contrôle, pas un souhait, et les technologies qu'elle nomme ont une version vérifiée au moment de la rédaction. ; La revue du reviewer a eu lieu sur cette décision : l'angle de vérification et l'angle adversaire, avec le verdict donné en ligne.
  - Raison : confirmé par reviewer
  - Décidé par : reviewer
- **d33** · 2026-10-29 · Passage de adr-020 au statut accepted confirmé : La règle est vérifiable par un relecteur ou un contrôle, pas un souhait, et les technologies qu'elle nomme ont une version vérifiée au moment de la rédaction. ; La revue du reviewer a eu lieu sur cette décision : l'angle de vérification et l'angle adversaire, avec le verdict donné en ligne.
  - Raison : confirmé par reviewer
  - Décidé par : reviewer
- **d34** · 2026-10-29 · Passage de adr-017 au statut accepted confirmé : La règle est vérifiable par un relecteur ou un contrôle, pas un souhait, et les technologies qu'elle nomme ont une version vérifiée au moment de la rédaction. ; La revue du reviewer a eu lieu sur cette décision : l'angle de vérification et l'angle adversaire, avec le verdict donné en ligne.
  - Raison : confirmé par reviewer
  - Décidé par : reviewer
- **d35** · 2026-10-29 · Mission 44 — choix utilisateur de phase explicite : Docker local sans MongoDB ; conversations et exécution en mémoire, fichiers et Git conservés. adr-009 formalise une exception locale bornée, proposed et non acceptée par l’auteur : liaison configurée trois lettres vers nom de vault existant, découverte local-spaces, aucune activation de ftr-004 ni d’authentification. Les ADR acceptées restent intactes et gardent la phase durable/partagée ; la revue 40 reste celle du périmètre antérieur.
  - Raison : [déclaré] Choix utilisateur local Docker puis abandon de la persistance ; [document] catalogue VaultEntry(name,path) lu à 15c4d2e et Space{trigram,vault} distincts. Aucun code, essai fournisseur ou preuve de redémarrage ; backend39 F1 TCP reste ouvert.
  - Décidé par : architecte, auteur mission 44
- **d36** · 2026-10-29 · Autocontrôle auteur de mission 44, distinct du reviewer gate : lint d’architecture et lint adr-009 sans constat ; frontières locale/persistante, liaison explicite et absence d’auth/provisionnement décrites. Aucun verdict d’acceptation de l’ADR n’est émis. Les risques de reprise durable sont différés explicitement, le défaut de transport backend39 reste à résoudre et les preuves runtime/provider restent aux implémenteurs.
  - Raison : [mesure] Scripts installés exécutés hors réseau avec cache temporaire autorisé. Préparation de la revue indépendante, pas simulation de cette revue.
  - Décidé par : architecte, autocontrôle auteur mission 44
- **d37** · 2026-10-29 · Revue indépendante mission 46 de adr-009 : refusée en l’état, verdict global passable. Structure correcte, choix de phase et séparation local/persistant solides ; vérification du stockage technique mince. F1 élevé — Règle, État volatil : « aucun transcript écrit en cache, fichier ou journal » ne distingue pas l’historique de session et les logs du CLI Copilot 1.0.102. Son aide décrit état/configuration sous COPILOT_HOME et journaux ; la documentation primaire décrit events.jsonl. Un tmpfs reste un système de fichiers, pas une garantie aucun fichier. Aucun réglage vérifié du pin ne fonde cette promesse absolue. Correction minimale par le propriétaire : formaliser la frontière entre mémoire applicative et état technique CLI strictement volatil/isolé, sa destruction, l’interdiction de transcript sur worktree/disque persistant et de contenu sensible dans les journaux/export ; ou prouver une configuration réellement sans fichier. Ne pas relâcher masquage/secrets ni inventer une capacité SDK.
  - Raison : [document/mesure] Revue bornée du delta 46cc31f..4f86bc4, trois lentilles séquentielles consignées, lints sans constat, 55 références locales valides. Liaison exacte, refus de profils, publication local-only explicite, runtimeId neuf, conservation Git et arrêt/exclusivité restent cohérents. Identité stable d’instance distincte du runtimeId à vérifier dans l’implémentation, jamais arrêt global Docker. Les anciens ADR et verdicts 30/40 restent intacts. Runtime45 inachevé non accepté ; backend39 F1 transport reste ouvert. Aucune correction auteur effectuée.
  - Décidé par : reviewer
- **d38** · 2026-10-29 · Mission 47 — correction auteur de F1 de revue 46 : ADR081 distingue catalogue mémoire du backend et fichiers techniques du CLI dans un tmpfs privé. HOME/COPILOT_HOME et log-dir/log-level sont explicites ; aucun export/transcript automatique dans un montage persistant, image ou logs applicatifs. La promesse absolue sans fichier est retirée, sans retirer masque, secrets, confinement ni contrôle effectif ADR079. L’inspection runtime/host reste à fournir.
  - Raison : [document] Aide CLI épinglée 1.0.102 de revue46 et source container/entrypoint à ce6431f ; ces éléments ne prouvent pas la totalité du confinement. Le verdict indépendant F1 reste inchangé ; aucune auto-acceptation.
  - Décidé par : architecte, auteur mission 47
- **d39** · 2026-10-29 · Amendement utilisateur prioritaire : ADR082 proposed, supersedes adr-024 à son acceptation future, fixe le cycle local index relu → commit approuvé → continuation → fin explicite synchronisant main/fusion/push. Il prime sur les clauses incompatibles d’ADR048/049/078 et sur la publication locale-only d’ADR081 pour ce flux. Les ADR acceptées restent byte-identiques dans cette correction ; aucune revue passée ne devient acceptation de ce changement.
  - Raison : [déclaré] But courant prioritaire, branche initiale feat/test, conflit sans résolution automatique et point produit par PM/agf-prd/entries question. Contrat concret evolution-workflow.yaml ; pas de code ou de merge/push de Studio autorisé par ce document.
  - Décidé par : architecte, auteur mission 47
- **d40** · 2026-10-29 · Clarification propriétaire 47a après revue48 : la lecture synthétiquement démontrée du jeton du propre CLI par un outil uv est réelle. ADR064/067/079 fixent une frontière par session/propriétaire, non une séparation de principaux entre outils et CLI. ADR067 vise les secrets d’autrui et permet volontairement l’usage du token Neurones du propriétaire. Stdin protège Docker Config ; il ne garantit pas l’inaccessibilité via /proc. Cette preuve ne démontre pas une évasion inter-session, et l’exfiltration réseau n’a pas été tentée. Aucun nouveau broker/auth/provider imposé.
  - Raison : Les interdictions de req-032 sur API/logs, masque avant mémoire/stream et contrôles des secrets avant commit restent obligatoires et non prouvés par cette clarification. Une garantie plus forte outil-vers-CLI nécessiterait une nouvelle décision explicite ; les sources actuelles ne la portent pas. La classification de portée est une analyse propriétaire, pas un effacement du finding48 ni une acceptation du runtime. F2–F5 restent à backend50. ADR082 et les opérations staged-review/commit/completion restent inchangées ; le point produit passe déjà par entries question prd après abandon sûr, jamais par une simple notification.
  - Décidé par : architecte, clarification auteur 47a
- **d41** · 2026-10-29 · Mission53 : revue indépendante de adr-009 acceptée ; verdict global bon. Checklist, vérification et adversaire exécutés séquentiellement ; règles bornées, vérifiables et implémentables, aucun constat bloquant dans ce delta.
  - Raison : F1 de46 fermé : état technique CLI privé volatile distinct de la mémoire applicative ; pins vérifiés, preuve image toujours séparée. Clarification47a conforme à ADR064/067/079 : propres outils/CLI même confiance, aucune promesse stdin anti-exfiltration, req032 et secrets exclus conservés. Aucune acceptation de code/runtime/UI, aucune fermeture des critères persistants ni du défaut transport39.
  - Décidé par : reviewer
- **d42** · 2026-10-29 · Passage de adr-009 au statut accepted confirmé : La règle est vérifiable par un relecteur ou un contrôle, pas un souhait, et les technologies qu'elle nomme ont une version vérifiée au moment de la rédaction. ; La revue du reviewer a eu lieu sur cette décision : l'angle de vérification et l'angle adversaire, avec le verdict donné en ligne.
  - Raison : confirmé par reviewer
  - Décidé par : reviewer
- **d43** · 2026-10-29 · Mission53 : revue indépendante de adr-024 acceptée ; verdict global bon. Checklist, vérification et adversaire exécutés séquentiellement ; règles bornées, vérifiables et implémentables, aucun constat bloquant dans ce delta.
  - Raison : But utilisateur explicite : stage et diff avant commit, arbre/parent exacts sous verrou, répétitions et stale detection ; completion distincte FF-only/merge/check/push, conflit sans résolution automatique vers vrai point PRD, ancien merges local refusé. Git/méthode opèrent sur primitives existantes ; échecs et publication inconnue explicites. Aucune acceptation de code/runtime/UI, aucune fermeture des critères persistants ni du défaut transport39.
  - Décidé par : reviewer
- **d44** · 2026-10-29 · Passage de adr-024 au statut accepted confirmé : La règle est vérifiable par un relecteur ou un contrôle, pas un souhait, et les technologies qu'elle nomme ont une version vérifiée au moment de la rédaction. ; La revue du reviewer a eu lieu sur cette décision : l'angle de vérification et l'angle adversaire, avec le verdict donné en ligne.
  - Raison : confirmé par reviewer
  - Décidé par : reviewer
- **d45** · 2026-10-31 · Porte du relecteur sur adr-024 (pod de session, auxiliaire git, clone de lecture par espace) : acceptée après corrections. Trois revues indépendantes en contexte neuf le 2026-10-31 : la première a refusé (API de l'auxiliaire joignable par le shell de l'agent sur localhost, clones de code et volumes, open vs resume, destruction avec travail non poussé, profil local contre adr-025) ; la deuxième a refusé (.git inscriptible par l'agent et exécuté par l'auxiliaire, secret du pod en clair, clôture par génération, pod abandonné) ; la troisième a jugé passable (isolation réseau sans mécanisme, numéros d'ordre après redémarrage et réponses non signées, canal stdin absent sur Kubernetes, branche wip mal définie, uid du check). Toutes les corrections sont dans la règle : volume git/ monté dans l'auxiliaire seul, ordres et réponses signés avec génération et numéro persisté, NetworkPolicy refus par défaut, secrets par pod montés par conteneur, conteneur du CLI sans privilège, branche agf-studio/wip/conv-{id}, check sous un autre utilisateur système.
  - Raison : Revues en contexte neuf (checklist, vérification, adversaire), faits Kubernetes, git et GitLab lus dans leur documentation le 2026-10-31 ; la règle est vérifiable par un relecteur et les technologies nommées ont une version lue dans le code ou la pile.
  - Décidé par : Architect
- **d46** · 2026-10-31 · Porte du relecteur sur adr-024 (branche agf-studio/conv-{id}-{slug}, push après chaque commit approuvé, « OK » en avance rapide, conflits arbitrés) : acceptée après corrections. Trois revues indépendantes en contexte neuf le 2026-10-31 : la première a refusé (commit approuvé perdu avec le pod, adr-024 contredites sans remplacement, résultat rebasé publié sans relecture, garde du push forcé sans valeur, résolution pendant un rebase interrompu) ; la deuxième a jugé passable (verrou d'espace tenu pendant les attentes de l'utilisateur, push de la tête rebasée sauté après résolution, branches agf-studio/* non protégées) ; la troisième a jugé excellent.
  - Raison : Vérifié dans la documentation de GitLab et de git le 2026-10-31 : GitLab juge le push forcé par ascendance et une avance rapide avec --force-with-lease passe sur main protégée ; rebase --continue honore GIT_COMMITTER_* ; les ADR contredites sont remplacées par adr-024.
  - Décidé par : Architect
- **d47** · 2026-10-31 · Porte du relecteur sur adr-024 (opérations durables, agrégat conversation, verrous de conversation et d'espace tenus par le back end, fence) : acceptée après corrections. Deux revues indépendantes en contexte neuf le 2026-10-31 : la première a refusé (clôture par génération qui exigeait de détruire le pod, verrou d'espace couvrant des étapes humaines et clone de lecture en retard après fusion, profil local non nommé, écrivain unique mal nommé et verrou d'espace sans emplacement) ; la seconde a jugé excellent, la remise à zéro des numéros d'ordre par fence ayant été ajoutée.
  - Raison : Les invariants sont vérifiables (verrous, phases, requestId, génération) et cohérents avec adr-018 et adr-021 ; reprend d'adr-024 ce qui tient encore.
  - Décidé par : Architect
- **d48** · 2026-10-31 · Porte du relecteur sur adr-024 (agf-method check sur l'arbre rebasé avant fusion, correction proposée par le super agent et approuvée par l'utilisateur) : acceptée après corrections. Deux revues indépendantes en contexte neuf le 2026-10-31 : la première a jugé passable (contrôle confié à un conteneur sans agf-method, adr-015 mal citée, --paths qui échoue sur un fichier supprimé ou renommé, vault entier en douze secondes) ; la seconde a jugé passable (erreurs « causées par la branche » non décidables depuis la sortie de check, écart de version d'agf-method sans issue). Corrections dans la règle : contrôle du vault entier sur l'arbre rebasé et sur celui de main, blocage sur la différence comparée par rule, file et message, règles exclues nommées, opération bloquee et resume sur l'image de la version du manifeste.
  - Raison : Mesuré sur ce vault le 2026-10-31 : --paths refuse un fichier absent (code 1), le contrôle entier prend une douzaine de secondes, et une constatation ne porte aucun champ d'ID ; la règle est mécaniquement décidable par la différence de deux résultats.
  - Décidé par : Architect
- **d49** · 2026-10-31 · Passage de adr-024 au statut accepted confirmé : La règle est vérifiable par un relecteur ou un contrôle, pas un souhait, et les technologies qu'elle nomme ont une version vérifiée au moment de la rédaction. ; La revue du reviewer a eu lieu sur cette décision : l'angle de vérification et l'angle adversaire, avec le verdict donné en ligne.
  - Raison : confirmé par product owner d'agf-studio
  - Décidé par : product owner d'agf-studio
- **d50** · 2026-10-31 · Passage de adr-024 au statut accepted confirmé : La règle est vérifiable par un relecteur ou un contrôle, pas un souhait, et les technologies qu'elle nomme ont une version vérifiée au moment de la rédaction. ; La revue du reviewer a eu lieu sur cette décision : l'angle de vérification et l'angle adversaire, avec le verdict donné en ligne.
  - Raison : confirmé par product owner d'agf-studio
  - Décidé par : product owner d'agf-studio
- **d51** · 2026-10-31 · Passage de adr-024 au statut accepted confirmé : La règle est vérifiable par un relecteur ou un contrôle, pas un souhait, et les technologies qu'elle nomme ont une version vérifiée au moment de la rédaction. ; La revue du reviewer a eu lieu sur cette décision : l'angle de vérification et l'angle adversaire, avec le verdict donné en ligne.
  - Raison : confirmé par product owner d'agf-studio
  - Décidé par : product owner d'agf-studio
- **d52** · 2026-10-31 · Passage de adr-024 au statut accepted confirmé : La règle est vérifiable par un relecteur ou un contrôle, pas un souhait, et les technologies qu'elle nomme ont une version vérifiée au moment de la rédaction. ; La revue du reviewer a eu lieu sur cette décision : l'angle de vérification et l'angle adversaire, avec le verdict donné en ligne.
  - Raison : confirmé par product owner d'agf-studio
  - Décidé par : product owner d'agf-studio
- **d56** · 2026-10-31 · Résolution des quatre contradictions relevées par le plan de consolidation (src-011) entre adr-024 et les ADR regroupées depuis, à porter par les ADR consolidées : (1) adr-018 est à retirer : agf-method collectera bientôt ses journaux dans un outil dédié et ils quitteront agf-method/logs/ ; agf-studio ne copie plus les journaux de la méthode. (2) adr-020 garde la règle des outils du CLI ; sa phrase « le back end reste seul auteur des commits, push et fusions » devient « l'auxiliaire git, sur ordre du back end », et les secrets du CLI passent par le canal d'adr-024 (secret monté sur Kubernetes, entrée standard sur le poste). (3) adr-023 : le clone de lecture a son propre verrou local dans le back end, exclusif pour l'avance rapide et partagé pour les lectures des scripts, sans lien avec le verrou d'espace d'adr-024 ni condition sur une fusion en cours. (4) adr-025 : le repli sur les credentials git du poste est retiré ; un seul jeton GitLab du vault (lecture et écriture) donné par la configuration du poste, chiffré dans MongoDB sur la plateforme (adr-019), remis par le back end au seul conteneur auxiliaire (entrée standard sur Docker, secret monté sur Kubernetes), jamais écrit sur un volume ni dans la configuration du dépôt ; le jeton de lecture des repositories de code reste distinct (prd#d30). Les fichiers joints (adr-007) sont laissés de côté.
  - Raison : Réponses du product owner [déclaré] (2026-10-31) : les journaux ne seront plus la responsabilité du studio ; « ok » pour adr-020 ; « le plus simple » pour le verrou ; un seul jeton du vault en lecture et écriture. Ces changements s'écriront dans les ADR consolidées C10 (adr-020), C12 (adr-025, adr-023 local, architecture#q42) et une ADR remplaçant adr-018 ; d'ici là, les ADR acceptées restent telles qu'écrites.
  - Décidé par : Architect
- **d57** · 2026-10-31 · Porte du relecteur sur adr-025 (deux profils d'un même back end, partagé sur EKS et local sur Docker, pod de session transposé en conteneurs Docker ; remplace adr-025) : acceptée après corrections. Trois revues indépendantes en contexte neuf le 2026-10-31 : la première a jugé faible (une session joint l'API du back end par l'hôte et peut approuver à la place de l'utilisateur ; entrée standard sans attach ; redémarrages non traités ; entre-deux de ftr-004) ; la deuxième passable (contradiction avec adr-005 au redémarrage, contrôle sous un autre utilisateur impossible sans capacité, rotation, jeton de lancement incomplet) ; la troisième passable (CLI privé de réseau par la relance de l'auxiliaire, ordre des pushs en reprise, arbres du contrôle à portée de l'agent, puces des jetons en vigueur trop tôt). Toutes les corrections sont dans la règle : jeton de lancement à usage unique et cookie exigé sur toute route avec Origin et Host, secrets par un seul attach de lancement, conteneur de contrôle éphémère sur un volume check/ hors de portée de l'agent, seul le CLI arrêté au redémarrage, relance de l'auxiliaire en mode reprise après arrêt du CLI puis pushs dans l'ordre et suppression du pod, profil local en vigueur avec la feature de l'auxiliaire sauf le jeton de lancement.
  - Raison : Revues en contexte neuf (checklist, vérification, adversaire) ; faits Docker vérifiés dans docs.docker.com, l'API du moteur et le code de moby, cookies dans la RFC 6265 ; un point reste [hypothèse] à prouver à la première story du pod : le CLI ne suit pas la relance de l'auxiliaire dont il partage l'espace réseau.
  - Décidé par : Architect
- **d58** · 2026-10-31 · Passage de adr-025 au statut accepted confirmé : La règle est vérifiable par un relecteur ou un contrôle, pas un souhait, et les technologies qu'elle nomme ont une version vérifiée au moment de la rédaction. ; La revue du reviewer a eu lieu sur cette décision : l'angle de vérification et l'angle adversaire, avec le verdict donné en ligne.
  - Raison : confirmé par product owner d'agf-studio
  - Décidé par : product owner d'agf-studio
- **d59** · 2026-10-31 · Réponse à architecture#q42 : le pod de session d'adr-024 se transpose sur le poste par adr-025, qui porte la règle regroupée. Deux conteneurs Docker par conversation, le CLI dans l'espace réseau de l'auxiliaire, sur un réseau Docker propre à la conversation où seul le back end est relié ; volumes nommés vault/, code/, git/ et check/ supprimés avec le pod ; secrets par un seul attach de lancement sur l'entrée standard ; seul le back end atteint le moteur Docker, par sa socket, sur les ressources labellisées de son instance ; un seul jeton du vault en lecture et en écriture, sans repli sur les credentials git du poste ; aucun clone de code chez le back end ; API locale fermée aux sessions par un jeton de lancement. Le profil local entre en vigueur avec la feature qui construit l'auxiliaire sur Docker, sauf le jeton de lancement, en vigueur dès l'acceptation.
  - Raison : Choix du product owner [déclaré] (architecture#d56 et séance du 2026-10-31), règle acceptée après trois revues indépendantes (architecture#d57).
  - Décidé par : Architect
- **d60** · 2026-10-31 · Relecture indépendante d'ARCHITECTURE.md après l'acceptation d'adr-025 (2026-10-31) : passable, constats appliqués. Fichiers joints présentés comme transitoires (worktree de la marche locale, dépôt dans le pod ouvert en architecture#q44) ; ligne d'Écarts adr-005 et adr-025 rattachée à adr-025 ; citations d'adr-015, adr-024 et adr-018 remplacées par les ADR en vigueur ; canal du jeton GitHub par profil ; diagramme complété (cookie de lancement, check/, conteneur de contrôle) ; contrôle sur les deux arbres d'adr-024 ; lignes d'Écarts ajoutées pour le profil local hors pod et pour adr-007, lignes sans écart ou en double retirées ; q1, q22, q27, q28 et q36 reformulées. Les coupes de taille (Interfaces regroupées, notes de processus, redites des Conventions) restent à faire avec la consolidation.
  - Raison : Revue en contexte neuf sur le document entier ; lint d'architecture sans constat ; avertissements du contrôle déjà présents (taille, une source dans inbox/, faux positifs du glossaire).
  - Décidé par : Architect
- **d61** · 2026-11-01 · adr-010 acceptée. Revue indépendante de conformité (rapport 48, lecture seule) : le retrait unique du credential est appliqué à l'unique point où un remote est construit, aucun journal ni message d'erreur ne porte un remote ou la sortie de la configuration, le front n'affiche que la valeur retirée ; une faille a été trouvée (mot de passe contenant / ? #) et fermée par le rendu « adresse masquée » (back 35c10fd, 688 tests verts). Le product owner l'accepte le 2026-11-01 et précise que le produit n'utilise que des remotes https classiques, les jetons portant les droits [déclaré]. Cette décision porte ftr-005#d20 et ftr-005#d21.
  - Raison : Verdict du relecteur et acceptation du product owner, requis par la porte d'acceptation d'une adr.
  - Décidé par : architect
- **d62** · 2026-11-01 · Passage de adr-010 au statut accepted confirmé : La règle est vérifiable par un relecteur ou un contrôle, pas un souhait, et les technologies qu'elle nomme ont une version vérifiée au moment de la rédaction. ; La revue du reviewer a eu lieu sur cette décision : l'angle de vérification et l'angle adversaire, avec le verdict donné en ligne.
  - Raison : confirmé par architect (acceptation du product owner)
  - Décidé par : architect (acceptation du product owner)
- **d63** · 2026-11-01 · adr-011 acceptée. Verdict de la revue indépendante 65 (partie B, lentilles de vérification et contradictoire) : acceptable avec un changement, appliqué ensuite (rapport 66, commit f0601db) : le contrôle de démarrage de la méthode garde sa propre échéance de dix secondes, donc la borne de vingt secondes ne vaut que pour les deux lectures HTTP, comme l'exception l'écrit. Code conforme : une seule constante (MethodReadScope.BUDGET_NANOS), marge d'arrêt inchangée, délai du front à 22 s pour ces deux lectures seulement, plafond de processus, file et plafonds de clients inchangés. Mesures sur le vault réel : 10,7 à 11,3 s avec la méthode 0.12.0, 5,6 à 5,7 s avec 0.11.0 (rapport 62). Le product owner l'accepte le 2026-11-01 [déclaré]. À revoir avant le 2026-12-01, ou dès que la méthode offrira un appel unique (rapport 61).
  - Raison : Verdict du relecteur et acceptation du product owner, requis par la porte d'acceptation d'une adr.
  - Décidé par : architect
- **d64** · 2026-11-01 · Passage de adr-011 au statut accepted confirmé : La règle est vérifiable par un relecteur ou un contrôle, pas un souhait, et les technologies qu'elle nomme ont une version vérifiée au moment de la rédaction. ; La revue du reviewer a eu lieu sur cette décision : l'angle de vérification et l'angle adversaire, avec le verdict donné en ligne.
  - Raison : confirmé par architect (acceptation du product owner)
  - Décidé par : architect (acceptation du product owner)
- **d65** · 2026-11-01 · Consolidation exceptionnelle des ADR, hors règle de la méthode. La méthode (0.12.0) n'admet qu'un ADR remplacé par ADR (`supersedes` 0..1), ce qui interdit de fusionner : le product owner a autorisé, à titre exceptionnel, de contourner cette règle. Onze ADR consolidés sont écrits, chacun relu par un relecteur indépendant (angles vérification et adversaire) ; chacun remplace formellement un ADR porteur, et les autres ADR qu'il reprend sont passés `superseded` à la main, sans successeur nommé dans `supersedes`. Les références vivantes du vault (ARCHITECTURE.md, tickets et exigences ouverts) sont repointées vers les nouveaux ADR ; les artefacts `done`, les ADR et l'historique restent tels quels. Le plan de départ est src-011.
  - Raison : Demande du product owner [déclaré] (2026-11-01) : « Exceptionnellement nous allons contourner la méthode, condense les adr puis remplace les références dans le vault avec les nouvelles ». Il y a trop d'ADR (43 en vigueur) pour une lecture d'ensemble.
  - Décidé par : product owner d'agf-studio
- **d66** · 2026-11-01 · Revue de adr-012 (consolidation du plan src-011, groupe C01) : verdict « acceptable avec changements » des deux angles (vérification et adversaire), relecteur indépendant, rapport 71-C01 ; changements appliqués au texte avant acceptation, citations vérifiées `accepted`. Acceptation exceptionnelle de la consolidation voulue par architecture#d65.
  - Raison : Porte du relecteur de l'architecte : angles vérification et adversaire passés par un relecteur indépendant, corrections appliquées.
  - Décidé par : Architect (revue indépendante, mandat du product owner d'agf-studio)
- **d67** · 2026-11-01 · Passage de adr-012 au statut accepted confirmé : La règle est vérifiable par un relecteur ou un contrôle, pas un souhait, et les technologies qu'elle nomme ont une version vérifiée au moment de la rédaction. ; La revue du reviewer a eu lieu sur cette décision : l'angle de vérification et l'angle adversaire, avec le verdict donné en ligne.
  - Raison : confirmé par Architect (mandat du product owner d'agf-studio)
  - Décidé par : Architect (mandat du product owner d'agf-studio)
- **d68** · 2026-11-01 · Revue de adr-013 (consolidation du plan src-011, groupe C02) : verdict « acceptable avec changements » des deux angles (vérification et adversaire), relecteur indépendant, rapport 71-C02 ; changements appliqués au texte avant acceptation, citations vérifiées `accepted`. Acceptation exceptionnelle de la consolidation voulue par architecture#d65.
  - Raison : Porte du relecteur de l'architecte : angles vérification et adversaire passés par un relecteur indépendant, corrections appliquées.
  - Décidé par : Architect (revue indépendante, mandat du product owner d'agf-studio)
- **d69** · 2026-11-01 · Passage de adr-013 au statut accepted confirmé : La règle est vérifiable par un relecteur ou un contrôle, pas un souhait, et les technologies qu'elle nomme ont une version vérifiée au moment de la rédaction. ; La revue du reviewer a eu lieu sur cette décision : l'angle de vérification et l'angle adversaire, avec le verdict donné en ligne.
  - Raison : confirmé par Architect (mandat du product owner d'agf-studio)
  - Décidé par : Architect (mandat du product owner d'agf-studio)
- **d70** · 2026-11-01 · Revue de adr-014 (consolidation du plan src-011, groupe C03) : verdict « acceptable avec changements » des deux angles (vérification et adversaire), relecteur indépendant, rapport 71-C03 ; changements appliqués au texte avant acceptation, citations vérifiées `accepted`. Acceptation exceptionnelle de la consolidation voulue par architecture#d65.
  - Raison : Porte du relecteur de l'architecte : angles vérification et adversaire passés par un relecteur indépendant, corrections appliquées.
  - Décidé par : Architect (revue indépendante, mandat du product owner d'agf-studio)
- **d71** · 2026-11-01 · Passage de adr-014 au statut accepted confirmé : La règle est vérifiable par un relecteur ou un contrôle, pas un souhait, et les technologies qu'elle nomme ont une version vérifiée au moment de la rédaction. ; La revue du reviewer a eu lieu sur cette décision : l'angle de vérification et l'angle adversaire, avec le verdict donné en ligne.
  - Raison : confirmé par Architect (mandat du product owner d'agf-studio)
  - Décidé par : Architect (mandat du product owner d'agf-studio)
- **d72** · 2026-11-01 · Revue de adr-015 (consolidation du plan src-011, groupe C04) : verdict « acceptable avec changements » des deux angles (vérification et adversaire), relecteur indépendant, rapport 71-C04 ; changements appliqués au texte avant acceptation, citations vérifiées `accepted`. Acceptation exceptionnelle de la consolidation voulue par architecture#d65.
  - Raison : Porte du relecteur de l'architecte : angles vérification et adversaire passés par un relecteur indépendant, corrections appliquées.
  - Décidé par : Architect (revue indépendante, mandat du product owner d'agf-studio)
- **d73** · 2026-11-01 · Passage de adr-015 au statut accepted confirmé : La règle est vérifiable par un relecteur ou un contrôle, pas un souhait, et les technologies qu'elle nomme ont une version vérifiée au moment de la rédaction. ; La revue du reviewer a eu lieu sur cette décision : l'angle de vérification et l'angle adversaire, avec le verdict donné en ligne.
  - Raison : confirmé par Architect (mandat du product owner d'agf-studio)
  - Décidé par : Architect (mandat du product owner d'agf-studio)
- **d74** · 2026-11-01 · Revue de adr-016 (consolidation du plan src-011, groupe C05) : verdict « acceptable avec changements » des deux angles (vérification et adversaire), relecteur indépendant, rapport 71-C05 ; changements appliqués au texte avant acceptation, citations vérifiées `accepted`. Acceptation exceptionnelle de la consolidation voulue par architecture#d65.
  - Raison : Porte du relecteur de l'architecte : angles vérification et adversaire passés par un relecteur indépendant, corrections appliquées.
  - Décidé par : Architect (revue indépendante, mandat du product owner d'agf-studio)
- **d75** · 2026-11-01 · Passage de adr-016 au statut accepted confirmé : La règle est vérifiable par un relecteur ou un contrôle, pas un souhait, et les technologies qu'elle nomme ont une version vérifiée au moment de la rédaction. ; La revue du reviewer a eu lieu sur cette décision : l'angle de vérification et l'angle adversaire, avec le verdict donné en ligne.
  - Raison : confirmé par Architect (mandat du product owner d'agf-studio)
  - Décidé par : Architect (mandat du product owner d'agf-studio)
- **d76** · 2026-11-01 · Revue de adr-023 (consolidation du plan src-011, groupe C06) : verdict « acceptable avec changements » des deux angles (vérification et adversaire), relecteur indépendant, rapport 71-C06 ; changements appliqués au texte avant acceptation, citations vérifiées `accepted`. Acceptation exceptionnelle de la consolidation voulue par architecture#d65.
  - Raison : Porte du relecteur de l'architecte : angles vérification et adversaire passés par un relecteur indépendant, corrections appliquées.
  - Décidé par : Architect (revue indépendante, mandat du product owner d'agf-studio)
- **d77** · 2026-11-01 · Passage de adr-023 au statut accepted confirmé : La règle est vérifiable par un relecteur ou un contrôle, pas un souhait, et les technologies qu'elle nomme ont une version vérifiée au moment de la rédaction. ; La revue du reviewer a eu lieu sur cette décision : l'angle de vérification et l'angle adversaire, avec le verdict donné en ligne.
  - Raison : confirmé par Architect (mandat du product owner d'agf-studio)
  - Décidé par : Architect (mandat du product owner d'agf-studio)
- **d78** · 2026-11-01 · Revue de adr-017 (consolidation du plan src-011, groupe C07) : verdict « acceptable avec changements » des deux angles (vérification et adversaire), relecteur indépendant, rapport 71-C07 ; changements appliqués au texte avant acceptation, citations vérifiées `accepted`. Acceptation exceptionnelle de la consolidation voulue par architecture#d65.
  - Raison : Porte du relecteur de l'architecte : angles vérification et adversaire passés par un relecteur indépendant, corrections appliquées.
  - Décidé par : Architect (revue indépendante, mandat du product owner d'agf-studio)
- **d79** · 2026-11-01 · Passage de adr-017 au statut accepted confirmé : La règle est vérifiable par un relecteur ou un contrôle, pas un souhait, et les technologies qu'elle nomme ont une version vérifiée au moment de la rédaction. ; La revue du reviewer a eu lieu sur cette décision : l'angle de vérification et l'angle adversaire, avec le verdict donné en ligne.
  - Raison : confirmé par Architect (mandat du product owner d'agf-studio)
  - Décidé par : Architect (mandat du product owner d'agf-studio)
- **d80** · 2026-11-01 · Revue de adr-018 (consolidation du plan src-011, groupe C08) : verdict « acceptable avec changements » des deux angles (vérification et adversaire), relecteur indépendant, rapport 71-C08 ; changements appliqués au texte avant acceptation, citations vérifiées `accepted`. Acceptation exceptionnelle de la consolidation voulue par architecture#d65.
  - Raison : Porte du relecteur de l'architecte : angles vérification et adversaire passés par un relecteur indépendant, corrections appliquées.
  - Décidé par : Architect (revue indépendante, mandat du product owner d'agf-studio)
- **d81** · 2026-11-01 · Passage de adr-018 au statut accepted confirmé : La règle est vérifiable par un relecteur ou un contrôle, pas un souhait, et les technologies qu'elle nomme ont une version vérifiée au moment de la rédaction. ; La revue du reviewer a eu lieu sur cette décision : l'angle de vérification et l'angle adversaire, avec le verdict donné en ligne.
  - Raison : confirmé par Architect (mandat du product owner d'agf-studio)
  - Décidé par : Architect (mandat du product owner d'agf-studio)
- **d82** · 2026-11-01 · Revue de adr-019 (consolidation du plan src-011, groupe C09) : verdict « acceptable avec changements » des deux angles (vérification et adversaire), relecteur indépendant, rapport 71-C09 ; changements appliqués au texte avant acceptation, citations vérifiées `accepted`. Acceptation exceptionnelle de la consolidation voulue par architecture#d65.
  - Raison : Porte du relecteur de l'architecte : angles vérification et adversaire passés par un relecteur indépendant, corrections appliquées.
  - Décidé par : Architect (revue indépendante, mandat du product owner d'agf-studio)
- **d83** · 2026-11-01 · Passage de adr-019 au statut accepted confirmé : La règle est vérifiable par un relecteur ou un contrôle, pas un souhait, et les technologies qu'elle nomme ont une version vérifiée au moment de la rédaction. ; La revue du reviewer a eu lieu sur cette décision : l'angle de vérification et l'angle adversaire, avec le verdict donné en ligne.
  - Raison : confirmé par Architect (mandat du product owner d'agf-studio)
  - Décidé par : Architect (mandat du product owner d'agf-studio)
- **d84** · 2026-11-01 · Revue de adr-020 (consolidation du plan src-011, groupe C10) : verdict « acceptable avec changements » des deux angles (vérification et adversaire), relecteur indépendant, rapport 71-C10 ; changements appliqués au texte avant acceptation, citations vérifiées `accepted`. Acceptation exceptionnelle de la consolidation voulue par architecture#d65.
  - Raison : Porte du relecteur de l'architecte : angles vérification et adversaire passés par un relecteur indépendant, corrections appliquées.
  - Décidé par : Architect (revue indépendante, mandat du product owner d'agf-studio)
- **d85** · 2026-11-01 · Passage de adr-020 au statut accepted confirmé : La règle est vérifiable par un relecteur ou un contrôle, pas un souhait, et les technologies qu'elle nomme ont une version vérifiée au moment de la rédaction. ; La revue du reviewer a eu lieu sur cette décision : l'angle de vérification et l'angle adversaire, avec le verdict donné en ligne.
  - Raison : confirmé par Architect (mandat du product owner d'agf-studio)
  - Décidé par : Architect (mandat du product owner d'agf-studio)
- **d86** · 2026-11-01 · Revue de adr-021 (consolidation du plan src-011, groupe C11) : verdict « acceptable avec changements » des deux angles (vérification et adversaire), relecteur indépendant, rapport 71-C11 ; changements appliqués au texte avant acceptation, citations vérifiées `accepted`. Acceptation exceptionnelle de la consolidation voulue par architecture#d65.
  - Raison : Porte du relecteur de l'architecte : angles vérification et adversaire passés par un relecteur indépendant, corrections appliquées.
  - Décidé par : Architect (revue indépendante, mandat du product owner d'agf-studio)
- **d87** · 2026-11-01 · Passage de adr-021 au statut accepted confirmé : La règle est vérifiable par un relecteur ou un contrôle, pas un souhait, et les technologies qu'elle nomme ont une version vérifiée au moment de la rédaction. ; La revue du reviewer a eu lieu sur cette décision : l'angle de vérification et l'angle adversaire, avec le verdict donné en ligne.
  - Raison : confirmé par Architect (mandat du product owner d'agf-studio)
  - Décidé par : Architect (mandat du product owner d'agf-studio)
- **d89** · 2026-11-01 · Correction de architecture#d88 : le product owner veut que le back end clone les repositories de code liés (clone en lecture seule, avec le jeton du code), contrairement à ce que d88 a enregistré. d88 est une erreur de lecture de sa réponse « Les décisions me semblent bien », qu'il visait sur d'autres points. Le back end garde donc un clone de lecture du vault par espace ET un clone de chaque repository de code lié (req-066 revient à sa version qui clone). adr-025, adr-023 et la ligne d'Écarts d'ARCHITECTURE.md qui disent « aucun clone de repository de code dans le back end » sont à corriger par un ADR : cette décision les contredit tant qu'il n'est pas écrit.
  - Raison : Réponse du product owner [déclaré] (2026-11-01) : « ce sera avec clone », « on vient bien d'acter qu'il y aura un clone dans le backend ? ». Les pods de session restent éphémères (architecture#q45).
  - Remplace : architecture#d88
  - Décidé par : product owner d'agf-studio
_1 décision remplacée, voir l'historique._

- **d90** · 2026-11-01 · Revue de adr-023 (règle regroupée dans adr-023, clones de code lus par le back end, architecture#d89) : verdict « acceptable avec changements » des deux angles (vérification et adversaire), relecteur indépendant, rapport 71-C12 ; sept changements appliqués au texte avant acceptation, citations vérifiées `accepted`. Points laissés au product owner : clone `code/<repository>/` non propre à l'espace, force-push sur le remote, branche déclarée supprimée après la liaison.
  - Raison : Porte du relecteur de l'architecte : angles vérification et adversaire passés par un relecteur indépendant.
  - Décidé par : Architect (revue indépendante, mandat du product owner d'agf-studio)
- **d91** · 2026-11-01 · Passage de adr-023 au statut accepted confirmé : La règle est vérifiable par un relecteur ou un contrôle, pas un souhait, et les technologies qu'elle nomme ont une version vérifiée au moment de la rédaction. ; La revue du reviewer a eu lieu sur cette décision : l'angle de vérification et l'angle adversaire, avec le verdict donné en ligne.
  - Raison : confirmé par Architect (mandat du product owner d'agf-studio)
  - Décidé par : Architect (mandat du product owner d'agf-studio)
- **d92** · 2026-11-01 · Plusieurs espaces, étanches. (1) Un espace est un domaine étanche : ses clones sont séparés (`vaults/<trigramme>/` et `code/<trigramme>/<repository>/`), ses jetons, ses verrous et sa part des ressources du back end lui sont propres. (2) L'application démarre avec 10 espaces. (3) Un utilisateur peut appartenir à plusieurs espaces ; son accès est géré par ses droits. (4) Les jetons GitLab sont liés à un espace, jamais à un utilisateur : le setup d'un espace enregistre deux jetons, un en lecture pour les repositories de code de l'espace, un en lecture et écriture pour le vault. (5) À la connexion (SSO et GitHub de l'utilisateur), l'application lit ses droits pour savoir quels espaces lui sont accessibles, et lit son jeton GitHub Copilot, dont viennent les crédits de ses sessions. Cette décision remplace la limite « un seul trigramme sur le serveur au MVP » d'adr-022 et corrige le chemin `code/<repository>/` d'adr-023.
  - Raison : Réponse du product owner [déclaré] (2026-11-01) à la question sur plusieurs espaces : « un espace doit être étanche donc il faut code/<trigramme>/<repository>/ », « 10 espaces pour commencer », « un utilisateur peut appartenir à plusieurs espaces, via ses droits », « les jetons gitlab sont liés à un espace, pas à un utilisateur ».
  - Décidé par : product owner d'agf-studio
- **d93** · 2026-11-01 · Revue de adr-022 (plusieurs espaces étanches, architecture#d92, groupe C13) : verdict « acceptable avec changements » des deux angles (vérification et adversaire), relecteur indépendant, rapport 71-C13 ; changements appliqués avant acceptation, citations vérifiées `accepted`. Deux ADR acceptés ensemble car ils se citent.
  - Raison : Porte du relecteur de l'architecte.
  - Décidé par : Architect (revue indépendante, mandat du product owner d'agf-studio)
- **d94** · 2026-11-01 · Revue de adr-023 (plusieurs espaces étanches, architecture#d92, groupe C14) : verdict « acceptable avec changements » des deux angles (vérification et adversaire), relecteur indépendant, rapport 71-C14 ; changements appliqués avant acceptation, citations vérifiées `accepted`. Deux ADR acceptés ensemble car ils se citent.
  - Raison : Porte du relecteur de l'architecte.
  - Décidé par : Architect (revue indépendante, mandat du product owner d'agf-studio)
- **d95** · 2026-11-01 · Passage de adr-022 au statut accepted confirmé : La règle est vérifiable par un relecteur ou un contrôle, pas un souhait, et les technologies qu'elle nomme ont une version vérifiée au moment de la rédaction. ; La revue du reviewer a eu lieu sur cette décision : l'angle de vérification et l'angle adversaire, avec le verdict donné en ligne.
  - Raison : confirmé par Architect (mandat du product owner d'agf-studio)
  - Décidé par : Architect (mandat du product owner d'agf-studio)
- **d96** · 2026-11-01 · Passage de adr-023 au statut accepted confirmé : La règle est vérifiable par un relecteur ou un contrôle, pas un souhait, et les technologies qu'elle nomme ont une version vérifiée au moment de la rédaction. ; La revue du reviewer a eu lieu sur cette décision : l'angle de vérification et l'angle adversaire, avec le verdict donné en ligne.
  - Raison : confirmé par Architect (mandat du product owner d'agf-studio)
  - Décidé par : Architect (mandat du product owner d'agf-studio)
- **d97** · 2026-11-01 · Revue de adr-024 (fusion de quatre ADR sur le pod et le cycle git, groupe C15) : verdict « acceptable avec changements » des deux angles (vérification et adversaire), relecteur indépendant, rapport 71-C15 ; changements appliqués avant acceptation, citations vérifiées `accepted`. Fusion voulue par le product owner (architecture#d65).
  - Raison : Porte du relecteur de l'architecte.
  - Décidé par : Architect (revue indépendante, mandat du product owner d'agf-studio)
- **d98** · 2026-11-01 · Revue de adr-025 (réécriture de l'ADR des deux profils, groupe C16) : verdict « acceptable avec changements » des deux angles (vérification et adversaire), relecteur indépendant, rapport 71-C16 ; changements appliqués avant acceptation, citations vérifiées `accepted`. Fusion voulue par le product owner (architecture#d65).
  - Raison : Porte du relecteur de l'architecte.
  - Décidé par : Architect (revue indépendante, mandat du product owner d'agf-studio)
- **d99** · 2026-11-01 · Limiteur de lectures de la méthode et dix espaces : la mesure du 2026-11-01 (rapport 80) montre que dix espaces chargés ensemble reçoivent tous un 503, sur 0.11.0 comme sur 0.12.0 ; le goulot est le coût de la lecture d'accueil (~190 appels à la méthode) devant quatre places. Le product owner retient la solution de fond : demander à la méthode une commande unique, `agf-method entries list --all`, qui ramène la lecture à environ 4 appels (rapport 61) ; l'exception d'adr-011 (20 s) et le problème de capacité du limiteur disparaissent alors. D'ici là, les valeurs du limiteur (8 agrégations, file de 16, 4 places, pool de questions de 8) ne sont pas valables pour dix espaces ; les valeurs provisoires (12 agrégations, file de 48, pool de questions de 12, places à mesurer) restent des [hypothèse] qui ne sont pas encore décidées ni construites. Aucune règle d'ADR ne change.
  - Raison : Réponse du product owner [déclaré] (2026-11-01) : « Traitons la solution de fond ». Mesure : rapport 80 (back end 4ccf051, vault de 190 artefacts à questions).
  - Décidé par : product owner d'agf-studio
- **d100** · 2026-11-02 · Verdict : adr-027 acceptée — exception technique limitée au profil Docker local, sans persistance fournisseur nouvelle, sans exposition du secret de pod au conteneur CLI et sans clé de contrôle accessible aux processus CLI/outils. Les trois lentilles indépendantes concluent excellent, aucun constat critique, élevé ou moyen restant. L'autorisation porte sur l'architecture de l'implémentation sty-107 ; aucune activation ni continuité fournisseur réelle n'est déclarée.
  - Raison : [déclaré] Mandat du product owner : implémenter la continuation normale, revue d'architecture indépendante avant câblage, secret auxiliaire inchangé, pas de tour fournisseur ni nouvelle politique de persistance. [observé] Checklist, vérification et adversaire indépendants : portée EKS exclue ; exception nommant adr-020 et adr-024 ; arrêt terminal avant reprise après expiration/révocation ou changement de génération, distinct de la réacquisition normale ; lecture absolue 1 s et contrôle backend 8 s puis arrêt terminal ; chemins natifs vérifiés seulement aux frontières, sans promesse d'absence de copie malveillante ni de RAM physique exclusive. [mesure] SDK 1.0.25 et CLI 1.0.102 vérifiés, 9 tests de protocole hors ligne et preuve Docker sans fournisseur ; transport HTTP, courses terminales et continuité réelle restent des preuves obligatoires. Lint ADR sans constat ; architecture générale conserve ses avertissements historiques de taille, source inbox et vocabulaire, hors de cette tranche.
  - Décidé par : reviewers indépendants : checklist, vérification et adversaire
- **d101** · 2026-11-02 · Passage de adr-027 au statut accepted confirmé : La règle est vérifiable par un relecteur ou un contrôle, pas un souhait, et les technologies qu'elle nomme ont une version vérifiée au moment de la rédaction. ; La revue du reviewer a eu lieu sur cette décision : l'angle de vérification et l'angle adversaire, avec le verdict donné en ligne.
  - Raison : confirmé par architecte, mandat d'implémentation et revue indépendante exigée par le product owner
  - Décidé par : architecte, mandat d'implémentation et revue indépendante exigée par le product owner
