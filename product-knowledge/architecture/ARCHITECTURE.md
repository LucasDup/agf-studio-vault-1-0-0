---
type: architecture
title: Architecture d'agf-studio
status: draft
template_version: 5
---

# Architecture d'agf-studio

## Paradigme

Architecture hexagonale (ports et adapters) en back end Spring Boot qui sert un front Angular : le domaine ne dépend d'aucun framework, les services d'application orchestrent, les adapters branchent le vault (scripts d'agf-method, fichiers, git) `[observé]` : `agf-studio-back` a déjà ses adapters de lecture du vault (`agf-studio-back:src/main/java/fr/bpifrance/agfstudio/infrastructure/out/vault/`), pas encore ceux de la plateforme (agents, MongoDB, espaces git).
Le produit est une plateforme : il garde l'état des espaces, des conversations et de l'usage dans MongoDB (`adr-038`), fait tourner le super agent de la méthode par le Copilot SDK, une session par conversation dans son propre conteneur (`adr-046`, `adr-056`) et n'écrit dans le vault que par les skills d'agf-method que cet agent exécute (`adr-042`) ; le vault reste la seule source des artefacts. Le même back end tourne sous un profil local, sans connexion, et un profil partagé (`adr-053`).
Les accès externes nouveaux passent par cinq ports : runtime d'agents, espace git, secrets, identité, mesure d'usage (`adr-037`).
Deux parties construites séparément (back end, front end) ne se rencontrent que par l'API HTTP du back end (voir « Contrats »).
Aucun test d'architecture ne garde les sens de dépendance dans `agf-studio-back` : ni ArchUnit ni test de paquet n'y existent `[observé]` (`agf-studio-back:pom.xml`, `agf-studio-back:src/test/java/`), alors qu'`adr-013` le demande (`architecture#q1`).

| Couche | Emplacement |
|---|---|
| Domaine : modèle, exceptions et ports (entrants, sortants) | `agf-studio-back:src/main/java/fr/bpifrance/agfstudio/domain/` |
| Services d'application (un cas d'usage par service) | `agf-studio-back:src/main/java/fr/bpifrance/agfstudio/application/` |
| Adapters entrants (web) | `agf-studio-back:src/main/java/fr/bpifrance/agfstudio/infrastructure/in/web/` |
| Adapters sortants (scripts du vault, git, fichiers) | `agf-studio-back:src/main/java/fr/bpifrance/agfstudio/infrastructure/out/vault/` |
| Configuration Spring | `agf-studio-back:src/main/java/fr/bpifrance/agfstudio/infrastructure/config/` |
| Interface web (Angular) | `agf-studio-front:src/app/` (aujourd'hui `artifacts/` : composants, services et modèles de la lecture des artefacts, et `app.routes.ts`) |

La couche externe du back end s'appelle `infrastructure` (`infrastructure/in`, `infrastructure/out`) dans `agf-studio-back`, comme la contrainte `ck:2-architecture#2-1-architecture-hexagonale-java@4853a77` la nomme ; les anciens `adapter/in` et `adapter/out` de bmad-ihm ne sont pas repris.

```mermaid
flowchart LR
  entrants["adapter/in (web)"] --> app["application"]
  app --> dom["domain"]
  sortants["adapter/out (vault, git)"] --> dom
  dom -.->|"interdit"| fw["Spring, JPA, servlet"]
  front["front Angular"] -->|"API HTTP"| entrants
```

## Standards hérités

Contraintes d'entreprise lues le 2026-10-20 par `agf-company-knowledge`, épinglées par version.

| Standard | Version | S'applique à | Suivi par |
|---|---|---|---|
| `ck:2-architecture#2-1-architecture-hexagonale-java` | `4853a77` | Paradigme du back end (l'application ne dépend que du domaine, tout accès externe passe par un port) | Paradigme et `adr-013`, suivi en partie (`architecture#q1`) |
| `ck:2-architecture#2-3-conception-d-api-rest` | `a02aa42` | Conventions de l'API HTTP (noms, enveloppe `data`, erreurs, pagination, OpenAPI) | Conventions, `[hypothèse]` ; identifiant dans les URI non suivi (`architecture#q19`) |
| `ck:3-developpement-backend-java#3-1-stack-technique` | `636d758` | Versions du back end (Java 25, Spring Boot 4.x) | non suivi : exception `adr-032` (Java 21, Spring Boot 3.5) |
| `ck:6-developpement-frontend-angular` | `7599d1c` | Version d'Angular (19.x) et design system de l'entreprise | non suivi : exception `adr-032` (Angular 20) ; design system : exception du PRD `prd#d6`, `adr-025` |
| `ck:7-securite#7-5-securite-frontend-typescript` | `43cd2ce` | Rendu d'un corps markdown sans HTML actif (`req-018#ac4`) | `[hypothèse]` : assainissement par le front (`EXPERIENCE.md`), à fixer dans le fichier OpenAPI (`adr-036`) |
| `ck:7-securite#7-6-oidc-oauth2` | `6630f5f` | Authentification par Authorization Code avec PKCE, dès qu'il y a un OIDC | `adr-041` ; conformité de la connexion GitHub OAuth à prouver, ou dérogation (`architecture#q31`) |
| `ck:4-bases-de-donnees-offre-de-service` | `3988ff9` | Choix et provisionnement d'une base validés par l'équipe ABD, TLS, pas de compte d'administration | `adr-038` ; accord d'ABD à obtenir (`architecture#q29`) |
| `ck:7-securite#7-1-architecture-reseau/principe-du-moindre-privilege` | `49c6674` | Chaque composant n'a que les droits nécessaires | `adr-046` (un conteneur par session d'agent), `adr-047`, `adr-048` (jeton du code en lecture seule) |
| `ck:7-securite#7-3-chiffrement-des-donnees-en-base/approche-recommandee-chiffrement-cote-client-cse` | `3ef49c0` | Chiffrement des données côté application avant la base | `adr-052` (jetons), `adr-051` (conversations) ; durée de conservation : `prd#q22` |
| `ck:7-securite#7-4-securite-backend-java/gestion-des-secrets` | `9a26e31` | Secrets jamais commités, par variable d'environnement ou Vault | `adr-052` (clés versionnées par variable d'environnement, jamais dans un conteneur de session) |
| `ck:7-securite#7-2-cryptographie/chiffrement-symetrique-aes-gcm-256-obligatoire` | `1fa9067` | Chiffrement authentifié seul, AES-256-GCM recommandé | `adr-052` |
| `ck:7-securite#7-7-journalisation-securite/ce-qu-il-ne-faut-jamais-journaliser` | `32371ae` | Aucun jeton ni secret dans les journaux | `adr-051`, `adr-052` |
| `ck:7-securite#7-4-securite-backend-java/securite-http-en-tetes-obligatoires` | `265a822` | En-têtes HTTP de sécurité obligatoires | Conventions |

`adr-037` cite la sous-section des règles non négociables de l'hexagonal (`ck:2-architecture#2-1-architecture-hexagonale-java/regles-non-negociables@336af2a`), partie de la section épinglée ci-dessus.

## Conventions

| Sujet | Convention |
|---|---|
| Nommage (entités, fichiers, interfaces, événements) | Ports en `...Port` sous `domain/port/inbound` et `domain/port/outbound`, adapters en `...Adapter` `[ADOPTÉ]` (`agf-studio-back:src/main/java/fr/bpifrance/agfstudio/domain/port/`, `agf-studio-back:src/main/java/fr/bpifrance/agfstudio/infrastructure/out/vault/`) ; un cas d'usage entrant s'appelle `...UseCase` et son service `...Service` `[ADOPTÉ]` (`agf-studio-back:src/main/java/fr/bpifrance/agfstudio/application/`). Un artefact s'adresse par son ID (`req-014`), un document vivant par son nom de type (`prd`, `architecture`, `design`, `experience`, `product-glossary`) `[hypothèse]` (`adr-035`, `adr-043`, `architecture#q19`). Une branche de conversation s'appelle `agf-studio/conv-<id>` (`adr-048`) ; un espace se désigne par son trigramme (`adr-050`). La clé `{vault}` est le nom que la configuration donne au dossier de chaque vault, unique dans la configuration. |
| Données et formats (identifiants, dates, erreurs, enveloppes) | Erreurs HTTP en `application/problem+json` avec `code` et `reference` `[ADOPTÉ]` (`agf-studio-back:src/main/java/fr/bpifrance/agfstudio/infrastructure/in/web/ApiExceptionHandler.java`). Préfixe `/api/v1`, ressources au pluriel en minuscules, réponse `{ "data": … }` `[ADOPTÉ]` (`agf-studio-back:src/main/java/fr/bpifrance/agfstudio/infrastructure/in/web/DataResponse.java`, `agf-studio-back:src/main/java/fr/bpifrance/agfstudio/infrastructure/in/web/VaultListController.java`), d'après `ck:2-architecture#2-3-conception-d-api-rest@a02aa42` ; les formes sont celles du fichier OpenAPI (`adr-058`). La date d'une entrée reste `AAAA-MM-JJ` comme la méthode l'écrit ; celle de git garde le fuseau que git enregistre ; le format affiché est une question du design (`experience#q20`). |
| État et transverse (mutation, erreurs, journalisation, configuration, authentification) | Le vault ne change que par les skills d'agf-method exécutés par les agents, puis par les commits et la fusion du back end sur « OK », après `check.py` (`adr-042`, `adr-048`, `adr-049`) ; l'état de la plateforme ne change que dans ses trois agrégats MongoDB, chacun avec un seul écrivain (`adr-038`, `adr-050`). Un script d'agf-method échoue ou dépasse son délai : l'API le dit pour la partie concernée, jamais les artefacts d'un autre vault (`req-028#ac5`, `adr-043`). Aucun secret dans la configuration commitée ; jetons GitLab et conversations chiffrés, jamais renvoyés ni journalisés (`adr-051`, `adr-052`) ; jeton GitHub en mémoire de session (`adr-041`). Toute réponse HTTP porte les en-têtes de sécurité obligatoires (CSP `default-src 'self'`, `nosniff`, `X-Frame-Options: DENY`, HSTS, `Cache-Control: no-store` pour les données sensibles) `[document]` (`ck:7-securite#7-4-securite-backend-java/securite-http-en-tetes-obligatoires@265a822`). |

## Contrats

Le contrat HTTP est le fichier OpenAPI `agf-studio-back:contracts/openapi.yaml`, chemin que le contrôle de contrat attend `[observé]` (`agf-studio-back:ci/contract`) ; il existe et décrit aujourd'hui les routes de lecture `listVaults`, `listArtifacts`, `getArtifact`, `getArtifactLinks`, `getArtifactHistory`, `getArtifactDiff` et `getVaultOverview` `[observé]` ; pour une route qu'il ne décrit pas encore, la source est le dossier `contracts/` de la feature qui la crée, un fichier par contrat, complet, et le schéma d'erreur `Problem` identique dans chacun (`adr-058`).
Une ligne par route, nommée court ; la route et les requirements qu'elle sert sont ci-dessous.

| Contrat | Type | Propriétaire | Emplacement |
|---|---|---|---|
| `vaults` | API | back end | `agf-studio-back:contracts/openapi.yaml` |
| `vault-overview` | API | back end | `agf-studio-back:contracts/openapi.yaml` |
| `artifact-list` | API | back end | `agf-studio-back:contracts/openapi.yaml` |
| `artifact` | API | back end | `agf-studio-back:contracts/openapi.yaml` |
| `artifact-links` | API | back end | `agf-studio-back:contracts/openapi.yaml` |
| `artifact-history` | API | back end | `agf-studio-back:contracts/openapi.yaml` |
| `artifact-diff` | API | back end | `agf-studio-back:contracts/openapi.yaml` |
| `vault-graph` | API | back end | `agf-studio-back:contracts/openapi.yaml` |
| `artifact-graph` | API | back end | `agf-studio-back:contracts/openapi.yaml` |
| `decision-log` | API | back end | `agf-studio-back:contracts/openapi.yaml` |
| `repositories` | API | back end | `agf-studio-back:contracts/openapi.yaml` |
| `refresh` | API | back end | `agf-studio-back:contracts/openapi.yaml` |
| `conversations` | API | back end | `agf-studio-back:contracts/openapi.yaml` |
| `conversation-stream` | API (SSE) | back end | `agf-studio-back:contracts/openapi.yaml` |
| `conversation-review` | API | back end | `agf-studio-back:contracts/openapi.yaml` |
| `space-setup` | API | back end | `agf-studio-back:contracts/openapi.yaml` |
| `space-progress` | API | back end | `agf-studio-back:contracts/openapi.yaml` |
| `runs` | API | back end | à écrire par la feature qui le porte (`adr-058`) |
| `session` | API | back end | `agf-studio-back:contracts/openapi.yaml` |
| `spaces` | API | back end | `agf-studio-back:contracts/openapi.yaml` |
| `space-gitlab-tokens` | API | back end | `agf-studio-back:contracts/openapi.yaml` |
| Sorties JSON de `links.py` et `resolve.py` | données | agf-method (le back end ne les écrit pas) | `agf-method/scripts/` du vault |

- `vaults` : `GET /api/v1/vaults`, les vaults configurés par leur clé ; un vault qui ne s'ouvre pas le dit sur `artifact-list` et `vault-overview`, en `404` (`req-028#ac3`) ou `422` (`req-028#ac4`). `repositories` : `GET …/vaults/{vault}/repositories`, nom, remote sans credential, branche et rôle du repository ; le rôle est le `kind` de l'artefact `repository` dont l'identifiant est le nom déclaré (`product-knowledge/architecture/repositories/<name>.md`), envoyé tel qu'il est écrit, `null` quand cet artefact manque, ne se lit pas ou n'a pas de `kind`, sans autre champ pour ces cas (`req-027`, `req-027#d2`, `architecture#d3`) ; aucun script d'agf-method ne renvoie ce champ, sa lecture est provisoire au sens d'`adr-018`. Écrit dans le dossier `contracts/` de `ftr-005` (`adr-058`).
- `artifact-list` : `GET …/vaults/{vault}/artifacts`, avec `?type=` et `?status=` ; clé, type, titre, statut, famille, fichier source (`req-015`, `req-019`, `req-030`). `vault-overview` : `GET …/vaults/{vault}/overview`, les comptes par type et par statut et les trois groupes de `req-030` (`[hypothèse]`, `experience#q17`).
- `artifact` : `GET …/artifacts/{key}`, frontmatter typé, corps markdown, statut, famille et fichier source (`req-016` à `req-019`). `artifact-links` : `…/links`, liens sortants et entrants (`req-020`, `req-021`).
- `artifact-graph` : `…/artifacts/{key}/graph`, et `vault-graph` : `GET …/vaults/{vault}/graph` ; nœuds (clé, type, statut, titre) et liens (source, cible, champ), nœud introuvable compris (`req-022`, `req-023`).
- `artifact-history` : `…/history`, des commits (identifiant, date, auteur, objet) ; `artifact-diff` : `…/diff?from=&to=` où `from` et `to` sont des identifiants de commit, `from` absent pour la version précédente ; un état (`changed`, `identical`, `first-version`), le changement de statut en deux pastilles et les segments du corps de genre `added`, `removed` ou `kept` avec leur texte : le front ne lit jamais le YAML (`req-024`, `req-025`, `adr-018`).
- Une route de lecture dont le script ou la lecture git échoue ou dépasse le délai répond `503` avec `Retry-After` et un code `<contrat>-unavailable`, sauf les liens, qui le disent par sens dans une réponse `200` (`req-028#ac5`, `ck:2-architecture#2-3-conception-d-api-rest@a02aa42`).
- `decision-log` : `GET …/vaults/{vault}/decisions`, des entrées (artefact d'origine, genre, ID, date, état ou raison, texte, rôle, décision remplacée ; `req-026`). `refresh` : `POST …/vaults/{vault}/refresh` (`architecture#q22`).
- `conversations` : `GET`, `POST …/spaces/{trigramme}/conversations`, `GET`, `PATCH …/conversations/{id}` (abandon et reprise, `ftr-002#d11`), `POST …/conversations/{id}/messages`, `POST …/conversations/{id}/interruptions` ; une conversation porte son espace, l'artefact de départ, son état et la fin de sa rétention (`req-048`, `req-051`, `req-053`). `conversation-stream` : `GET …/conversations/{id}/stream`, les événements de la session en `text/event-stream`, la cause d'un échec de session typée (`adr-055`, `req-056`). `conversation-review` : `GET …/conversations/{id}/review`, les changements proposés en segments par artefact touché, à une révision ; `POST …/conversations/{id}/merges`, « OK » sur la révision relue, asynchrone, puis `GET …/merges/{mergeId}`, qui dit ce qui bloque ; une résolution de conflit par l'agent demande un nouveau « OK » (`req-049`, `req-050`, `adr-049`, `ftr-002#d10`). Aucun verbe dans les chemins, `202` et `Location` pour un traitement asynchrone `[document]` (`ck:2-architecture#2-3-conception-d-api-rest@a02aa42`). Les contrats des espaces, de la connexion et des jetons restent à écrire (`architecture#q33`).
- `space-setup` : `GET`, `PATCH …/spaces/{trigramme}/setup`, l'état du setup de l'espace, commun à ses membres : les cinq étapes dans l'ordre (connexions, repositories liés, inbox, configuration, démarrage), chacune faite ou à faire, l'étape où il reprend et l'état `en-cours`, `sautee` ou `terminee` ; le saut, la reprise et la déclaration d'une étape faite passent par un `PATCH` idempotent (`req-046`). L'état vit dans l'agrégat espace, écrit par le seul service de l'espace `[hypothèse]` (`adr-038`, `adr-050`) ; connexions, repositories liés et démarrage se déduisent de leurs faits, inbox et configuration se déclarent `[hypothèse]` (`ftr-004#q3`). `space-progress` : `GET …/spaces/{trigramme}/progress`, les dix types de la connaissance produit dans l'ordre de la méthode, chacun fait ou à faire, et `complete` ; calculée à chaque lecture depuis la branche principale du vault (`adr-018`, `adr-027`), stockée nulle part, `503` plutôt que tout à faire quand le vault ne se lit pas `[hypothèse]` (`req-047`, `ftr-004#q6`). Écrits dans le dossier `contracts/` de `ftr-004` (`adr-058`).
- `runs` `[hypothèse]` (`adr-062`) : lancer un run de la factory pour une feature d'un espace (`POST` sur la ressource `runs` de l'espace), lire l'état d'un run (`GET` d'un run) et lister les runs d'un espace (`GET` de la collection) ; la demande porte l'espace, la feature, le profil et le budget, l'identité de l'utilisateur est celle de la session ; aucun détail de route avant la feature qui le porte, à écrire dans son dossier `contracts/` (`adr-058`, `architecture#q35`).
- `session` : `POST`, `GET`, `DELETE /api/v1/session`, la connexion sur le poste par un jeton GitHub fine-grained du compte, collé (`adr-064`, `adr-065`, `req-058`) ; quand la configuration l'active `[hypothèse]`, toute route sous `/api/v1/vaults` et `/api/v1/spaces` répond `401` (`session-required`) sans session et `403` (`space-forbidden`) hors de la liste de l'espace (`req-042`). `spaces` : `GET /api/v1/spaces`, les espaces du compte connecté (`req-042`, `prd#d41`). `space-gitlab-tokens` : `GET`, `PUT …/spaces/{trigramme}/gitlab-tokens`, l'état des deux jetons GitLab sans leur valeur et leur saisie (`req-043`, `req-045`, `req-033`).
- Le back end appelle `check.py` avant chaque fusion (`adr-049`) ; il n'appelle ni `entries.py verdict`, ni `catalogue.py` ni `vault_git.py`, qui ne servent pas la lecture ; `adr-018` reste.

## Pile technique

Versions lues dans les fichiers de build du code `[observé]` (`agf-studio-back:pom.xml`, `agf-studio-front:package.json`, `agf-studio-back:.agf/app.Dockerfile`, `agf-studio-front:.agf/app.Dockerfile`) ; le code en reste propriétaire. Retirés par `adr-027` : PostgreSQL 16, Flyway, Spring Vault 3.1.3, AWS SDK S3 2.25.33, Bouncy Castle 1.78.1, Resilience4j 2.3.0, Bucket4j 8.14.0, HashiCorp Vault, Terraform.

| Nom | Version |
|---|---|
| Java | 21 (exception `adr-032`) |
| Spring Boot | 3.5.3 (exception `adr-032`) |
| JGit | 6.10.1 `[observé]` (`agf-studio-back:pom.xml`) ; suivi des renommages : non vérifié |
| springdoc-openapi, swagger-parser (tests de contrat) | 2.8.9, 2.1.31 `[observé]` (`agf-studio-back:pom.xml`) |
| Bibliothèque de diff mot à mot | absente du code `[observé]` ; `io.github.java-diff-utils:java-diff-utils`, version à vérifier `[hypothèse]` |
| Caffeine | absente du code `[observé]` ; aucun cache n'existe encore |
| Copilot SDK Java | 1.0.25 (`com.github:copilot-sdk-java`) `[observé]` (`inbox/spike-spk-001/java/`, spike `spk-001`, 2026-10-21) ; disponibilité générale du SDK depuis le 2026-06-02 (Maven, Gradle) ; la documentation du SDK Java dit encore « Public Preview » `[document]` |
| Copilot CLI (image de session) | 1.0.102 `[observé]` (`inbox/spike-spk-001/container/Dockerfile`, `npm install -g @github/copilot@1.0.102`) ; la version 0.0.354 n'a ni mode serveur ni chargement des agents par `--add-dir`, elle est exclue ; à épingler dans l'image de session (`adr-046`) |
| Java du pilote du spike | 21 `[observé]` (`inbox/spike-spk-001/java/`), comme le back end |
| MongoDB, Spring Data MongoDB | versions à fixer avec l'équipe ABD et après la revue de Spring Boot (`adr-038`, `architecture#q29`, `architecture#q32`) |
| ArchUnit | absent du code `[observé]` (`architecture#q1`) |
| Maven (image de build) | wrapper du dépôt `[observé]` (`agf-studio-back:.mvn/wrapper/maven-wrapper.properties`) |
| Angular | 20.3 `[observé]` (exception `adr-032`) ; ni Angular CDK ni Angular Material ne sont dans `agf-studio-front:package.json`, le retrait d'`adr-025` est donc acquis pour le front actuel |
| TypeScript | 5.9 `[observé]` |
| marked (rendu du markdown) | 15.0 `[observé]` |
| Image d'exécution du back end, du front | `eclipse-temurin:21-jre`, `nginx:1.27-alpine` `[observé]` (`agf-studio-back:.agf/app.Dockerfile`, `agf-studio-front:.agf/app.Dockerfile`) ; la version de Node de l'image de build n'est pas fixée dans le code |
| Python, uv (hôte et image du back end) | Python 3 de la distribution de l'image, uv non épinglé `[observé]` (`agf-studio-back:.agf/app.Dockerfile`) ; `adr-033` vise 3.12 et 0.13 `[hypothèse]`, à épingler ; les scripts exigent Python 3.11 ou plus (`agf-method/scripts/links.py`) |

Le SDK Java peut soit lancer le CLI lui-même (connexion stdio, `setCliPath`), seul cas exercé par le spike, soit se connecter à un CLI lancé en serveur dans un autre conteneur (`setCliUrl(host:port)`), cas que `adr-046` exige (le SDK dans le pod du back end, le CLI dans le conteneur de session) : l'API existe `[observé]` mais n'a pas été exercée, et la story traceur `sty-020` doit l'exercer en premier.

La bibliothèque de graphe est une question datée (`architecture#q21`).

## Structure et déploiement

```mermaid
flowchart TB
  nav["Navigateur"] --> web["Front Angular (CloudFront)"]
  nav -->|"OAuth, SSO de l'entreprise"| gh["GitHub (comptes gérés)"]
  web -->|"/api"| be["Back end Spring Boot (EKS, un exemplaire au MVP)"]
  be -->|"Copilot SDK Java"| sess["Conteneur de session : Copilot CLI, jeton GitHub de l'utilisateur"]
  sess -->|"skills d'agf-method"| wt["Worktree de la conversation (seul volume monté)"]
  be -->|"uv run, processus bornés"| scripts["Scripts d'agf-method"]
  be --> mongo[("MongoDB : espaces, conversations chiffrées, usage")]
  be --- vol[("Volume EBS du back end : clones par espace, simple cache")]
  be -->|"commit, push, fusion ; jeton du vault en écriture, du code en lecture"| gl["GitLab"]
```

Le même conteneur de back end tourne en local et sur EKS (`adr-043`) ; chaque session d'agent a son propre conteneur, sans clé ni jeton GitLab (`adr-046`) ; au MVP, un seul trigramme sur le serveur (`adr-047`).
L'image d'exécution du back end est `eclipse-temurin:21-jre` avec Python 3 (paquet de la distribution), `git` et `uv` installé par pip sans version épinglée `[observé]` (`agf-studio-back:.agf/app.Dockerfile`) : elle sert `adr-018` ; `adr-046` demande en plus une image de session avec Copilot CLI, Python et `uv`, qui n'existe pas encore.
Les pratiques EKS et CloudFront de l'entreprise sont à obtenir (`architecture#q28`) ; un déploiement partagé attend la revue de l'exception `adr-032`.

## Carte capabilities → architecture

Les capabilities `retired` (validation, demandes de modification, journal, audit, données personnelles) ne sont pas reprises ici.
Un emplacement lu dans le code est `[observé]` ; un emplacement à créer est `[hypothèse]` et dit « à créer ».

| Capability ou zone | Vit dans | Régie par |
|---|---|---|
| `cap-acces` | à créer : un adapter d'IdentityPort sous `agf-studio-back:src/main/java/fr/bpifrance/agfstudio/infrastructure/` ; aucune connexion n'existe `[observé]` | `adr-041`, `adr-043`, `adr-053` |
| `cap-administration` | à créer : l'agrégat espace sous `agf-studio-back:src/main/java/fr/bpifrance/agfstudio/application/` ; aujourd'hui le catalogue des vaults configurés `[observé]` (`agf-studio-back:src/main/java/fr/bpifrance/agfstudio/infrastructure/out/vault/ConfiguredVaultCatalogAdapter.java`) | `adr-038`, `adr-050`, `adr-052`, `adr-048`, `adr-047`, `adr-018` |
| `cap-consultation` (liste, page, aperçu) | `agf-studio-back:src/main/java/fr/bpifrance/agfstudio/application/` (`ListArtifactsService`, `GetArtifactService`, `GetVaultOverviewService`) `[observé]` et `agf-studio-front:src/app/artifacts/` | `adr-018`, `adr-035`, `adr-025`, `adr-058` |
| `cap-navigation` | `agf-studio-back:src/main/java/fr/bpifrance/agfstudio/application/GetArtifactLinksService.java` `[observé]` ; le graphe est à créer | `adr-018`, `adr-031`, `adr-025` |
| `cap-historique` | `agf-studio-back:src/main/java/fr/bpifrance/agfstudio/infrastructure/out/vault/JGitArtifactHistoryAdapter.java` `[observé]` ; le diff est à créer | `adr-060`, `adr-034` |
| `cap-super-agent` | à créer : un adapter d'AgentRuntimePort et de SpaceRepositoryGitPort (agrégat conversation) | `adr-046`, `adr-042`, `adr-048`, `adr-049`, `adr-051`, `adr-053`, `adr-055`, `adr-056`, `adr-057`, `adr-059` |
| `cap-mesure-usage` | à créer : un adapter d'UsageEventPort et la collection des journaux de session | `adr-038`, `adr-050`, `adr-051`, `adr-054` |
| `cap-nfr` | transverse | conventions, `adr-013`, `adr-032`, `adr-037`, `adr-043` |

## Écarts

| adr | Composant | Plan de mise en conformité |
|---|---|---|
| `adr-002` | Aucun connu ; la lecture du hash précédent sans verrou reste à vérifier (architecture#q11). | |
| `adr-003` | EventLogWriter : l'échec de la copie WORM est journalisé sans interrompre la requête (architecture#q4). | |
| `adr-006` | Garde incomplète : ChangeProposalGitWriteScopeRestrictionTest cherche la chaîne infrastructure.git, qui ne désigne aucun paquet du code (les adapters sont sous adapter/out/git), donc un import d'adapter Git dans application/change ne le ferait pas échouer (architecture#q1). | |
| `adr-010` | Cookie de session en SameSite Lax et sans préfixe __Host-, délais d'inactivité et absolu non configurés, alors que le planning prévoit SameSite Strict, 30 minutes et 8 heures (architecture#q5). | |
| `adr-011` | Écart de contrat : la route est /api/v1/webhooks/{provider}/{projectId} dans le code et /api/v1/webhooks/{provider} dans le planning ; le code fait foi. | |
| `adr-013` | Seule la règle du domaine est testée ; les autres sens de dépendance ne le sont pas (architecture#q1). | |
| `adr-014` | Le code hérité garde ses dépendances et ses migrations tant que le retrait n'est pas fait (bmad-ihm:backend/pom.xml, bmad-ihm:db/migration/) ; retrait par étapes, une feature par lot. | |
| `adr-015` | Le code de signature existe encore dans bmad-ihm:backend/src/main/java/tech/bank/bmadihm/infrastructure/crypto/ ; il est retiré avec les dépendances (adr-014). | |
| `adr-016` | bmad-ihm:backend/src/main/java/tech/bank/bmadihm/adapter/out/worm/ existe encore ; retiré avec les dépendances (adr-014). | |
| `adr-017` | bmad-ihm:backend/src/main/java/tech/bank/bmadihm/application/artifact/ApprovalService.java existe encore ; retiré avec la chaîne de preuve. | |
| `adr-018` | Rien n'existe encore : le code hérité indexe par JGit et SQL (bmad-ihm:backend/src/main/java/tech/bank/bmadihm/application/indexing/ArtifactIndexingService.java). | |
| `adr-019` | bmad-ihm:backend/src/main/java/tech/bank/bmadihm/adapter/out/git/GitCloneAdapter.java clone en profondeur 1 et refuse un dossier local ; à retravailler. | |
| `adr-023` | bmad-ihm:backend/src/main/java/tech/bank/bmadihm/adapter/in/web/webhook/GitWebhookController.java existe encore ; retiré avec adr-014. | |
| `adr-024` | bmad-ihm:backend/src/main/java/tech/bank/bmadihm/adapter/in/web/auth/SecurityConfig.java existe encore ; retiré avec adr-014. | |
| `adr-025` | bmad-ihm:frontend/src/styles/tokens/ porte les noms Material 3, bmad-ihm:frontend/public/fonts/ n'a ni Bricolage Grotesque ni Hanken Grotesk ; mise en conformité par écran. | |
| `adr-026` | Le fichier n'existe pas ; il s'écrit avant la première route. | |
| `adr-027` | Le code hérité garde ses dépendances jusqu'au retrait (bmad-ihm:backend/pom.xml) ; aucun cache n'existe encore. | |
| `adr-028` | bmad-ihm:backend/src/main/java/tech/bank/bmadihm/application/artifact/RejectionService.java existe encore ; retiré avec la chaîne de preuve. | |
| `adr-029` | bmad-ihm:backend/src/main/java/tech/bank/bmadihm/application/change/ChangeProposalService.java existe encore ; retiré avec la chaîne de preuve. | |
| `adr-030` | bmad-ihm:backend/src/test/java/tech/bank/bmadihm/architecture/GitWriteScopeRestrictionTest.java garde encore l'écriture d'un commentaire de commit ; à resserrer. | |
| `adr-033` | bmad-ihm:backend/src/main/resources/application.yml ne fixe que server.port, donc le back end écoute sur toutes les interfaces ; aucune validation d'ID ni de pool n'existe encore. | |
| `adr-036` | bmad-ihm:contracts/openapi.yaml n'existe pas ; la première story de la première feature qui crée une route le crée à partir des fichiers de contracts/ de cette feature. | |
| `adr-037` | Aucun de ces ports n'existe encore dans bmad-ihm. | |
| `adr-038` | bmad-ihm n'a aucune dépendance MongoDB ; l'accord d'ABD n'est pas obtenu. | |
| `adr-039` | Aucun adapter du Copilot SDK dans bmad-ihm. | |
| `adr-040` | Aucun SecretCipherPort dans bmad-ihm. | |
| `adr-041` | bmad-ihm n'a pas de connexion GitHub. | |
| `adr-043` | bmad-ihm n'a ni image de conteneur pour EKS ni volume persistant prévu. | |
| `adr-044` | bmad-ihm lit git en lecture seule par JGit (adr-019) et n'écrit rien. | |
| `adr-045` | Aucun pod d'agents par espace n'est prévu dans bmad-ihm. | |
| `adr-046` | Aucun adapter du Copilot SDK ni conteneur de session dans bmad-ihm. | |
| `adr-048` | bmad-ihm lit git en lecture seule par JGit (adr-019) et n'écrit rien. | |
| `adr-052` | Aucun SecretCipherPort dans bmad-ihm. | |
| `adr-053` | bmad-ihm n'a ni profil ni configuration d'espace. | |
| `adr-054` | Aucun conteneur de session ni collection MongoDB dans bmad-ihm. | |
| `adr-055` | bmad-ihm n'a aucune route en flux. | |
| `adr-056` | Aucune configuration custom/ du super agent dans le vault. | |
| `adr-058` | agf-studio-back:contracts/openapi.yaml n'existe pas ; sty-001 de ftr-003 le crée à partir des fichiers de contracts/ de la feature. | |
| `adr-060` | Aucun adapter de diff dans agf-studio-back : seul l'historique est lu (agf-studio-back:src/main/java/fr/bpifrance/agfstudio/infrastructure/out/vault/JGitArtifactHistoryAdapter.java) ; la route de diff est au contrat sans controller. | |

## Reporté

- Plusieurs niveaux d'accès dans un espace : un seul droit au MVP (`prd#d29`) ; à décider après le MVP.
- La délégation GitLab par utilisateur : à décider quand l'outil s'ouvre au-delà du premier cercle (`prd#d30`).
- La réutilisation du runtime d'agf-orchestrator : à la revue d'`adr-057`, quand l'orchestrateur aura séparé son runtime de ses workflows.
- HashiCorp Vault pour les clés : à décider si la sécurité le demande (`adr-052`).
- Plusieurs exemplaires du back end : un seul au MVP, le volume EBS ne s'attachant qu'à un nœud et une zone ; un volume partagé (EFS) le permettrait (`adr-047`).
- La recherche à grande échelle : la liste se filtre dans le back end (`?type=`, `?status=`) ; à décider au-delà de quelques milliers d'artefacts `[hypothèse]`.
- La supervision, les traces et les logs : à décider avec le déploiement partagé.

## Questions ouvertes

- **q1** · 2026-10-20 · open · Le test d'architecture doit-il garder plus que la règle du domaine, et quels noms de paquets garder ? Aujourd'hui le seul test de dépendance ne garde que le domaine (bmad-ihm:backend/src/test/java/tech/bank/bmadihm/architecture/HexagonalArchitectureTest.java), des services d'application importent des classes d'adapter, et le planning et la contrainte ck:2-architecture#2-1-architecture-hexagonale-java@4853a77 nomment la couche externe infrastructure là où le code a adapter/in et adapter/out. La question du JDBC direct tombe avec la base (adr-014).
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
- **q22** · 2026-10-20 · open · L'action « actualiser » existe-t-elle dans l'expérience, ou faut-il retirer la route refresh ? adr-027 la garde comme recalcul forcé du cache, mais EXPERIENCE.md ne la décrit pas et aucun requirement ne la demande.
  - Posée par : exécution headless
  - Responsable : UX Designer
  - Bloquante : non
  - À revoir le : 2026-11-15
- **q26** · 2026-10-20 · open · Comment agf-studio lit-il l'appartenance d'un utilisateur au groupe de l'annuaire d'un trigramme (prd#d26), alors que la connexion passe par GitHub (prd#d24) ? Piste [hypothèse] : avec les comptes GitHub gérés, les groupes du fournisseur d'identité peuvent être reliés à des équipes GitHub, qu'agf-studio lirait avec le jeton de l'utilisateur ; sinon, un accès en lecture à l'annuaire de l'entreprise. À vérifier avec l'équipe qui administre l'entreprise GitHub et l'annuaire.
  - Posée par : product owner d'agf-studio
  - Responsable : Architect
  - Bloquante : non
  - À revoir le : 2026-11-20
- **q27** · 2026-10-20 · open · Comment tenir la fusion par le bot (prd#d30) : le jeton de projet GitLab du vault a-t-il le droit de fusionner dans la branche principale malgré sa protection, et avec quel rôle ; comment l'agent résout-il un conflit sur un artefact sans casser son frontmatter ni ses entrées (check.py après résolution) ; et comment deux conversations qui finissent en même temps sont-elles fusionnées l'une après l'autre ?
  - Posée par : product owner d'agf-studio
  - Responsable : Architect
  - Bloquante : non
  - À revoir le : 2026-11-20
- **q28** · 2026-10-20 · open · Quelles sont les pratiques de l'entreprise pour EKS, Kubernetes et CloudFront (compte AWS, réseau, ingress, volumes persistants, images autorisées, sortie vers GitHub et GitLab) ? Elles sont non documentées dans les contraintes d'entreprise : à demander à l'équipe qui gère AWS avant le déploiement partagé (adr-043, prd#q15).
  - Posée par : Architect
  - Responsable : Architect
  - Bloquante : non
  - À revoir le : 2026-11-20
- **q29** · 2026-10-20 · open · L'équipe ABD valide-t-elle MongoDB pour agf-studio (conteneur en local, MongoDB Atlas sur AWS, adr-038) ? La contrainte ck:4-bases-de-donnees-offre-de-service@3988ff9 impose de la contacter avant tout choix ou provisionnement.
  - Posée par : Architect
  - Responsable : product owner d'agf-studio
  - Bloquante : non
  - À revoir le : 2026-11-20
- **q31** · 2026-10-20 · open · La connexion par GitHub OAuth (adr-041) respecte-t-elle ck:7-securite#7-6-oidc-oauth2@6630f5f (Authorization Code avec PKCE, validation d'un jeton OIDC signé, durées de vie de la doctrine) ? GitHub OAuth n'est pas un fournisseur OIDC : si la conformité ne se prouve pas, il faut demander une dérogation à la sécurité de l'entreprise, enregistrée en décision de type exception, avant tout déploiement partagé.
  - Posée par : Architect
  - Responsable : product owner d'agf-studio
  - Bloquante : non
  - À revoir le : 2026-11-20
- **q32** · 2026-10-20 · open · Spring Boot 3.5 n'est plus maintenu en open source depuis le 2026-06-30 (3.5.16, dernière version) [document] (spring.io, 2026-06-25) : la revue de l'exception adr-032 du 2026-11-15 passe-t-elle à Spring Boot 4, et donc à la version de Spring Data MongoDB qui va avec (adr-038), avant la première story ?
  - Posée par : Architect
  - Responsable : Architect
  - Bloquante : non
  - À revoir le : 2026-11-15
- **q33** · 2026-10-20 · open · Quels contrats de l'API la plateforme ajoute-t-elle (espaces et leur setup, jetons, repositories liés, connexion, conversations et relecture « OK », progression, usage, runs de la factory), et quelle feature les écrit dans son dossier contracts/ (adr-036) ? La section Contrats ne liste encore que les routes de lecture du vault, celles des conversations et le contrat `runs` à écrire (adr-062).
  - Posée par : Architect
  - Responsable : Architect
  - Bloquante : non
  - À revoir le : 2026-11-20
- **q35** · 2026-10-21 · open · Comment le back end d'agf-studio atteint-il l'orchestrateur pour lancer un run et en lire l'état (adr-061) ? Aujourd'hui un run se lance par la commande `agf-run` sur Temporal et ses événements sont écrits dans des fichiers du dossier de run [document] (~/dev/agentic-factory/repositories/agf-orchestrator/README.md, sections « Run a product queue » et « A run ») ; aucune API n'existe. Pistes [hypothèse] : la commande et la lecture des dossiers de run sur le poste (profil local), puis une API de l'orchestrateur ou un appel du client Temporal depuis le réseau du back end sur EKS (réseau, authentification et identité de l'utilisateur demandeur à fixer, architecture#q28).
  - Posée par : exécution headless
  - Responsable : Architect
  - Bloquante : non
  - À revoir le : 2026-11-20
- **q36** · 2026-10-21 · open · Le runtime des conversations (adr-046, adr-057) et le lanceur de la factory partagent-ils une même image de conteneur et un même profil de harnais ? Les deux font tourner un Copilot CLI dans un conteneur avec les skills d'agf-method ; l'orchestrateur construit une image de base et un harnais par recette, avec des profils d'identifiants nommés (copilot-subscription, etc.) [document] (~/dev/agentic-factory/repositories/agf-orchestrator/README.md, sections « Environment » et « The harness contract »), alors qu'agf-studio prévoit sa propre image de session qui n'existe pas encore (adr-046). Les partager réduirait la duplication d'adr-057 mais lie le calendrier d'agf-studio à celui de l'orchestrateur ; à trancher avant d'écrire l'image de session.
  - Posée par : exécution headless
  - Responsable : Architect
  - Bloquante : non
  - À revoir le : 2026-11-20
- **q37** · 2026-10-22 · open · adr-065 étend à la connexion éteinte deux règles que les stories de ftr-002 ne citent pas : le jeton Copilot passe au conteneur de session par son entrée standard, et le diff est contrôlé contre les secrets avant chaque commit ; ftr-002 cite encore adr-053. Faut-il mettre à jour sty-020, sty-022 et sty-024 (citations et critères) avant leur construction, ou livrer ces deux règles dans ftr-007 seulement ?
  - Posée par : Architect (agf-architecture, séance du product owner d'agf-studio)
  - Responsable : Architect
  - Bloquante : non
- **q38** · 2026-10-22 · open · Comment l'écran des repositories liés (sc-009) montre-t-il un `kind` que le contrat repositories envoie tel qu'il est écrit, en particulier la valeur machine `acceptance` d'agf-studio-acceptance ? [hypothèse] : le back end ne traduit pas le kind, l'experience dit le libellé affiché (par exemple « tests d'acceptation »), sans changer le contrat.
  - Posée par : exécution headless
  - Responsable : UX Designer
  - Bloquante : non

## Décisions

- **d3** · 2026-10-21 · Les trois repositories d'agf-studio gardent le rôle (`kind`) que la migration a lu : agf-studio-back est « back end », agf-studio-front est « front end », agf-studio-acceptance est `acceptance`. Les trois commentaires [hypothèse] de la migration sont retirés.
  - Raison : `kind` est du texte libre, et `acceptance` est la seule valeur que les scripts lisent : la migration l'a tirée du nom du repository agf-studio-acceptance, qui est bien le repository des tests d'acceptation `[observé]` (nom et contenu du fichier du repository). « back end » et « front end » reprennent le rôle déjà écrit dans l'architecture `[observé]`. Confirmation par le coordinateur, délégué du product owner.
  - Décidé par : coordinateur (délégation du product owner, 2026-10-21)
- **d7** · 2026-10-22 · Porte du relecteur sur adr-064 et adr-065 : acceptées après corrections. Trois revues en contexte neuf (vérification et adversariale) ; la première a refusé adr-064 (contradiction avec adr-053, jeton Copilot), la deuxième a refusé un jeton unique de l'organisation, la troisième a demandé le canal par l'entrée standard, le cycle de vie des conteneurs, le trigramme démo imposé, un trigramme par clone, « OK » refusé sans jeton du vault et le contrôle des secrets ; toutes les corrections sont faites (ftr-007#d5, ftr-007#d6).
  - Raison : Les règles sont vérifiables par un relecteur ; les faits GitHub viennent de la documentation de GitHub ; l'effet sur ftr-002 est la question architecture#q37.
  - Décidé par : Architect (agf-architecture, séance du product owner d'agf-studio)
- **d8** · 2026-10-22 · Passage de adr-065 au statut accepted confirmé : La règle est vérifiable par un relecteur ou un contrôle, pas un souhait, et les technologies qu'elle nomme ont une version vérifiée au moment de la rédaction. ; La revue du reviewer a eu lieu sur cette décision : l'angle de vérification et l'angle adversaire, avec le verdict donné en ligne.
  - Raison : confirmé par product owner d'agf-studio
  - Décidé par : product owner d'agf-studio
- **d9** · 2026-10-22 · Passage de adr-064 au statut accepted confirmé : La règle est vérifiable par un relecteur ou un contrôle, pas un souhait, et les technologies qu'elle nomme ont une version vérifiée au moment de la rédaction. ; La revue du reviewer a eu lieu sur cette décision : l'angle de vérification et l'angle adversaire, avec le verdict donné en ligne.
  - Raison : confirmé par product owner d'agf-studio
  - Décidé par : product owner d'agf-studio
