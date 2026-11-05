---
type: architecture
title: Architecture d'agf-studio
status: draft
template_version: 7
---

# Architecture d'agf-studio


## Paradigme

**La cible, et la marche qui y mène.** agf-studio est une plateforme partagée : le back end tourne sur Kubernetes (EKS), l'état des espaces, des conversations et de l'usage vit dans MongoDB (`adr-018`), le front est servi par CloudFront, et chaque conversation qui écrit a un pod de session jetable, un conteneur Copilot CLI qui exécute le super agent de la méthode avec les crédits Copilot de l'utilisateur et un conteneur git auxiliaire qui tient seul les jetons GitLab (`adr-030`, `adr-028`, `adr-020`) `[déclaré]` (product owner d'agf-studio, 2026-10-31). La **première version locale** est une marche vers cette cible, pas une autre architecture : le même back end sous son profil local (`adr-025`), sur Docker, sur un seul hôte, jusqu'à ce que le spike SP-1 d'EKS passe (`adr-030`, `architecture#d113`). Aucun code Kubernetes n'existe `[observé]` (aucune dépendance Kubernetes dans `agf-studio-back:pom.xml` ; le kit du spike est dans `agf-studio-back:spike/eks-fit/`) ; ce que la version locale fait autrement que la cible est tenu dans `## Écarts`.

Architecture hexagonale (ports et adapters) en back end Spring Boot qui sert un front Angular (`adr-012`) : le domaine ne dépend d'aucun framework, les services d'application orchestrent, les adapters branchent le vault (commande `agf-method`, fichiers, git), MongoDB, GitLab et GitHub.
Le vault reste la seule source des artefacts : un artefact n'y change que par les skills d'agf-method que l'agent exécute, le back end ne déposant lui-même que les fichiers joints, après ses contrôles (`adr-007`) ; chaque conversation travaille dans un clone frais sur sa branche de travail `agf-studio/wip/conv-{id}`, avec deux refs `agf-studio/conv-{id}/approved` et `/draft` (`adr-030`, `architecture#d117`), fusionnée en avance rapide sur « OK » (`adr-028`), et le back end garde par espace un clone de lecture de `main` pour l'interface (`adr-023`).
Le même back end tourne sous un profil local et un profil partagé ; le profil local a deux réglages, connexion éteinte par défaut, ou connexion allumée par un jeton GitHub fine-grained collé (`adr-025`, `adr-005`) ; l'API locale n'est ouverte qu'au navigateur qui a échangé le jeton de lancement (`adr-025`).
Le back end et le front end ne se rencontrent que par l'API HTTP du back end (« Interfaces »).

**Les ports.** 19 interfaces `*Port` existent `[observé]` (`find agf-studio-back:src/main/java -name '*Port.java'`). 10 sont dans `domain/port/outbound/` (`AgentSessionPort`, `ArtifactHistoryPort`, `ArtifactReaderPort`, `ArtifactVersionPort`, `DecisionLogPort`, `IncomingLinksPort`, `SecretCipherPort`, `VaultActivityPort`, `VaultCatalogPort`, `VaultRepositoriesPort`) ; 9 vivent avec leur sous-domaine : `domain/login/` (`GitHubIdentityPort`, `SpaceCapabilitiesPort`), `domain/progress/` (`LocalSpaceBindingsPort`, `ProgressReaderPort`), `domain/readclone/` (`SpaceRepositoryGitPort`, `VaultCredentialsPort`), `domain/runtime/journal/` (`FenceProofPort`, `JournalStorePort`), `domain/space/` (`SpaceStorePort`). `AgentRuntimePort`, `IdentityPort`, `UsageEventPort`, `GitLabTokenPort` et `FactoryRunPort` n'existent pas. Les ports entrants (`...UseCase`, 11) sont sous `domain/port/inbound/`.
Aucun test d'architecture ne garde les sens de dépendance dans `agf-studio-back` `[observé]` (`grep -c archunit agf-studio-back:pom.xml` = 0 sur `main`) ; une branche en cours (`fix/arch-guards`, « Freeze adr-012 dependency violations with ArchUnit ») l'ajoute avec un fichier de violations gelées, non fusionnée au 2026-11-05 (`architecture#q1`).

| Couche | Emplacement |
|---|---|
| Domaine : modèle, exceptions, ports et règles de sous-domaine (`gitlab`, `login`, `progress`, `readclone`, `runtime`, `secret`, `space`) | `agf-studio-back:src/main/java/fr/bpifrance/agfstudio/domain/` |
| Services d'application (13 fichiers, lectures du vault et progression) | `agf-studio-back:src/main/java/fr/bpifrance/agfstudio/application/` |
| Adapters entrants (web : lectures du vault, progression, activité) | `agf-studio-back:src/main/java/fr/bpifrance/agfstudio/infrastructure/in/web/` |
| Adapters sortants : vault (`agf-method`, git, fichiers), agent (Copilot SDK, Docker), méthode, clone de lecture, journal et espaces MongoDB, workflow d'évolution | `…/infrastructure/out/{vault,agent,method,readclone,runtime,space,evolution}/` |
| Runtime des conversations durables (v2) : contrôleur, journal, reprise, pods Docker ; hors des quatre couches, cœur d'écriture de la plateforme | `…/infrastructure/runtime/` (30 fichiers) et `…/domain/runtime/` `[observé]` |
| Auxiliaire git du pod : protocole signé, transport, handlers | `…/infrastructure/auxiliary/` (18 fichiers) |
| Accès et identifiants : connexion GitHub, jetons GitLab, credentials des repositories, chiffrement | `…/infrastructure/{login,gitlab,repository,secret}/` |
| Profil `local-ephemeral` : conversations en mémoire, workflow d'évolution, jeton de lancement, aide de la méthode | `…/infrastructure/local/` (15 fichiers) |
| Configuration Spring, validation de contrat | `…/infrastructure/{config,contract}/` |
| Interface web (Angular) | `agf-studio-front:src/app/` : `artifacts/`, `workspace/`, `conversation/` (v1), `runtime/` (v2), `session/`, `launch/`, `credentials/`, `progression/` `[observé]` |

La couche externe s'appelle `infrastructure` (`infrastructure/in`, `infrastructure/out`), comme `ck:2-architecture#2-1-architecture-hexagonale-java@4853a77` la nomme.

```mermaid
flowchart LR
  entrants["infrastructure/in (web) ; runtime (contrôleur v2) ; login, gitlab, repository"] --> app["application ; domain/runtime (cœur d'écriture)"]
  app --> dom["domain"]
  sortants["infrastructure/out (vault, agent, runtime, space), auxiliary, secret"] --> dom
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
| Nommage (entités, fichiers, interfaces, événements) | Ports en `...Port` sous `domain/port/inbound` et `domain/port/outbound`, adapters en `...Adapter`, cas d'usage entrant en `...UseCase` et son service en `...Service` `[ADOPTÉ]` (`agf-studio-back:src/main/java/fr/bpifrance/agfstudio/domain/port/`, `agf-studio-back:src/main/java/fr/bpifrance/agfstudio/application/`). Un artefact s'adresse par son ID (`req-014`), un document vivant par son nom de type (`prd`, `architecture`, `design`, `experience`, `product-glossary`) `[hypothèse]` (`adr-016`, `adr-015`, `architecture#q19`). Une conversation a deux refs, `agf-studio/conv-{id}/approved` (les commits approuvés, avancés dans `main` sur « OK ») et `agf-studio/conv-{id}/draft` (le travail non approuvé, jamais fusionné), noms calculés une fois par le back end et persistés, sans slug ; le préfixe `agf-studio/` est réservé au produit et protégé dans GitLab (`adr-024`, `adr-030`, `architecture#d117`) ; un espace se désigne par son trigramme, paramètre `{trigramme}` (`adr-018`) ; `{vault}` est le nom que la configuration donne au dossier d'un vault, unique. |
| Données et formats (identifiants, dates, erreurs, enveloppes) | Erreurs en `application/problem+json` avec `code` et `reference` `[ADOPTÉ]` (`agf-studio-back:src/main/java/fr/bpifrance/agfstudio/infrastructure/in/web/ApiExceptionHandler.java`). Préfixe `/api/v1` (lectures, profil éphémère, accès) et `/api/v2` (conversations durables), ressources au pluriel en minuscules, réponse `{ "data": … }` `[ADOPTÉ]` (`agf-studio-back:src/main/java/fr/bpifrance/agfstudio/infrastructure/in/web/DataResponse.java`), d'après `ck:2-architecture#2-3-conception-d-api-rest@a02aa42` ; les formes sont celles du fichier OpenAPI (`adr-004`). La date d'une entrée reste `AAAA-MM-JJ` ; celle de git garde son fuseau ; le format affiché est une question du design (`experience#q20`). |
| État et transverse (mutation, erreurs, journalisation, configuration, authentification) | Le vault ne change que par les skills d'agf-method exécutés par les agents, et par les fichiers joints que le back end dépose après ses contrôles (`adr-007` ; dans le pod, à décider, `architecture#q44`) ; un changement entre dans la branche de la conversation par un commit exact que l'utilisateur a relu et approuvé, poussé aussitôt, et dans `main` par « OK » : rebase, confirmation si `main` a bougé, `agf-method check` sur l'arbre rebasé comparé à celui de `main`, avance rapide seule, auteur et committer à l'identité de l'utilisateur (`adr-024`, `adr-017`) ; les opérations sont durables et reprises par identifiant sous un verrou de conversation et un verrou d'espace tenus par le back end (`adr-024`) ; la marche locale suit encore la règle d'avant `adr-024` (voir `## Écarts`) ; là où le remote se lit, le back end relit le clone de lecture au moins toutes les 30 s et l'avance en avance rapide (`adr-023`) ; l'état de la plateforme ne change que dans ses agrégats MongoDB, chacun avec un seul écrivain (`adr-018`). Un script d'agf-method qui échoue ou dépasse son délai est dit pour la partie concernée, jamais par les artefacts d'un autre vault (`req-028#ac5`, `adr-015`). Aucun secret dans la configuration commitée ; jetons GitLab et conversations chiffrés, jamais renvoyés ni journalisés (`adr-019`) ; jeton GitHub en mémoire de session, passé au seul conteneur du CLI par un secret monté du pod sur EKS et par son entrée standard sur le poste (`adr-024`), et diff contrôlé contre les secrets avant chaque commit, connexion allumée ou éteinte (`adr-005`, `adr-025`, `architecture#d10`). Connexion éteinte, le profil complet lit cinq variables d'environnement du back end et aucun fichier : `COPILOT_GITHUB_TOKEN`, `AGF_STUDIO_GITLAB_VAULT_TOKEN` et `AGF_STUDIO_GITLAB_CODE_TOKEN` (`adr-025`), puis l'identité git du poste, `AGF_STUDIO_GIT_USER_NAME` et `AGF_STUDIO_GIT_USER_EMAIL`, que la commande de démarrage lit dans la configuration git du poste (`ftr-008#d15`). Sur le poste, un seul jeton du vault en lecture et en écriture, jamais les credentials git du poste ; toute route du back end exige le cookie du jeton de lancement, à usage unique, et toute requête qui modifie un `Origin` exact (`adr-025`) ; au plus 8 pods de session et 8 réseaux simultanés par instance locale `[observé]` (`agf-studio-back:src/main/java/fr/bpifrance/agfstudio/infrastructure/runtime/DockerConversationPods.java`). Toute réponse HTTP porte les en-têtes de sécurité obligatoires (CSP `default-src 'self'`, `nosniff`, `X-Frame-Options: DENY`, HSTS, `Cache-Control: no-store` pour les données sensibles) `[document]` (`ck:7-securite#7-4-securite-backend-java/securite-http-en-tetes-obligatoires@265a822`). |
| Lectures de la méthode, relecture du clone et flux (valeurs) | Limiteur `AgfMethodProcessLimiter` (`adr-015`) : 4 processus actifs, file FIFO de 16 demandes, une agrégation soumet 4 lectures non terminées au plus, 8 agrégations de vaults distincts, 16 clients par agrégation ; échéance absolue de 10 s par opération agrégée (20 s pour `getVaultResumption` et `getArtifactQuestion` en profil local, `adr-011`), arrêt 500 ms avant (soit 9,5 s), délai maximal de 10 s par appel de la commande, 500 clés au plus avant les lectures de questions de la reprise ; le contrôle de démarrage de la méthode garde ses 10 s (`architecture#d63`). Le coût d'une résolution au clic est une recherche typée plus deux lectures pour un type éligible ; celui de la liste, l'inventaire des clés plus N lectures éligibles, N au plus égal au nombre total de clés. Clone de lecture : intervalle d'au plus 30 s, relecture de `space-setup` et `space-progress` par le front toutes les 30 s, d'où au plus 60 s avant qu'une fusion d'un autre poste se voie (`adr-023`). Flux de conversation : commentaire `:hb` toutes les 15 s sans identifiant ni donnée, curseur `Last-Event-ID`, erreur `cursor-unavailable` en `409`, `Cache-Control: no-store` (`adr-021`). Verrous d'espace : collection `space-locks`, un document par espace (`adr-018`, `adr-024`). |


## Repositories

| Repository | Rôle | Contenu | Intégration continue |
|---|---|---|---|
| agf-studio-acceptance | acceptance | Le repository de tests d'acceptation, celui du tester : 61 fichiers `.feature` et 273 scénarios (`find agf-studio-acceptance:src/test/resources/features -name '*.feature'`), Cucumber-JVM sur Java 25, `compose.yaml` (Mongo épinglé, WireMock, back et front), `stack/`, `stubs/` `[observé]`. Son contenu de test n'a pas suivi le code depuis 2026-10-23 (dernier commit de contenu), seule l'image Mongo a été épinglée le 2026-11-05 : aucun appel à `/api/v2`, un horloge `/internal/clock` que le back n'expose plus `[observé]`. Remote `https://github.com/sandbox/agf-studio-acceptance.git`, branche `main` (`agf-method/config.toml`). | `agf-studio-acceptance:ci/acceptance`, `agf-studio-acceptance:ci/dry-run` ; aucun fichier de pipeline |
| agf-studio-back | back end | Le back end Spring Boot : lectures du vault, progression, connexion, credentials, runtime des conversations durables et auxiliaire git ; contrat `agf-studio-back:contracts/openapi.yaml` (`adr-004`) ; images dans `container/`, kit du spike EKS dans `spike/eks-fit/` `[observé]`. Remote `https://github.com/sandbox/agf-studio-back.git`, branche `main` (`agf-method/config.toml`). | `agf-studio-back:ci/build`, `ci/unit`, `ci/contract`, `ci/mongo`, `ci/local-full` et `ci/local-full-test`, `ci/local-chat` et `ci/local-chat-test`, `ci/runtime-*` ; aucun fichier de pipeline |
| agf-studio-front | front end | Le front Angular : lecture des artefacts (`artifacts/`, `workspace/`), conversations v1 (`conversation/`) et v2 (`runtime/`), connexion (`session/`, `launch/`), credentials (`credentials/`) et progression (`progression/`) ; `tokens.css` et trois polices `[observé]`. Remote `https://github.com/sandbox/agf-studio-front.git`, branche `main` (`agf-method/config.toml`). | `agf-studio-front:ci/build`, `ci/unit`, `ci/accessibility`, scripts de parcours `ci/runtime-*-desktop.mjs`, `ci/csp-check.mjs` ; aucun fichier de pipeline |

## Interfaces

Le contrat HTTP est `agf-studio-back:contracts/openapi.yaml` `[observé]` : 66 chemins, 75 opérations (compte par script sur `paths`), vérifié par `agf-studio-back:ci/contract`. Pour une route que le fichier ne décrit pas, la source est le dossier `contracts/` de la feature qui la crée, un fichier par contrat, avec un schéma `Problem` identique (`adr-004`, `architecture#d11`).

| Interface | Sens | Type | Propriétaire | Emplacement | Version | Authentification | Double de test |
|---|---|---|---|---|---|---|---|
| `vaults` | fournie | API HTTP GET `/api/v1/vaults…` | back end | `agf-studio-back:contracts/openapi.yaml`, `listVaults` ; `infrastructure/in/web/` | 0.1.0 | session et espace si la connexion est allumée | tests du back |
| `vault-overview` | fournie | API HTTP GET `/api/v1/vaults…` | back end | `agf-studio-back:contracts/openapi.yaml`, `getVaultOverview`, `readVaultActivity` ; `infrastructure/in/web/` | 0.1.0 | session et espace si la connexion est allumée | tests du back |
| `artifact-list` | fournie | API HTTP GET `/api/v1/vaults…` | back end | `agf-studio-back:contracts/openapi.yaml`, `listArtifacts` ; `infrastructure/in/web/` | 0.1.0 | session et espace si la connexion est allumée | tests du back |
| `artifact` | fournie | API HTTP GET `/api/v1/vaults…` | back end | `agf-studio-back:contracts/openapi.yaml`, `getArtifact` ; `infrastructure/in/web/` | 0.1.0 | session et espace si la connexion est allumée | tests du back |
| `artifact-links` | fournie | API HTTP GET `/api/v1/vaults…` | back end | `agf-studio-back:contracts/openapi.yaml`, `getArtifactLinks` ; `infrastructure/in/web/` | 0.1.0 | session et espace si la connexion est allumée | tests du back |
| `artifact-graph` | fournie | API HTTP GET `/api/v1/vaults…` | back end | `agf-studio-back:contracts/openapi.yaml`, `getArtifactGraph` ; `infrastructure/in/web/` | 0.1.0 | session et espace si la connexion est allumée | tests du back |
| `artifact-history` | fournie | API HTTP GET `/api/v1/vaults…` | back end | `agf-studio-back:contracts/openapi.yaml`, `getArtifactHistory` ; `infrastructure/in/web/` | 0.1.0 | session et espace si la connexion est allumée | tests du back |
| `artifact-diff` | fournie | API HTTP GET `/api/v1/vaults…` | back end | `agf-studio-back:contracts/openapi.yaml`, `getArtifactDiff` ; `infrastructure/in/web/` | 0.1.0 | session et espace si la connexion est allumée | tests du back |
| `decision-log` | fournie | API HTTP GET `/api/v1/vaults…` | back end | `agf-studio-back:contracts/openapi.yaml`, `getDecisionLog` ; `infrastructure/in/web/` | 0.1.0 | session et espace si la connexion est allumée | tests du back |
| `repositories` | fournie | API HTTP GET `/api/v1/vaults…` | back end | `agf-studio-back:contracts/openapi.yaml`, `listVaultRepositories` ; `infrastructure/in/web/` | 0.1.0 | session et espace si la connexion est allumée | tests du back |
| `home` | fournie | API HTTP GET, profil Spring `local` seulement | back end | `agf-studio-back:contracts/openapi.yaml`, `getVaultResumption`, `getArtifactQuestion` ; `infrastructure/in/web/HomeReadController.java` | 0.1.0 | session et espace si la connexion est allumée | tests du back |
| `conversations` | fournie | API HTTP, v1 : 21 opérations avec les trois lignes suivantes et `evolution-workflow`, `local-spaces`, `method-help` ; v2 : 30 opérations `/api/v2/…` (espaces et capacités, ouverture, messages, reprises, interruptions, fermetures, changements, activité, opérations, suites de fin) | back end | `agf-studio-back:contracts/openapi.yaml` ; v1 `infrastructure/local/LocalChatController.java` (profil `local-ephemeral`), v2 `infrastructure/runtime/RuntimeV2Controller.java` ; compléments `contracts/conversations-v2*.json` | 0.1.0 | jeton de lancement ; session et espace en v2 | `ci/runtime-*`, parcours du front |
| `conversation-stream` | fournie | API SSE : `streamConversation` (v1), `streamDurableConversation` (v2 `/events`) | back end | `agf-studio-back:contracts/openapi.yaml` | 0.1.0 | comme `conversations` | `ci/runtime-*` |
| `conversation-review` | fournie | API HTTP : `getReview` et fusions (v1) ; `prepareDurableReview`, `approveDurableReview`, `confirmDurableIntegration` (v2) | back end | `agf-studio-back:contracts/openapi.yaml` | 0.1.0 | comme `conversations` | `ci/runtime-*` |
| `evolution-workflow` | fournie | API HTTP v1 : revues par étape, commits, fins | back end | `agf-studio-back:contracts/openapi.yaml`, `prepareStagedReview`, `approveStagedCommit`, `completeEvolution` ; `infrastructure/local/LocalEvolutionController.java` | 0.1.0 | jeton de lancement | tests du back |
| `local-spaces` | fournie | API HTTP GET : `listLocalSpaces`, `listLocalSpaceBindings` | back end | `agf-studio-back:contracts/openapi.yaml` | 0.1.0 | jeton de lancement | tests du back |
| `method-help` | fournie | API HTTP GET : `getMethodHelp` | back end | `agf-studio-back:contracts/openapi.yaml` ; `infrastructure/local/MethodHelpController.java` | 0.1.0 | accès de l'espace | fixtures des définitions installées |
| `space-progress` | fournie | API HTTP GET : `getSpaceProgress` | back end | `agf-studio-back:contracts/openapi.yaml` ; `infrastructure/in/web/SpaceProgressController.java` | 0.1.0 | session et espace si la connexion est allumée | tests du back |
| `session` | fournie | API HTTP : `createSession`, `getSession`, `deleteSession`, `exchangeLaunchToken` (`/launch`) | back end | `agf-studio-back:contracts/openapi.yaml` ; `infrastructure/login/LoginController.java`, `infrastructure/local/LaunchController.java` | 0.1.0 | cookie de session ou jeton de lancement ; Origin exact pour modifier | tests du back |
| `spaces` | fournie | API HTTP GET : `listSpaces` | back end | `agf-studio-back:contracts/openapi.yaml` ; `infrastructure/login/LoginController.java` | 0.1.0 | session et espace si la connexion est allumée | tests du back |
| `space-gitlab-tokens` | fournie | API HTTP : `getSpaceGitlabTokens`, `putSpaceGitlabTokens` | back end | `agf-studio-back:contracts/openapi.yaml` ; `infrastructure/gitlab/GitlabCredentialsController.java` | 0.1.0 | session et espace si la connexion est allumée | tests du back |
| `repository-credentials` | fournie | API HTTP GET/PUT : `getRepositoryCredentials`, `replaceRepositoryCredentials` | back end | `agf-studio-back:contracts/openapi.yaml` ; `infrastructure/repository/RepositoryCredentialsController.java` | 0.1.0 ; exception `adr-029` | session et membre pour lire ; Origin exact et rôle utilisateur pour remplacer | vérificateur GitHub HTTP local, Mongo isolé |
| `space-setup` | fournie | API HTTP à écrire : ni contrôleur ni opération dans le fichier `[observé]` | back end | `[hypothèse]` à écrire par la feature qui la porte (`adr-004`) | — | — | — |
| `space-code-repositories` | fournie | API HTTP à écrire : ni contrôleur ni opération dans le fichier `[observé]` | back end | `[hypothèse]` à écrire par la feature qui la porte (`adr-004`) | — | — | — |
| `conversation-attachments` | fournie | API HTTP à écrire : ni contrôleur ni opération dans le fichier `[observé]` | back end | `[hypothèse]` à écrire par la feature qui la porte (`adr-004`) | — | — | — |
| `vault-graph` | fournie | API HTTP à écrire : ni contrôleur ni opération dans le fichier `[observé]` | back end | `[hypothèse]` à écrire par la feature qui la porte (`adr-004`) | — | — | — |
| `refresh` | fournie | API HTTP à écrire : ni contrôleur ni opération dans le fichier `[observé]` | back end | `[hypothèse]` à écrire par la feature qui la porte (`adr-004`) | — | — | — |
| `runs` | fournie | API HTTP à écrire : ni contrôleur ni opération dans le fichier `[observé]` | back end | `[hypothèse]` à écrire par la feature qui la porte (`adr-004`) | — | — | — |
| `neurones-token` | fournie | API HTTP à écrire : ni contrôleur ni opération dans le fichier `[observé]` | back end | `[hypothèse]` à écrire par la feature qui la porte (`adr-004`) | — | — | — |
| `neurones-links` | fournie | API HTTP à écrire : ni contrôleur ni opération dans le fichier `[observé]` | back end | `[hypothèse]` à écrire par la feature qui la porte (`adr-004`) | — | — | — |
| `cli-continuity-control` | fournie | protocole interne signé | back end et processus PID1 de l'image CLI | `agf-studio-back:contracts/internal/cli-continuity-control-v1.json` | 1.0.0 | clé technique volatile, HMAC (`adr-027`) | vecteurs hors ligne, preuve PID1 (`agf-studio-back:container/continuity/`) |
| `git-auxiliary` | fournie | protocole interne | back end et image auxiliaire | `agf-studio-back:contracts/internal/git-auxiliary.yaml` (socle), `git-auxiliary-resolution-1.2.0.yaml`, `git-auxiliary-changes-v1.yaml` ; enveloppe `infrastructure/auxiliary/protocol/` | socle 1.1.0 ; suppléments 1.2.0 (résolution) et v1 (changements) | HMAC par secret de pod, génération, numéro monotone (`adr-028`) | vecteurs signés, anti-rejeu |
| Sorties JSON de la commande `agf-method` (`links`, `resolve`, `check`, `ids`, `entries list`, `catalogue`) | consommée | données | agf-method (le back end ne les écrit pas) | commande installée sur le poste et dans les images, `https://github.com/sandbox/agentic-factory` (`repositories/agf-method`) | 0.11.0 (`agf-method/manifest.toml` du vault) ; le back prend en charge 0.11.0 et 0.12.0 (`SupportedMethodVersions`, `adr-016`) | — | — |

- Une route de lecture dont le script ou la lecture git échoue ou dépasse le délai répond `503` avec `Retry-After` et un code `<contrat>-unavailable`, sauf les liens, qui le disent par sens dans une réponse `200` (`req-028#ac5`).
- Les événements de la session sont en `text/event-stream` (`adr-021`). Un traitement asynchrone répond `202` et `Location` (`ck:2-architecture#2-3-conception-d-api-rest@a02aa42`) ; la famille v2 le porte par une ressource `operations`.
- Connexion allumée, toute route sous `/api/v1/vaults` et `/api/v1/spaces` répond `401` (`session-required`) sans session et `403` (`space-forbidden`) hors de la liste de l'espace ; connexion éteinte, `session`, `GET /api/v1/spaces` et `space-gitlab-tokens` répondent `404` `login-disabled` (`adr-025`, `req-042`).
- Avant chaque fusion, l'auxiliaire git du pod extrait les deux arbres (la tête rebasée et `main`), contrôlés par `agf-method check` sous un autre utilisateur système : dans un conteneur de contrôle éphémère sur le poste (`adr-025`), d'une façon encore ouverte sur EKS (`architecture#q43`). Le back end n'appelle ni `entries verdict` ni `vault-git` ; `adr-015` reste.

## Pile technique

Versions lues dans les fichiers de build au 2026-11-05 `[observé]` ; le code en reste propriétaire.

| Nom | Version |
|---|---|
| Java | 21 (exception `adr-002`) `[observé]` (`agf-studio-back:pom.xml`) ; acceptation en Java 25 |
| Spring Boot | 3.5.16 (exception `adr-002`, qui dit 3.5.3 : seule la ligne 3.5 est l'exception) `[observé]` |
| JGit | 6.10.1 `[observé]` |
| springdoc-openapi, swagger-parser (tests de contrat) | 2.8.9, 2.1.31 `[observé]` |
| Driver MongoDB | `mongodb-driver-sync`, version gérée par Spring Boot `[observé]` ; serveur `mongo:8.0.12@sha256:95a98776…` (`agf-studio-back:ci/local-full`, `agf-studio-acceptance:compose.yaml`) |
| Copilot SDK Java | 1.0.25 (`com.github:copilot-sdk-java`) `[observé]` (`agf-studio-back:pom.xml`) |
| Copilot CLI (image de session) | 1.0.102, épinglé et attesté (`agf-studio-back:container/Dockerfile`, `container/attest.py`) ; uv 0.13.6, agf-method 0.11.0 |
| Image de l'auxiliaire git | `agf-studio-back:container/auxiliary/Dockerfile` : `uv:0.13.6`, `eclipse-temurin:21-jre-jammy`, `node:22-bookworm`, chacune avec un digest ; versions de git 2.39.5, uv 0.13.6, Python 3.14.0, Java 21.0.13+9, agf-method 0.11.0 dans `container/auxiliary/versions.json` |
| Images d'exécution | back : `eclipse-temurin:21-jre@sha256:0b99b337…` (`agf-studio-back:.agf/app.Dockerfile`, avec Python 3, `git`, `uv` non épinglé, sans agf-method) ; front : `nginx:1.30-alpine@sha256:0e52bd05…` (`agf-studio-front:.agf/app.Dockerfile`) |
| Versions d'agf-method acceptées | 0.11.0 et 0.12.0 (`SupportedMethodVersions`), mais le chemin runtime n'accepte que 0.11.0 (`agf-studio-back:src/main/java/fr/bpifrance/agfstudio/infrastructure/runtime/ConfiguredRuntimeVaults.java:41`) ; images épinglées à 0.11.0 (`container/auxiliary/versions.json`, `container/attest.py`) |
| Kubernetes (EKS) | version à fixer avec l'équipe AWS (`architecture#q28`) ; profil Pod Security `restricted` (`adr-030`) |
| Docker (poste) | Docker Desktop, version non épinglée `[hypothèse]` ; image `docker:27.5.1-cli` pour le contrôle (`agf-studio-back:container/runtime-acceptance/Dockerfile`) |
| Angular | 20.3 (exception `adr-002`) `[observé]` (`agf-studio-front:package.json`, `^20.3.0`) |
| TypeScript, Karma, marked, diff2html, highlight.js | 5.9, 6.4, 15.0, 3.4.56, 11.11.1 `[observé]` (`agf-studio-front:package.json`) |
| Maven | wrapper du repository `[observé]` (`agf-studio-back:.mvn/wrapper/maven-wrapper.properties`) |

Le SDK Java lance le CLI lui-même ou se connecte à un CLI lancé en serveur dans un autre conteneur (`setCliUrl`) ; le pod de session exige le second cas (`adr-030`). Absents du code : une bibliothèque de diff mot à mot (le diff vient de git), Caffeine, ArchUnit `[observé]`.

## Structure et déploiement

**Aujourd'hui, Docker sur un seul hôte.** Le MVP est Docker sur un hôte jusqu'à ce que SP-1 passe (`adr-030`, `architecture#d113`) ; aucun code Kubernetes n'existe, et le kit du spike est dans `agf-studio-back:spike/eks-fit/` `[observé]`. Un seul exemplaire du back end tourne.
Compositions `[observé]` :

- `local-full` (`agf-studio-back:ci/local-full`) : le profil complet et persistant, `agf-studio.runtime=local-full`, connexion et MongoDB (réplica `rs0`, mot de passe et clés de chiffrement en fichiers privés) ; le back end publié sur `127.0.0.1` seulement, un réseau Docker de données, les images du back, de l'auxiliaire et du CLI, un conteneur Mongo.
- `local-ephemeral` (`agf-studio-back:ci/local-chat`) : le profil local éphémère, conversations en mémoire et workflow d'évolution dans `infrastructure/local`, sous l'exception `adr-009`.
- Clones de lecture : sous le dossier des données (`agf-studio.read-clones.data-directory`), `<espace>/vault` par espace, relus à intervalle (15 s par défaut, au plus 30 s demandées par `adr-023`) (`agf-studio-back:src/main/java/fr/bpifrance/agfstudio/infrastructure/out/readclone/ReadCloneConfiguration.java`).
- Pod de session sur Docker : deux conteneurs (CLI dans l'espace réseau de l'auxiliaire), un réseau par conversation, des volumes `vault/`, `code/`, `git/`, `check/`, un conteneur de contrôle éphémère ; seul le back end atteint le moteur Docker (`infrastructure/runtime/DockerConversationPods.java`, au plus 8 pods et 8 réseaux).

```mermaid
flowchart TB
  nav["Navigateur"] --> web["Front Angular (nginx sur le poste ; CloudFront en cible)"]
  web -->|"/api, cookie du jeton de lancement"| be["Back end Spring Boot (un exemplaire, conteneur Docker ; EKS en cible)"]
  be -->|"Copilot SDK Java, jeton GitHub par entrée standard"| cli["Pod de session, conteneur Copilot CLI : super agent, skills d'agf-method"]
  be -->|"ordres signés : open, resume, read, check, commit, push, rebase, fusion"| aux["Pod de session, conteneur git auxiliaire : jetons GitLab, agf-method"]
  cli --- vols[("Volumes du pod : vault/, code/, git/, check/")]
  aux --- vols
  be -->|"socket du moteur Docker"| ctl["Conteneur de contrôle éphémère : agf-method check, sans réseau ni secret"]
  be -->|"commande agf-method, processus bornés"| cmd["agf-method (lecture)"]
  be --> mongo[("MongoDB : espaces, conversations chiffrées, journal, verrous")]
  be --- ro[("Clone de lecture de main par espace : dossier des données")]
  aux -->|"clone, push de la branche, avance rapide de main"| gl["GitLab"]
  be -->|"relecture de main"| gl
```

Le même conteneur de back end doit tourner en local et sur EKS (`adr-025`) ; la cible : chaque conversation qui écrit a son pod jetable et le back end n'a aucun système de fichiers de conversation (`adr-030`). Le jeton de lancement est en vigueur (`agf-studio-back:src/main/java/fr/bpifrance/agfstudio/infrastructure/local/LocalOriginFilter.java`). Connexion éteinte, un espace, les jetons pris dans l'environnement du back end ; connexion allumée, le jeton GitHub fine-grained collé (`adr-005`). MongoDB : Atlas sur AWS en cible, conteneur sans port publié sur le poste (`adr-018`, `adr-025`). Les pratiques EKS et CloudFront de l'entreprise sont à obtenir (`architecture#q28`) ; un déploiement partagé attend la revue de l'exception `adr-002`. Contrats préparés : `product-knowledge/architecture/documents/runtime-isole-durable.md` et `product-knowledge/architecture/documents/persistence-espaces-et-secrets.md`.

## Carte capabilities → architecture

Les capabilities `retired` ne sont pas reprises ; un emplacement à créer est `[hypothèse]`.

| Capability ou zone | Vit dans | Régie par |
|---|---|---|
| `cap-acces` | `agf-studio-back:src/main/java/fr/bpifrance/agfstudio/infrastructure/login/` (connexion GitHub, filtre, session), `infrastructure/local/` (jeton de lancement) ; front `session/`, `launch/` `[observé]` ; OAuth du profil partagé à créer | `adr-003`, `adr-005`, `adr-025` |
| `cap-administration` | `…/infrastructure/{gitlab,repository,secret}/` (jetons GitLab, credentials, chiffrement), `…/infrastructure/out/space/` (agrégat espace MongoDB), `ConfiguredVaultCatalogAdapter` ; front `credentials/`, `progression/` `[observé]` | `adr-018`, `adr-019`, `adr-022`, `adr-015`, `adr-025`, `adr-029` |
| `cap-consultation` (liste, page, aperçu) | `…/application/` (`ListArtifactsService`, `GetArtifactService`, `GetVaultOverviewService`) ; front `artifacts/`, `workspace/` `[observé]` | `adr-015`, `adr-016`, `adr-001`, `adr-004` |
| `cap-navigation` | `…/application/GetArtifactLinksService.java`, `GetArtifactGraphService.java` ; front `artifacts/` `[observé]` | `adr-015`, `adr-016`, `adr-001` |
| `cap-historique` | `…/application/GetArtifactHistoryService.java`, `GetArtifactDiffService.java`, `…/infrastructure/out/vault/JGitArtifactHistoryAdapter.java` `[observé]` | `adr-017`, `adr-016` |
| `cap-super-agent` | `…/infrastructure/runtime/` (conversations durables), `…/infrastructure/auxiliary/`, `…/infrastructure/out/agent/` (Copilot SDK, Docker), `…/infrastructure/local/` (éphémère) ; front `runtime/`, `conversation/` `[observé]` | `adr-030`, `adr-028`, `adr-007`, `adr-019`, `adr-021`, `adr-020`, `adr-014`, `adr-025`, `adr-027` |
| `cap-mesure-usage` | à créer : aucun `UsageEvent` n'existe dans le code `[observé]` (`grep -rl UsageEvent agf-studio-back:src` vide) ; événements d'usage dans MongoDB | `adr-018`, `adr-019` |
| `cap-nfr` | transverse | conventions, `adr-012`, `adr-002`, `adr-015`, `adr-025` |

## Écarts

Écarts du code de `main` au 2026-11-05 `[observé]`, un par adr dont la règle n'est pas suivie.

| adr | Composant | Plan de mise en conformité |
|---|---|---|
| `adr-030` | Le runtime attend un bail de 5 minutes avant de reprendre un pod perdu (`agf-studio-back:src/main/java/fr/bpifrance/agfstudio/infrastructure/runtime/RuntimeRecovery.java`, `LEASE`, `leaseWait`), n'écrit le travail non approuvé qu'à la rétention (`saveUnapproved`), n'a ni réconciliateur ni adaptateur Kubernetes ; un tour d'agent est plafonné à 120 s au total (`agf-studio-back:src/main/java/fr/bpifrance/agfstudio/infrastructure/out/agent/RuntimeCopilotSession.java`). | Les stories du rapport ARCH-02, la première étant le point de reprise à chaque fin de tour puis la reprise sans attendre l'échéance du bail ; délai d'inactivité à la place du plafond de 120 s ; banc de panne sur un vrai cluster avant toute annonce du profil partagé. |
| `adr-030`, `architecture#d117` | Le code nomme encore les refs de conversation de l'ancien schéma ; la branche `fix/conversation-refs` du back les renomme en `agf-studio/conv-{id}/approved` et `/draft` et la branche de travail en `agf-studio/wip/conv-{id}`, non fusionnée ; `remoteReason` n'est pas posé. | Fusion de `fix/conversation-refs` ; `remoteReason` avec les stories ARCH-02. |
| `adr-012` | Aucun test d'architecture (ArchUnit) sur `main` (`architecture#q1`) ; 9 des 19 ports hors de `domain/port/outbound` ; `infrastructure/runtime` (30 fichiers, `RuntimeConversations.java` de 2 295 lignes) porte le cœur d'écriture hors des couches `application` ; `infrastructure/local` et `infrastructure/config` hors des quatre couches ; `AgentRuntimePort`, `IdentityPort`, `UsageEventPort`, `GitLabTokenPort`, `FactoryRunPort` absents. | ArchUnit en cours (branche `fix/arch-guards`, violations gelées) ; un ADR des couches du runtime avant toute nouvelle story du runtime ; chaque port à la première story qui l'utilise ; `infrastructure/local` disparaît avec le profil éphémère (`adr-009`). |
| `adr-015`, `adr-016` | `FileSystemArtifactReaderAdapter` et `FileSystemDecisionLogAdapter` lisent eux-mêmes le frontmatter et `product-delivery/history/*.md` (`agf-studio-back:src/main/java/fr/bpifrance/agfstudio/infrastructure/out/vault/`) ; `resolve --artefact` n'est utilisé que par l'aide de la méthode et le contrôle du workflow local. | Passer par `agf-method entries list --all` et `resolve --artefact` dans la prochaine story qui touche le journal ou les statuts ; lacune remontée. |
| `adr-015`, `adr-022` | Le limiteur (`CEILING = 4` dans `AgfMethodProcessLimiter`) ne tient pas à dix espaces : mesuré le 2026-11-01, une lecture d'accueil coûte 25 à 45 secondes-processus pour 4 places, les refus écrivent une trace complète, les clients qui ignorent `Retry-After` gardent 100 % de refus. | Solution de fond (`architecture#d99`) : `agf-method entries list --all`, demande déposée dans l'inbox de l'umbrella ; valeurs provisoires à mesurer `[hypothèse]` : 12 agrégations, file de 48, pool de questions de 12. |
| `adr-015`, `adr-008` | `AgfMethodProcessLimiter` libère la place d'un contrôle de workflow local qui finit en `process-cleanup-unconfirmed` sans récolte confirmée ; les preuves de concurrence et de nettoyage ne sont pas acquises. | `sty-076` : matrice de concurrence, plafond partagé, annulation et récolte ; exception d'`adr-008` à revoir le 2026-11-15. |
| `adr-023` | Le clone de lecture et sa relecture existent (`ManagedReadClones`), mais aucune route `refresh` ; le back ne clone pas encore les repositories de code. | La feature qui porte `refresh`, `req-066` pour les clones de code. |
| `adr-018` | L'agrégat espace existe (`MongoSpaceStore`, pseudonyme) ; ni membre ni saut du guide de premier usage ; `space-setup` n'existe pas. | `ftr-004`, `ftr-005`. |
| `adr-003`, `adr-022` | Aucune connexion GitHub OAuth du profil partagé ; pas d'espace sur EKS. | Tranche partagée, après SP-1. |
| `adr-004` | `space-setup`, `space-code-repositories`, `conversation-attachments` n'ont ni contrôleur ni opération (`grep` des mappings) ; `runs`, `refresh`, `vault-graph` non plus. | La feature qui porte chaque route l'ajoute au fichier OpenAPI en la construisant. |
| `adr-007` | Le dépôt des fichiers joints suppose un worktree que le pod n'a pas ; aucune route de dépôt. | L'ADR qui remplacera `adr-007` (`architecture#q44`). |
| `adr-025` | Le profil local lit le vault par le chemin du catalogue `agf-studio.vaults` (`adr-009`) ; `LocalEvolutionGit` pousse avec `AGF_STUDIO_GIT_TOKEN` (`agf-studio.workflow.git-token`) ; aucun déploiement EKS. | Ces éléments disparaissent avec `infrastructure/local` (écart d'`adr-012`) ; EKS avec la tranche partagée. |
| `adr-008`, `adr-009`, `adr-002`, `adr-027` | Exceptions ouvertes, à revoir le 2026-11-15 : lectures locales en UUID et délai synchrone (`adr-008`), conversations en mémoire sans MongoDB sur le profil éphémère (`adr-009`), Java 21 et Spring Boot 3.5 (`adr-002`), continuation locale du fournisseur dont la preuve réelle manque (`adr-027`). | Revue du 2026-11-15, une décision par exception. |
| `adr-014` | Aucun `FactoryRunPort`. | La feature qui porte `runs` (`architecture#q39`). |
| `adr-019` | Le chiffrement est en place (`AesGcmSecretCipher`) ; `SecretMask` du profil éphémère reste. | Disparaît avec `infrastructure/local`. |
| `adr-029` | Le choix d'un vault GitHub étend la portée GitLab des adr-019, adr-023, adr-025 ; les credentials des repositories de code GitHub sont hors de la tranche ; la preuve de revue, publication et reprise reste à établir. | Preuves de `sty-106` ; revue de l'exception. |

## Reporté

- Plus de deux rôles dans un espace : deux rôles, utilisateur et viewer, seul l'utilisateur lie (`prd#d51`) ; le périmètre du viewer reste à décider (`prd#q25`).
- La délégation GitLab par utilisateur : à décider quand l'outil s'ouvre au-delà du premier cercle (`prd#d30`).
- La réutilisation du runtime d'agf-orchestrator : à la revue d'`adr-014`, quand l'orchestrateur aura séparé son runtime de ses workflows.
- HashiCorp Vault pour les clés : à décider si la sécurité le demande (`adr-019`).
- Plusieurs exemplaires du back end : un seul au MVP, le volume EBS ne s'attachant qu'à un nœud et une zone ; un volume partagé (EFS) le permettrait (`adr-025`, `adr-022`).
- Un proxy de sortie pour les sessions sur le poste : écarté pour l'instant, la sortie reste ouverte et l'API locale est fermée par le jeton de lancement (`adr-025`) ; à reprendre si l'agent ne doit plus joindre les services du poste ni le réseau local.
- La recherche à grande échelle : la liste se filtre dans le back end (`?type=`, `?status=`) ; à décider au-delà de quelques milliers d'artefacts `[hypothèse]`.
- La supervision, les traces et les logs : à décider avec le déploiement partagé.
- Un pool de pods de session pré-démarrés : un pod se crée en quelques secondes `[hypothèse]` ; à décider quand le temps d'ouverture d'une conversation aura été mesuré (`adr-030`).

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
- **q28** · 2026-10-20 · open · Quelles sont les pratiques de l'entreprise pour EKS, Kubernetes et CloudFront (compte AWS, réseau, ingress, volumes persistants, images autorisées, sortie vers GitHub et GitLab) ? Elles sont non documentées dans les contraintes d'entreprise : à demander à l'équipe qui gère AWS avant le déploiement partagé (adr-025, adr-024, prd#q15).
  - Posée par : Architect
  - Responsable : Architect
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
_3 décisions remplacées, voir l'historique._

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
- **d103** · 2026-11-03 · [déclaré] Correction de architecture#d102 : l'amendement de l'étape 5 d'adr-024 est porté par adr-028 (proposé, remplace adr-024), qui reprend adr-024 à l'identique hors l'ordre de la fin d'une fusion (annonce fusionnée, CLOSE des deux refs par l'auxiliaire du pod, puis suppression du pod), avec une ligne d'Écarts. d102 reste la décision qui enregistre ce choix ; adr-024 n'est pas édité. adr-028 n'est pas accepté : la porte de revue de l'adr (lentilles de vérification et adverse, verdict inline) n'a pas été tenue par cette exécution, et l'acceptation fera passer adr-024 superseded et appellera la relecture des tickets qui le citent (sty-102, sty-104, sty-106, sty-107 et d'autres, listés par agf-method transition set adr-028 accepted --check-only).
  - Raison : [déclaré] Instruction de l'orchestrateur, sur la délégation du product owner du 2026-11-03, après la revue indépendante ftr-015#d35 (constat 5) : un changement de décision est un nouvel adr, comme le veut la méthode ; aucun humain ni rôle n'y a participé. [document] agf-architecture, règle sur un adr accepté (jamais édité, un nouvel adr avec supersedes) ; précédent architecture#d89, qui renvoie à un adr et à une ligne d'Écarts. [hypothèse] Remplacer adr-024 en bloc plutôt qu'écrire un adr exception garde une seule source de la règle, au prix de la relecture des tickets qui le citent.
  - Remplace : architecture#d102
  - Décidé par : exécution headless
- **d105** · 2026-11-03 · Passage de adr-028 au statut accepted confirmé : La règle est vérifiable par un relecteur ou un contrôle, pas un souhait, et les technologies qu'elle nomme ont une version vérifiée au moment de la rédaction. ; La revue du reviewer a eu lieu sur cette décision : l'angle de vérification et l'angle adversaire, avec le verdict donné en ligne.
  - Raison : confirmé par reviewer
  - Décidé par : reviewer
- **d106** · 2026-11-03 · adr-028 : reste proposé — la revue indépendante lui est favorable (verdict bon : copie fidèle d'adr-024 hors l'étape 5, règle vérifiable, trou restant porté par sty-122) mais l'acceptation est reportée, parce qu'elle ferait passer adr-024 superseded et que agf-method check échoue alors (6 erreurs ticket-cites-replaced-adr : sty-102, sty-104, sty-106, sty-107, sty-119, sty-121) tant que ces tickets citent adr-024.
  - Raison : Acceptation tentée puis annulée dans le même passage : la porte de l'adr passe, mais la règle ticket-cites-replaced-adr rend une erreur par ticket in-progress ou ready qui cite adr-024, soit six erreurs et treize avertissements. Les corriger revient à éditer des tickets en cours de construction ou déjà ready (sty-102, 104, 106, 107, 119, 121) pour un changement qui ne touche que l'ordre de l'étape 5, ce que seuls sty-104 et sty-122 portent. Je ne l'accepte donc pas sans que l'orchestrateur ait décidé de ces citations. Conditions pour l'accepter : mettre adr-028 à la place d'adr-024 dans les références des six tickets (je les ai relus : leur sens ne change pas), puis relancer transition set adr-028 accepted --confirm avec ce verdict. Le contenu de l'adr n'est pas en cause. Les décisions architecture#d104 et sty-121#d7 restent lisibles ; d104 est remplacée par celle-ci.
  - Remplace : architecture#d104
  - Décidé par : reviewer
- **d107** · 2026-11-03 · [déclaré] (product owner d'agf-studio, relais de l'entreprise, 2026-11-03) Réponse à architecture#q27 : oui, le jeton du vault peut pousser en avance rapide sur la branche principale protégée de GitLab, avec le rôle Developer ou Maintainer, le plus bas que permettent les réglages de protection de la branche.
  - Raison : Réponse donnée en personne par le product owner, qui relaie l'entreprise, le 2026-11-03. Elle lève l'[hypothèse] d'adr-025 sur ce droit. Le choix entre Developer et Maintainer suit les réglages de protection effectivement posés (main et agf-studio/*, adr-024) : l'architecte le fixe au provisionnement.
  - Décidé par : product owner d'agf-studio (relais de l'entreprise)
- **d108** · 2026-11-03 · [déclaré] (product owner d'agf-studio, relais de l'entreprise, 2026-11-03) Réponse à architecture#q29 : oui, l'équipe ABD valide MongoDB pour agf-studio (adr-018), au sens de ck:4-bases-de-donnees-offre-de-service@3988ff9.
  - Raison : Réponse donnée en personne par le product owner, qui relaie l'entreprise, le 2026-11-03. Le provisionnement (conteneur en local, MongoDB Atlas sur AWS) reste à faire dans les conditions de la contrainte d'entreprise (TLS, pas de compte d'administration).
  - Décidé par : product owner d'agf-studio (relais de l'entreprise)
- **d109** · 2026-11-03 · [déclaré] (product owner d'agf-studio, relais de l'entreprise, 2026-11-03) Réponse à architecture#q31 : oui, la connexion par GitHub OAuth (adr-003) respecte la doctrine ck:7-securite#7-6-oidc-oauth2@6630f5f ; aucune dérogation à la sécurité n'est à demander.
  - Raison : Réponse donnée en personne par le product owner, qui relaie l'entreprise, le 2026-11-03. La conformité est déclarée, non prouvée dans le vault : [hypothèse] aucune preuve écrite (PKCE, durées de vie) n'est jointe, à joindre si la revue de sécurité la demande.
  - Décidé par : product owner d'agf-studio (relais de l'entreprise)
- **d110** · 2026-11-03 · [déclaré] (product owner d'agf-studio, 2026-11-03) architecture#q28 (pratiques EKS, Kubernetes et CloudFront) n'est pas répondue : le product owner la donnera plus tard. Elle reste ouverte et non bloquante. Elle n'est pas nécessaire pour accepter le périmètre de ftr-014 ; elle l'est avant de construire les stories de déploiement partagé (ftr-014, « Terminé quand » n° 5).
  - Raison : Instruction du product owner du 2026-11-03, consignée par l'analyste (exécution headless) ; aucune question n'est fermée ici.
  - Décidé par : exécution headless
- **d111** · 2026-11-05 · Passage de adr-028 au statut accepted confirmé : La règle est vérifiable par un relecteur ou un contrôle, pas un souhait, et les technologies qu'elle nomme ont une version vérifiée au moment de la rédaction. ; La revue du reviewer a eu lieu sur cette décision : l'angle de vérification et l'angle adversaire, avec le verdict donné en ligne.
  - Raison : confirmé par product owner
  - Décidé par : product owner
- **d112** · 2026-11-05 · Passage de adr-029 au statut accepted confirmé : La règle est vérifiable par un relecteur ou un contrôle, pas un souhait, et les technologies qu'elle nomme ont une version vérifiée au moment de la rédaction. ; La revue du reviewer a eu lieu sur cette décision : l'angle de vérification et l'angle adversaire, avec le verdict donné en ligne.
  - Raison : confirmé par product owner
  - Décidé par : product owner
- **d113** · 2026-11-05 · EKS : le back end sur EKS est le même cœur (image, domaine, journal, protocole signé, opérations durables) mais pas le même chemin de reprise : la pile de relance sur volumes retenus reste dans l'adapter Docker et n'est pas portée. Tant que le spike EKS (SP-1 : images sous `restricted`, secrets montés, contrôle sous un autre utilisateur, NetworkPolicy, temps de démarrage p95 ≤ 20 s images présentes, comportement à la perte d'un nœud) n'a pas réussi, le MVP est « Docker sur un hôte unique » et l'accès à un cluster est demandé à l'équipe AWS (architecture#q28). Cette décision précise adr-025 sans le modifier. Décidé par : product owner d'agf-studio.
  - Raison : revue contradictoire de l'architecture logicielle du 2026-11-04 (inbox/revue-architecture-logicielle-2026-11-04.md, § 8) et revue de préparation à Kubernetes (rapport ARCH-02) ; le chemin de reprise sur volumes retenus est propre à Docker et sa portabilité sur EKS n'est pas prouvée.
  - Décidé par : product owner d'agf-studio
- **d114** · 2026-11-05 · v1 : le retrait de l'API de conversation v1 est daté au jour où sty-106 est prouvée ; d'ici là v1 est marquée `deprecated` dans `contracts/openapi.yaml` par une story. Décidé par : product owner d'agf-studio.
  - Raison : revue contradictoire de l'architecture logicielle du 2026-11-04 (inbox/revue-architecture-logicielle-2026-11-04.md, § 8) et revue de préparation à Kubernetes (rapport ARCH-02) ; deux versions de l'API de conversation coexistent et le retrait de v1 ne doit pas dépendre d'une date arbitraire.
  - Décidé par : product owner d'agf-studio
- **d115** · 2026-11-05 · Couches : adr-012 s'étend au runtime. Un ADR de couches qui ramène `infrastructure/runtime` sous l'hexagone est écrit avant toute nouvelle story du runtime (hors corrections de reprise déjà planifiées). Décidé par : product owner d'agf-studio.
  - Raison : revue contradictoire de l'architecture logicielle du 2026-11-04 (inbox/revue-architecture-logicielle-2026-11-04.md, § 8) et revue de préparation à Kubernetes (rapport ARCH-02) ; le runtime échappe aujourd'hui aux règles de dépendance d'adr-012.
  - Décidé par : product owner d'agf-studio
- **d116** · 2026-11-05 · Socle : Spring Boot passe tout de suite au dernier correctif 3.5.x et nginx à une branche supportée, avec digests épinglés. Spring Boot 4 et Angular sont décidés à la revue d'adr-002 le 2026-11-15. Décidé par : product owner d'agf-studio.
  - Raison : revue contradictoire de l'architecture logicielle du 2026-11-04 (inbox/revue-architecture-logicielle-2026-11-04.md, § 8) et revue de préparation à Kubernetes (rapport ARCH-02) ; les versions du socle doivent rester supportées et reproductibles, les montées majeures attendent la revue d'adr-002.
  - Décidé par : product owner d'agf-studio
- **d117** · 2026-11-05 · Les deux refs d'une conversation sont `agf-studio/conv-{id}/approved` (les commits approuvés, rebasés et avancés dans `main` sur « OK ») et `agf-studio/conv-{id}/draft` (le travail non approuvé, poussé à chaque fin de tour, jamais fusionné), un dossier par conversation ; elles remplacent `agf-studio/conv-{id}-{slug}` et `agf-studio/wip/conv-{id}`. La règle de protection `agf-studio/*` est inchangée ; la clôture supprime `refs/heads/agf-studio/conv-{id}/*`. adr-030 porte la règle ; adr-028 reste en vigueur pour tout le reste ; la story qui renomme les refs met à jour le contrat `git-auxiliary` et les copies de contrat des features.
  - Raison : Les deux refs d'une conversation partagent un seul préfixe (liste, protection et nettoyage par un seul joker) ; aucun slug n'entre dans un nom de ref (un nom calculé une fois et jamais renommé, sans ambiguïté) ; les mots disent ce que chaque ref porte, et « wip » a été jugé trop vague. Une ref ne peut pas être à la fois une branche et un dossier : `agf-studio/conv-{id}` et `agf-studio/conv-{id}/…` ne coexistent pas, d'où `/approved`.
  - Alternatives écartées : Garder `agf-studio/conv-{id}-{slug}` et `agf-studio/wip/conv-{id}` (adr-024, adr-028, adr-030 après la proposition) : deux préfixes, un slug dans le nom, « wip » trop vague. Dossiers de type `agf-studio/conv/{id}` et `agf-studio/wip/conv-{id}` : les deux refs d'une conversation ne partagent pas de préfixe.
  - Décidé par : product owner d'agf-studio
- **d118** · 2026-11-05 · Passage de adr-030 au statut accepted confirmé : La règle est vérifiable par un relecteur ou un contrôle, pas un souhait, et les technologies qu'elle nomme ont une version vérifiée au moment de la rédaction. ; La revue du reviewer a eu lieu sur cette décision : l'angle de vérification et l'angle adversaire, avec le verdict donné en ligne.
  - Raison : confirmé par product-owner
  - Décidé par : product-owner
