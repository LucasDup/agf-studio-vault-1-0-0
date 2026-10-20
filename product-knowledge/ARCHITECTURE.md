---
type: architecture
title: Architecture de BMAD-IHM
status: draft
template_version: 4
---

# Architecture de BMAD-IHM

## Paradigme

Architecture hexagonale (ports et adapters) en BFF Spring Boot : le domaine ne dépend d'aucun framework, les services d'application orchestrent, les adapters branchent le monde extérieur (dépôts Git, annuaire, secrets, stockage WORM) `[observé]`.
Deux parties construites séparément (back end, front end) ne se rencontrent que par l'API HTTP du BFF.
Seule la règle « le domaine n'importe ni Spring, ni JPA, ni servlet » est vérifiée par un test d'architecture ; les autres sens de dépendance ne le sont pas (`bmad-ihm:backend/src/test/java/tech/bank/bmadihm/architecture/HexagonalArchitectureTest.java`).

| Couche | Emplacement |
|---|---|
| Domaine et ports (entrants, sortants) | `bmad-ihm:backend/src/main/java/tech/bank/bmadihm/domain/` |
| Services d'application | `bmad-ihm:backend/src/main/java/tech/bank/bmadihm/application/` |
| Adapters entrants (web, planification) | `bmad-ihm:backend/src/main/java/tech/bank/bmadihm/adapter/in/` |
| Adapters sortants (Git, secrets, WORM, identité, persistance) | `bmad-ihm:backend/src/main/java/tech/bank/bmadihm/adapter/out/` |
| Cryptographie du journal (chaîne de hash, signature) | `bmad-ihm:backend/src/main/java/tech/bank/bmadihm/infrastructure/crypto/` |
| Interface web (Angular) | `bmad-ihm:frontend/src/app/` |
| Schéma de la base (Flyway) | `bmad-ihm:db/migration/` |

Le document de planification de 2026-05-10 prévoyait les couches `infrastructure/` et `presentation/` ; le code a `adapter/in` et `adapter/out`, et garde `infrastructure/` pour la seule cryptographie `[observé]`.

## Standards hérités

Contraintes d'entreprise lues le 2026-10-20 par `agf-company-knowledge`, épinglées par version.

| Standard | Version | S'applique à | Suivi par |
|---|---|---|---|
| `ck:2-architecture#2-1-architecture-hexagonale-java` | `4853a77` | Paradigme du back end (l'application ne dépend que du domaine, tout accès externe passe par un port) | Paradigme, suivi en partie : les services d'application accèdent à la base en JDBC et importent un adapter (`architecture#q1`) |
| `ck:2-architecture#2-3-conception-d-api-rest` | `a02aa42` | Conventions de l'API HTTP (enveloppe `data`, format d'erreur, pagination) | non évalué (`architecture#q6`) |
| `ck:4-bases-de-donnees-offre-de-service#catalogue-des-technologies-disponibles` | `b2a2840` | Choix de la base de données | Pile technique (PostgreSQL) ; la validation par l'équipe responsable des bases n'est pas documentée : non vérifié (`architecture#q3`) |
| `ck:7-securite#7-2-cryptographie` | `6e987c9` | Signature du journal (ECDSA P-384) et hachage (SHA-256) | `adr-002` |
| `ck:7-securite#7-6-oidc-oauth2` | `6630f5f` | Authentification par Authorization Code avec PKCE | `adr-010` |

## Décisions

```mermaid
flowchart LR
  entrants["adapter/in"] --> app["application"]
  app --> dom["domain"]
  sortants["adapter/out"] --> dom
  crypto["infrastructure/crypto"] --> dom
  dom -.->|"interdit"| fw["Spring, JPA, servlet"]
```

### adr-001 · Le produit est un BFF mince : le journal d'approbations signé fait foi, Git reste la source des artefacts

- **Type :** decision
- **Porte sur :** all
- **Empêche :** Un état de gouvernance (approbation, rejet) porté par le dépôt Git ou par une table modifiable, qui ferait diverger la décision de sa preuve.
- **Règle :** Toute décision de gouvernance est une entrée du journal d'approbations (table event_log) écrite par le seul EventLogWriter ; la projection artifact_index n'est qu'un cache de lecture et ne décide jamais ; aucun autre composant n'insère dans event_log.
- **Pourquoi :** Choix du 2026-05-10 [document] (bmad-ihm:_bmad-output/planning-artifacts/architecture.md, Architecture Decision A, option 4). Écartés : un back lourd avec base métier riche (périmètre trop large pour un développeur seul), un BFF sans base (le journal ne survivrait pas à la suppression du dépôt, scénario d'acceptation réglementaire en échec), Git ou GitLab seuls (l'auditeur n'a pas de compte Git, concentration DORA article 28). Conséquence : schéma métier réduit à 5+1 entités. [observé] EventLogWriter est le seul INSERT dans event_log (bmad-ihm:backend/src/main/java/tech/bank/bmadihm/application/eventlog/EventLogWriter.java) et artifact_index est décrit comme projection reconstructible (bmad-ihm:db/migration/V000000000012__create_event_log.sql).
- **Depuis :** 2026-10-20
- **Décidé par :** exécution headless
- **Remplace :** aucune
- **Pas encore respectée par :** aucun

### adr-002 · Le journal est chaîné par hash SHA-256 et signé en ECDSA P-384 par Vault Transit

- **Type :** decision
- **Porte sur :** cap-journal-preuve, cap-audit
- **Empêche :** Un journal dont l'intégrité ne se vérifie qu'avec le produit, ou une clé de signature présente dans l'application.
- **Règle :** Chaque entrée de event_log porte prev_hash, entry_hash (SHA-256 du hash du payload, du hash précédent, de l'horodatage UTC, de la source, du type et du projet) et une signature ECDSA P-384 calculée par Vault Transit ; la clé privée ne quitte jamais Vault, la clé publique voyage avec l'export forensique ; le journal est en ajout seul, écrit par un rôle Postgres limité à INSERT et SELECT.
- **Pourquoi :** Choix du 2026-05-10 [document] (bmad-ihm:_bmad-output/planning-artifacts/architecture.md, D1.3 et D2.8) : chaîne linéaire (arbre de Merkle différé), signature par Vault pour que la clé privée reste hors de l'application, courbe P-384 pour des signatures courtes vérifiables avec OpenSSL, afin de tenir le scénario d'acceptation sur la vérification hors système. [observé] chaîne dans bmad-ihm:backend/src/main/java/tech/bank/bmadihm/infrastructure/crypto/HashChainBuilder.java, signature dans bmad-ihm:backend/src/main/java/tech/bank/bmadihm/infrastructure/crypto/VaultTransitSigner.java, rôle limité dans bmad-ihm:db/migration/V000000000019__restrict_event_log_writer_role.sql (le planning ne prévoit pas ce rôle, la migration le justifie par une décision du sponsor sans date). La contrainte d'entreprise ck:7-securite#7-2-cryptographie@6e987c9 recommande ECDSA P-384.
- **Depuis :** 2026-10-20
- **Décidé par :** exécution headless
- **Remplace :** aucune
- **Pas encore respectée par :** Aucun connu ; la lecture du hash précédent sans verrou reste à vérifier (architecture#q11).

### adr-003 · Chaque entrée signée est copiée dans un stockage WORM S3 Object Lock derrière un port

- **Type :** decision
- **Porte sur :** cap-journal-preuve, cap-nfr
- **Empêche :** Une preuve qui disparaît avec la base de données, ou des appels S3 dispersés dans l'application.
- **Règle :** Après le commit en base, l'entrée signée est copiée dans un bucket S3 Object Lock en mode GOVERNANCE, rétention de 10 ans (3653 jours), chiffrement KMS, par l'adapter derrière WormWriterPort ; la référence est insérée dans event_log_worm_ref ; aucun autre composant n'appelle S3.
- **Pourquoi :** Choix du 2026-05-10 [document] (bmad-ihm:_bmad-output/planning-artifacts/architecture.md, D1.1 et D1.2) : le plus crédible devant un auditeur, alternative sur site (filer WORM) écartée pour son coût d'investissement ; le port permet de remplacer l'adapter. [observé] bmad-ihm:backend/src/main/java/tech/bank/bmadihm/adapter/out/worm/S3ObjectLockWormWriterAdapter.java ; la référence est dans une table à part et non dans event_log.worm_ref comme prévu, parce que le rôle d'écriture du journal ne peut pas faire d'UPDATE (bmad-ihm:backend/src/main/java/tech/bank/bmadihm/application/eventlog/EventLogWriter.java).
- **Depuis :** 2026-10-20
- **Décidé par :** exécution headless
- **Remplace :** aucune
- **Pas encore respectée par :** EventLogWriter : l'échec de la copie WORM est journalisé sans interrompre la requête (architecture#q4).

### adr-004 · La Pull Request Git porte l'approbation primaire de l'artefact

- **Type :** decision
- **Porte sur :** cap-validation, cap-consultation
- **Empêche :** Un second workflow d'approbation, dupliqué dans le produit, qui diverge de celui du fournisseur Git.
- **Règle :** L'approbation d'un artefact est une review de la Pull Request qui le porte, postée par le BFF via l'API du fournisseur ; la protection de branche et les propriétaires de code gardent la séparation des tâches.
- **Pourquoi :** Choix du 2026-05-10 [document] (bmad-ihm:_bmad-output/planning-artifacts/architecture.md, Architecture Decision A, version d'origine rapportée par bmad-ihm:_bmad-output/planning-artifacts/sprint-change-proposal-2026-08-07.md, section 1) : ne pas dupliquer le workflow d'approbation. Remplacée par adr-005 le 2026-08-07 : l'indexation ne lit que la branche par défaut, donc aucune Pull Request ouverte n'est visible quand l'artefact est relu.
- **Depuis :** 2026-10-20
- **Décidé par :** exécution headless
- **Remplace :** aucune
- **Pas encore respectée par :** aucun

### adr-005 · La revue de gouvernance se fait dans le produit après merge ; le miroir Git est un commentaire de commit

- **Type :** decision
- **Porte sur :** cap-validation, cap-consultation, cap-journal-preuve
- **Empêche :** Deux chemins de revue (sur Pull Request et sur commit) qui imposeraient deux récits de conformité, ou un statut affiché effacé par la réindexation.
- **Règle :** La Pull Request porte la revue technique, opérée par les développeurs ; la revue de gouvernance a lieu dans le produit sur l'artefact indexé depuis la branche par défaut, et sa décision fait foi dans le journal ; le miroir côté fournisseur est un commentaire sur le commit indexé (artifact_index.commit_sha), trace lisible et jamais point de contrôle ; un rejet pose un status_override sur artifact_index, que la réindexation n'écrase pas et que lève tout changement du frontmatter dans le dépôt.
- **Pourquoi :** Arbitrage du sponsor du 2026-08-07 [document] (bmad-ihm:_bmad-output/planning-artifacts/sprint-change-proposal-2026-08-07.md) : l'indexation ne lit que la branche par défaut, aucune Pull Request ouverte n'est visible pendant la relecture. Écartés : indexer les branches de Pull Request (dimension branche dans artifact_index, effort et risque élevés), un hybride à deux chemins (deux récits de conformité), le retour en arrière sur les stories livrées. Coût accepté : plus de sémantique native d'approbation chez le fournisseur. [observé] bmad-ihm:backend/src/main/java/tech/bank/bmadihm/application/artifact/ApprovalService.java, bmad-ihm:backend/src/main/java/tech/bank/bmadihm/application/artifact/RejectionService.java, bmad-ihm:db/migration/V000000000014__add_status_override_to_artifact_index.sql.
- **Depuis :** 2026-10-20
- **Décidé par :** exécution headless
- **Remplace :** adr-004
- **Pas encore respectée par :** aucun

### adr-006 · Le produit n'écrit dans le dépôt Git source que par un commentaire de commit

- **Type :** decision
- **Porte sur :** all
- **Empêche :** Un glissement de la permission d'écriture accordée au produit vers l'écriture de fichiers, de branches ou de commits dans le dépôt source.
- **Règle :** Les adapters Git n'appellent aucun endpoint d'écriture de contenu, de référence ou de commit ; le seul appel d'écriture est la publication d'un commentaire sur un commit ; tout élargissement passe par une nouvelle décision et par la modification du test qui le garde.
- **Pourquoi :** Arbitrages du sponsor du 2026-08-07 et du 2026-09-20 [document] (bmad-ihm:_bmad-output/planning-artifacts/sprint-change-proposal-2026-08-07.md et sprint-change-proposal-2026-09-20.md) : la permission Contents: Write de la GitHub App est acceptée parce que GitHub n'offre pas de permission dédiée au commentaire de commit, avec pour contrepartie obligatoire un test qui verrouille cet usage ; le principe de lecture seule du dépôt (FR13) l'emporte pour le reste. [observé] bmad-ihm:backend/src/test/java/tech/bank/bmadihm/architecture/GitWriteScopeRestrictionTest.java.
- **Depuis :** 2026-10-20
- **Décidé par :** exécution headless
- **Remplace :** aucune
- **Pas encore respectée par :** Garde incomplète : ChangeProposalGitWriteScopeRestrictionTest cherche la chaîne infrastructure.git, qui ne désigne aucun paquet du code (les adapters sont sous adapter/out/git), donc un import d'adapter Git dans application/change ne le ferait pas échouer (architecture#q1).

### adr-007 · Une demande de modification crée une Pull Request Git avec un fichier change-proposal

- **Type :** decision
- **Porte sur :** cap-demandes-modification
- **Empêche :** Un suivi des demandes de modification hors du dépôt, qui obligerait à rester sur Jira.
- **Règle :** À la soumission d'une demande de modification, le BFF crée dans le dépôt source une Pull Request portant un fichier change-proposal avec son frontmatter ; les transitions entre l'artefact parent et la demande sont déduites des webhooks Git.
- **Pourquoi :** Choix du 2026-05-10 [document] (bmad-ihm:_bmad-output/planning-artifacts/architecture.md, section Project Context Analysis, préoccupation 6, et bmad-ihm:_bmad-output/planning-artifacts/sprint-change-proposal-2026-09-20.md, section 4.1, version d'origine de FR46 et FR50) : ajouter la gestion du changement pour permettre la sortie de Jira. Remplacée par adr-008 le 2026-09-20 : elle contredit l'interdiction d'écrire dans le dépôt (FR13).
- **Depuis :** 2026-10-20
- **Décidé par :** exécution headless
- **Remplace :** aucune
- **Pas encore respectée par :** aucun

### adr-008 · La demande de modification est un objet natif du produit, sans aucune écriture Git

- **Type :** decision
- **Porte sur :** cap-demandes-modification, cap-validation
- **Empêche :** Une demande de modification qui écrit dans le dépôt source, ou un second modèle de validation parallèle à celui des artefacts.
- **Règle :** La demande de modification (change_proposal) vit en base avec un lien vers l'artefact parent ; elle est projetée dans artifact_index avec source_type = native pour suivre le même parcours de validation que les artefacts Git ; ses transitions avec le parent sont un effet de bord synchrone du service d'approbation, dans une seule transaction ; aucun code de application/change n'appelle un adapter Git d'écriture.
- **Pourquoi :** Arbitrage du sponsor du 2026-09-20 [document] (bmad-ihm:_bmad-output/planning-artifacts/sprint-change-proposal-2026-09-20.md) : FR13 l'emporte sur la génération d'une Pull Request ; aucun code n'existait encore pour ce flux. La projection avec discriminant source_type était une recommandation à confirmer (section 2.4) ; [observé] elle est livrée (bmad-ihm:db/migration/V000000000028__add_source_type_to_artifact_index.sql, bmad-ihm:backend/src/main/java/tech/bank/bmadihm/application/change/ChangeProposalService.java), sa confirmation n'est pas documentée (architecture#q9).
- **Depuis :** 2026-10-20
- **Décidé par :** exécution headless
- **Remplace :** adr-007
- **Pas encore respectée par :** aucun

### adr-009 · La séparation des tâches est un gate applicatif exécuté avant tout appel sortant

- **Type :** decision
- **Porte sur :** cap-validation, cap-demandes-modification
- **Empêche :** Une auto-approbation qui laisse une trace chez le fournisseur Git ou dans le stockage avant d'être refusée, ou un contrôle réduit à l'interface.
- **Règle :** Avant tout appel sortant, le service compare l'acteur à l'auteur du commit de l'artefact (au créateur pour une demande de modification native) ; une auto-approbation est refusée et la tentative refusée est inscrite dans le journal ; ce contrôle reste côté serveur et est gardé par le test E2E bloquant en CI.
- **Pourquoi :** Décision du 2026-05-10 [document] (bmad-ihm:_bmad-output/planning-artifacts/architecture.md, Architecture Decision A, premier scénario d'acceptation réglementaire), ramenée de deux couches (protection de branche du fournisseur et BFF) à une seule par l'arbitrage du sponsor du 2026-08-07 [document] (bmad-ihm:_bmad-output/planning-artifacts/sprint-change-proposal-2026-08-07.md) : la revue de gouvernance ayant lieu après merge, la protection de branche ne garde plus la décision. Contrôles compensatoires retenus : gate avant tout appel réseau et test E2E bloquant. [observé] bmad-ihm:backend/src/main/java/tech/bank/bmadihm/application/artifact/ApprovalService.java, bmad-ihm:.gitlab-ci.yml (job e2e:playwright, allow_failure false).
- **Depuis :** 2026-10-20
- **Décidé par :** exécution headless
- **Remplace :** aucune
- **Pas encore respectée par :** aucun

### adr-010 · La session est côté serveur : aucun token OIDC n'atteint le navigateur

- **Type :** decision
- **Porte sur :** cap-acces, cap-nfr
- **Empêche :** Un token d'annuaire exposé au JavaScript de l'interface, ou une authentification locale de secours.
- **Règle :** Le navigateur ne reçoit qu'un cookie de session opaque (session stockée en base) ; les tokens OIDC restent dans le BFF ; la connexion utilise le flux Authorization Code avec PKCE auprès de l'annuaire ; le rôle effectif est dérivé des groupes de l'annuaire et contrôlé par route ; aucun compte local.
- **Pourquoi :** Choix du 2026-05-10 [document] (bmad-ihm:_bmad-output/planning-artifacts/architecture.md, D2.1 à D2.3) : sécurité de niveau bancaire, chaîne OAuth entièrement côté serveur, à l'abri du XSS, confortable pour l'audit du responsable sécurité ; la complexité du BFF et du CSRF est jugée acceptable. [observé] bmad-ihm:backend/src/main/java/tech/bank/bmadihm/adapter/in/web/auth/SecurityConfig.java (PKCE, CSRF par cookie lisible, session) et bmad-ihm:backend/src/main/resources/application.yml (session JDBC). La contrainte d'entreprise ck:7-securite#7-6-oidc-oauth2@6630f5f impose Authorization Code avec PKCE.
- **Depuis :** 2026-10-20
- **Décidé par :** exécution headless
- **Remplace :** aucune
- **Pas encore respectée par :** Cookie de session en SameSite Lax et sans préfixe __Host-, délais d'inactivité et absolu non configurés, alors que le planning prévoit SameSite Strict, 30 minutes et 8 heures (architecture#q5).

### adr-011 · Les événements du fournisseur Git sont ingérés une seule fois, par webhook signé et par relève de secours

- **Type :** decision
- **Porte sur :** cap-journal-preuve, cap-administration
- **Empêche :** Un événement livré deux fois qui crée deux entrées du journal, ou un webhook accepté sans signature valide.
- **Règle :** Un webhook n'est accepté qu'avec une signature HMAC-SHA256 valide, sans session ; une relève toutes les 15 minutes rattrape les événements manqués par le même chemin ; une entrée du journal est identifiée par (source, source_event_id) et un doublon est ignoré.
- **Pourquoi :** Choix du 2026-05-10 [document] (bmad-ihm:_bmad-output/planning-artifacts/architecture.md, D2.7 et D3.7) : webhook prioritaire pour tenir la synchronisation sous 30 secondes, relève de secours si le pare-feu sortant est strict. [observé] bmad-ihm:backend/src/main/java/tech/bank/bmadihm/adapter/in/web/webhook/GitWebhookController.java, bmad-ihm:backend/src/main/java/tech/bank/bmadihm/application/sync/GitPollingScheduler.java (toutes les 15 minutes) et la contrainte d'unicité de bmad-ihm:db/migration/V000000000012__create_event_log.sql.
- **Depuis :** 2026-10-20
- **Décidé par :** exécution headless
- **Remplace :** aucune
- **Pas encore respectée par :** Écart de contrat : la route est /api/v1/webhooks/{provider}/{projectId} dans le code et /api/v1/webhooks/{provider} dans le planning ; le code fait foi.

### adr-012 · Le statut de validation, comme le statut de rejet, est une projection du produit, jamais écrite dans Git

- **Type :** decision
- **Porte sur :** cap-validation, cap-consultation
- **Empêche :** Deux affichages différents du même artefact, ou un statut applicatif écrit dans le dépôt source qui entrerait en conflit avec le frontmatter.
- **Règle :** Trois états restent distincts dans artifact_index : le statut du frontmatter (observé dans Git), status_override (posé par un rejet) et validation_status (validated si le seuil d'approbations des Code Owners est atteint sur le commit courant) ; les deux derniers ne sont jamais écrits dans le dépôt, validation_status revient à not_validated dès que le contenu change, et l'interface les affiche chacun à part (chip de statut, badge, filtre).
- **Pourquoi :** FR54 acceptée par le sponsor le 2026-09-07 [document] (rapportée par bmad-ihm:_bmad-output/planning-artifacts/sprint-change-proposal-2026-09-20.md, section 1) : un développeur ne peut pas savoir qu'une story a atteint le seuil de gouvernance avant d'y engager un agent. [observé] bmad-ihm:db/migration/V000000000022__add_validation_status_to_artifact_index.sql et bmad-ihm:backend/src/main/java/tech/bank/bmadihm/application/artifact/ValidationStatusService.java. Le statut de validation du glossaire du produit est ce signal.
- **Depuis :** 2026-10-20
- **Décidé par :** exécution headless
- **Remplace :** aucune
- **Pas encore respectée par :** aucun

## Conventions

| Sujet | Convention |
|---|---|
| Nommage (entités, fichiers, interfaces, événements) | Ports en `...Port` sous `domain/port/inbound` et `domain/port/outbound`, adapters en `...Adapter` `[ADOPTÉ]` (`bmad-ihm:backend/src/main/java/tech/bank/bmadihm/domain/port/`). Événements du journal en snake_case, domaine puis verbe au passé : `approval_granted`, `approval_attempt_failed` `[ADOPTÉ]` (`bmad-ihm:backend/src/main/java/tech/bank/bmadihm/application/artifact/ApprovalService.java`). Migrations numérotées `V000000000NNN__description.sql`, sans horodatage ni script de retour `[ADOPTÉ]` (`bmad-ihm:db/migration/`). |
| Données et formats (identifiants, dates, erreurs, enveloppes) | Identifiants UUID v7 (`bmad-ihm:backend/src/main/java/tech/bank/bmadihm/domain/artifact/UuidV7.java`). Horodatages UTC tronqués à la microseconde avant d'être hachés, pour que le hash se recalcule après relecture en base (`bmad-ihm:backend/src/main/java/tech/bank/bmadihm/application/eventlog/EventLogWriter.java`). Erreurs HTTP en `application/problem+json` (`bmad-ihm:backend/src/main/java/tech/bank/bmadihm/adapter/in/web/artifact/ArtifactExceptionHandler.java`). Pagination par curseur : `data`, `nextCursor`, `hasMore` (`bmad-ihm:backend/src/main/java/tech/bank/bmadihm/application/artifact/ArtifactPage.java`). Tout cela est `[ADOPTÉ]`. |
| État et transverse (mutation, erreurs, journalisation, configuration, authentification) | Le journal est en ajout seul, écrit par un rôle Postgres limité à INSERT et SELECT, avec sa propre source de données (`bmad-ihm:db/migration/V000000000019__restrict_event_log_writer_role.sql`, `bmad-ihm:backend/src/main/java/tech/bank/bmadihm/application/eventlog/EventLogConfiguration.java`). Les secrets viennent de Vault, jamais de la configuration (`bmad-ihm:backend/src/main/java/tech/bank/bmadihm/adapter/out/secrets/VaultSecretFetcherAdapter.java`). Le rôle effectif est dérivé des groupes de l'annuaire par un filtre, puis contrôlé par `@PreAuthorize` sur chaque route (`bmad-ihm:backend/src/main/java/tech/bank/bmadihm/adapter/in/web/auth/EffectiveRoleDerivationFilter.java`). Tout cela est `[ADOPTÉ]`. |

## Contrats

Le BFF n'a aucun fichier de description OpenAPI `[observé]` (aucune dépendance ni configuration OpenAPI dans `bmad-ihm:backend/pom.xml`) : le contrat HTTP est le code des controllers.

| Contrat | Type | Propriétaire | Emplacement |
|---|---|---|---|
| API HTTP du BFF, préfixe `/api/v1` | API | back end | `bmad-ihm:backend/src/main/java/tech/bank/bmadihm/adapter/in/web/` |
| Webhooks Git entrants, `/api/v1/webhooks/{provider}/{projectId}` | événement | back end | `bmad-ihm:backend/src/main/java/tech/bank/bmadihm/adapter/in/web/webhook/GitWebhookController.java` |
| Journal d'approbations (table `event_log`) | données | module du journal (`application/eventlog`) | `bmad-ihm:db/migration/V000000000012__create_event_log.sql` |
| Objets écrits dans le stockage WORM | données | adapter WORM | `bmad-ihm:backend/src/main/java/tech/bank/bmadihm/adapter/out/worm/S3ObjectLockWormWriterAdapter.java` |
| Bundle de l'export forensique signé | données | module d'audit (`application/audit`) | `bmad-ihm:backend/src/main/java/tech/bank/bmadihm/application/audit/BundleAssembler.java` |
| Appels API des fournisseurs Git (lecture, commentaire de commit) | API | adapter Git | `bmad-ihm:backend/src/main/java/tech/bank/bmadihm/adapter/out/git/GitReviewCommentAdapter.java` |

## Pile technique

Versions lues dans les fichiers de build et de CI du code (`bmad-ihm:backend/pom.xml`, `bmad-ihm:frontend/package.json`, `bmad-ihm:db/Dockerfile`, `bmad-ihm:.gitlab-ci.yml`) ; le code en reste propriétaire.

| Nom | Version |
|---|---|
| Java | 21 |
| Spring Boot | 3.5.3 |
| PostgreSQL | 16 |
| Flyway | version gérée par Spring Boot 3.5.3 |
| Spring Vault | 3.1.3 |
| JGit | 6.10.0 |
| AWS SDK pour Java (S3) | 2.25.33 |
| Bouncy Castle (bcprov, bcpkix) | 1.78.1 |
| Resilience4j | 2.3.0 |
| Bucket4j | 8.14.0 |
| ArchUnit | 1.4.1 |
| Angular, Angular Material | 20.3, 20.2 |
| TypeScript | 5.9 |
| Node.js (image de build et de CI) | 22 |
| Maven (image de CI) | 3.9 |
| HashiCorp Vault (service de la CI) | 1.18 |
| Terraform (image de CI) | 1.14 |

## Repositories

| Repository | Rôle | Contenu |
|---|---|---|
| `bmad-ihm` | back end, front end, base de données, infrastructure (mono-repository) | Le BFF Spring Boot, l'interface Angular, les migrations Flyway, l'IaC Terraform, la CI et les documents de planification BMad-Method. |

## Structure et déploiement

```mermaid
flowchart TB
  nav["Navigateur"] --> web["nginx : interface Angular"]
  web -->|"/api, /oauth2, /login"| bff["BFF Spring Boot"]
  bff --> pg[("PostgreSQL 16")]
  bff --> vault["Vault : secrets et signature Transit"]
  bff --> s3["S3 Object Lock : copie WORM"]
  bff --> idp["Annuaire Ping Identity, OIDC"]
  bff --> git["API GitHub ou GitLab"]
  git -->|"webhooks signés HMAC"| bff
```

Le proxy nginx envoie `/api/`, `/oauth2/` et `/login/` au BFF `[observé]` (`bmad-ihm:frontend/nginx.conf`).
Les webhooks Git arrivent directement sur le BFF, sans session, authentifiés par signature HMAC-SHA256 `[observé]` (`bmad-ihm:backend/src/main/java/tech/bank/bmadihm/adapter/in/web/auth/SecurityConfig.java`).

Environnements `[observé]` :

- Développement local : `docker compose` démarre la base (avec pg_partman), le BFF et l'interface ; Vault, S3 et l'annuaire sont fournis à part (`bmad-ihm:docker-compose.yml`, faux annuaire dans `bmad-ihm:tools/fake-ping-identity`).
- CI GitLab : les étapes de validation et la gate E2E des quatre scénarios d'acceptation réglementaires sont bloquantes ; la construction des images et le déploiement en staging sont des squelettes manuels qui n'exécutent rien (`bmad-ihm:.gitlab-ci.yml`).
- Infrastructure : deux modules Terraform seulement, le réseau et le stockage WORM ; le dossier `terraform/` est vide et aucun environnement staging ou production n'est défini (`bmad-ihm:infra/README.md`, `bmad-ihm:terraform/README.md`).

La cible décrite par le document de planification (Kubernetes managé sur AWS à Paris, base managée multi-AZ, déploiement par Helm, signature des images, reprise sur la région de Francfort) n'existe pas encore dans le code `[document]` (`bmad-ihm:_bmad-output/planning-artifacts/architecture.md`, décisions D5.1 à D5.13, 2026-05-10).
Elle reste à confirmer (`architecture#q3`).

## Carte capabilities → architecture

| Capability ou zone | Vit dans | Régie par |
|---|---|---|
| `cap-acces` | `bmad-ihm:backend/src/main/java/tech/bank/bmadihm/adapter/in/web/auth/` | `adr-010` |
| `cap-administration` | `bmad-ihm:backend/src/main/java/tech/bank/bmadihm/application/project/` | `adr-006`, `adr-011` |
| `cap-consultation` | `bmad-ihm:backend/src/main/java/tech/bank/bmadihm/application/artifact/` | `adr-001`, `adr-005`, `adr-008`, `adr-012` |
| `cap-validation` | `bmad-ihm:backend/src/main/java/tech/bank/bmadihm/application/artifact/ApprovalService.java` | `adr-005`, `adr-009`, `adr-012` |
| `cap-demandes-modification` | `bmad-ihm:backend/src/main/java/tech/bank/bmadihm/application/change/` | `adr-008` |
| `cap-journal-preuve` | `bmad-ihm:backend/src/main/java/tech/bank/bmadihm/application/eventlog/` | `adr-001`, `adr-002`, `adr-003`, `adr-011` |
| `cap-audit` | `bmad-ihm:backend/src/main/java/tech/bank/bmadihm/application/audit/` | `adr-001`, `adr-002` |
| `cap-donnees-personnelles` | `bmad-ihm:backend/src/main/java/tech/bank/bmadihm/application/artifact/GdprErasureService.java` | paradigme (pas de décision propre, voir `architecture#q2`) |
| `cap-nfr` | transverse | conventions, `adr-002`, `adr-003`, `adr-010` |

## Reporté

- Écriture du journal vers un autre WORM que S3 (stockage sur site de la banque) : l'adapter derrière `WormWriterPort` permet le remplacement ; à décider si la Direction des Risques et de la Conformité refuse le tenant cloud `[document]` (`bmad-ihm:_bmad-output/planning-artifacts/architecture.md`, D1.1, 2026-05-10).
- Passage de la chaîne de hash linéaire à un arbre de Merkle : inutile à 10 000 entrées ; à décider au-delà de 100 000 événements `[document]` (même source, D1.3).
- Cache externe (Redis) : inutile à 30 utilisateurs simultanés ; à décider au-delà de 2 000 artefacts ou 300 utilisateurs `[document]` (même source, D1.8).
- Plusieurs projets par instance et une clé de signature par projet : le planning les place en v2 `[document]` (même source, D2.8) ; le code stocke déjà plusieurs projets, voir `prd#q2`.

## Questions ouvertes

- **q1** · 2026-10-20 · open · Les services d'application doivent-ils rester en JDBC direct et importer des classes d'adapter, ou passer par des ports comme le prévoient le document de planification (ports de dépôt) et la contrainte d'entreprise ck:2-architecture#2-1-architecture-hexagonale-java@4853a77 ? Aujourd'hui EventLogWriter et ApprovalService utilisent JdbcTemplate (bmad-ihm:backend/src/main/java/tech/bank/bmadihm/application/eventlog/EventLogWriter.java), ChangeProposalService importe adapter.out.persistence (bmad-ihm:backend/src/main/java/tech/bank/bmadihm/application/change/ChangeProposalService.java), et le seul test d'architecture de dépendance ne garde que le domaine. À trancher aussi : garder les noms de paquets adapter/in et adapter/out du code, ou ceux du planning et de la contrainte (infrastructure).
  - Posée par : exécution headless
  - Responsable : sponsor
  - Bloquante : non
  - À revoir le : 2026-11-20
- **q2** · 2026-10-20 · open · Quelle règle fixe ce qui entre dans le journal, qui ne s'efface pas, et ce qui reste dans une table effaçable ? Aujourd'hui seul le texte des commentaires est effaçable (bmad-ihm:backend/src/main/java/tech/bank/bmadihm/application/artifact/GdprErasureService.java, qui précise que l'effacement n'affecte jamais event_log), alors que event_log garde l'identifiant OIDC de l'acteur et que cap-donnees-personnelles annonce la suppression des identifiants d'annuaire du journal. Le rôle d'écriture du journal, limité à INSERT et SELECT, interdit aussi toute pseudonymisation après coup.
  - Posée par : exécution headless
  - Responsable : sponsor
  - Bloquante : non
  - À revoir le : 2026-11-20
- **q3** · 2026-10-20 · open · Quelle est la cible d'hébergement réelle et qui la valide ? Le planning décrit un cluster Kubernetes managé sur AWS à Paris, une base managée multi-AZ, un déploiement par Helm, des images signées et une reprise sur Francfort (bmad-ihm:_bmad-output/planning-artifacts/architecture.md, D5.1 à D5.13, 2026-05-10) ; le code n'a que deux modules Terraform (réseau sur deux zones, stockage WORM), des étapes de construction et de déploiement vides dans la CI et aucun environnement (bmad-ihm:infra/README.md, bmad-ihm:.gitlab-ci.yml), et le README annonce « on-prem ou tenant AWS UE dédié » (bmad-ihm:README.md). De plus, la contrainte d'entreprise ck:4-bases-de-donnees-offre-de-service@3988ff9 demande une validation du choix de base par l'équipe responsable des bases : aucune source ne dit qu'elle a eu lieu (non vérifié).
  - Posée par : exécution headless
  - Responsable : sponsor
  - Bloquante : non
  - À revoir le : 2026-11-20
- **q4** · 2026-10-20 · open · Est-il acceptable que l'échec de la copie WORM n'interrompe pas la requête (fail-open, après commit) ? EventLogWriter journalise l'erreur et continue, en renvoyant l'alerte à une requête de jointure qui n'existe pas dans le code (bmad-ihm:backend/src/main/java/tech/bank/bmadihm/application/eventlog/EventLogWriter.java), alors que la preuve doit survivre à la perte de la base (scénario d'acceptation sur la suppression du dépôt, D1.2 du planning). Le commentaire du code renvoie à une décision du sponsor non datée et non retrouvée dans les documents.
  - Posée par : exécution headless
  - Responsable : sponsor
  - Bloquante : non
  - À revoir le : 2026-11-20
- **q5** · 2026-10-20 · open · Les réglages de session du code sont-ils voulus ? Le planning fixe un cookie préfixé __Host-, SameSite Strict, une inactivité de 30 minutes et une durée absolue de 8 heures (bmad-ihm:_bmad-output/planning-artifacts/architecture.md, D2.3, 2026-05-10) ; le code pose SameSite Lax et ne configure aucun délai (bmad-ihm:backend/src/main/resources/application.yml, bmad-ihm:backend/src/main/java/tech/bank/bmadihm/adapter/in/web/auth/SecurityConfig.java).
  - Posée par : exécution headless
  - Responsable : sponsor
  - Bloquante : non
  - À revoir le : 2026-11-20
- **q6** · 2026-10-20 · open · Quelles conventions d'API gouvernent : celles du planning ou la contrainte d'entreprise ck:2-architecture#2-3-conception-d-api-rest@a02aa42 ? Le planning retient des réponses sans enveloppe, des erreurs RFC 9457 et une pagination par curseur (bmad-ihm:_bmad-output/planning-artifacts/architecture.md, D3.3, D3.5 et section Format Patterns, 2026-05-10) ; la contrainte demande une enveloppe data, un format d'erreur avec code applicatif et référence de log, et une pagination par offset sous 10 000 éléments. Le code suit le planning (bmad-ihm:backend/src/main/java/tech/bank/bmadihm/application/artifact/ArtifactPage.java) ; aucune exception à la contrainte n'est écrite.
  - Posée par : exécution headless
  - Responsable : sponsor
  - Bloquante : non
  - À revoir le : 2026-11-20
- **q7** · 2026-10-20 · open · Les décisions du planning sur la description OpenAPI du contrat (springdoc avec contrôle Spectral en CI, D3.2) et sur la mise à jour en direct de la piste d'audit par Server-Sent Events (D3.6), toutes deux du 2026-05-10 dans bmad-ihm:_bmad-output/planning-artifacts/architecture.md, sont-elles abandonnées ou seulement en attente ? Le code n'a ni dépendance OpenAPI ni point d'entrée text/event-stream (bmad-ihm:backend/pom.xml, bmad-ihm:frontend/package.json).
  - Posée par : exécution headless
  - Responsable : sponsor
  - Bloquante : non
  - À revoir le : 2026-11-20
- **q8** · 2026-10-20 · open · Quel est l'annuaire d'authentification du produit : Ping Identity ou ForgeRock ? Le planning, le code et la capability cap-acces disent Ping Identity (bmad-ihm:backend/src/main/resources/application.yml) ; le README annonce un OIDC ForgeRock (bmad-ihm:README.md, section Stack cible) et la contrainte d'entreprise ck:7-securite#7-6-oidc-oauth2@6630f5f décrit un fournisseur d'entreprise propre. La capability et l'architecture supposent aujourd'hui Ping Identity.
  - Posée par : exécution headless
  - Responsable : sponsor
  - Bloquante : non
  - À revoir le : 2026-11-20
- **q9** · 2026-10-20 · open · Le sponsor confirme-t-il la projection des demandes de modification dans artifact_index avec le discriminant source_type (git ou native) ? L'arbitrage du 2026-09-20 la recommandait en demandant une confirmation explicite avant le développement (bmad-ihm:_bmad-output/planning-artifacts/sprint-change-proposal-2026-09-20.md, section 2.4) ; elle est livrée (bmad-ihm:db/migration/V000000000028__add_source_type_to_artifact_index.sql) sans trace de confirmation dans les sources lues.
  - Posée par : exécution headless
  - Responsable : sponsor
  - Bloquante : non
  - À revoir le : 2026-11-20
- **q10** · 2026-10-20 · open · Comment le produit s'exploite-t-il : supervision, traces et logs ? Le planning prévoit Prometheus et Grafana, des traces OpenTelemetry, des logs JSON vers la pile de la banque et des alertes sur la rupture de chaîne (bmad-ihm:_bmad-output/planning-artifacts/architecture.md, D3.10, D5.8 et D5.9, 2026-05-10) ; le code expose seulement /actuator/prometheus et ne contient ni exporteur OpenTelemetry ni encodeur de logs JSON (bmad-ihm:backend/pom.xml), et la pile de logs de la banque reste à confirmer par le sponsor selon le planning lui-même.
  - Posée par : exécution headless
  - Responsable : sponsor
  - Bloquante : non
  - À revoir le : 2026-11-20
- **q11** · 2026-10-20 · open · Deux écritures simultanées dans le journal peuvent-elles lire le même hash précédent et fourchonner la chaîne ? EventLogWriter lit la dernière entrée par SELECT ... ORDER BY ts_utc DESC LIMIT 1 puis insère, sous isolation REPEATABLE_READ, sans verrou sur la chaîne (bmad-ihm:backend/src/main/java/tech/bank/bmadihm/application/eventlog/EventLogWriter.java) ; la chaîne est globale à l'instance. [hypothèse] aucun test lu ne couvre l'écriture concurrente.
  - Posée par : exécution headless
  - Responsable : sponsor
  - Bloquante : non
  - À revoir le : 2026-11-20
- **q12** · 2026-10-20 · open · Quelle est la politique de montée de version des composants épinglés ? Le planning note que le support open source de Spring Boot 3.5 s'arrête le 2026-06-30 et celui d'Angular 20 le 2026-11-28 (bmad-ihm:_bmad-output/planning-artifacts/architecture.md, section Starter Template Evaluation, 2026-05-10) ; le code épingle Spring Boot 3.5.3 et Angular 20.3.26 (bmad-ihm:backend/pom.xml, bmad-ihm:frontend/package-lock.json). Ces dates n'ont pas pu être revérifiées sur le web dans cette exécution (non vérifié).
  - Posée par : exécution headless
  - Responsable : sponsor
  - Bloquante : non
  - À revoir le : 2026-11-20
- **q13** · 2026-10-20 · open · Comment se construit l'identifiant source_event_id d'une entrée du journal pour chaque type d'événement ? La règle d'unicité (source, source_event_id) est décidée (adr-011), mais aucune convention n'est écrite : une clé sans l'acteur a fait fusionner deux approbations distinctes d'une demande de modification et bloqué le contrôle à quatre yeux, corrigé dans ApprovalService (bmad-ihm:backend/src/main/java/tech/bank/bmadihm/application/artifact/ApprovalService.java, commentaire de la Story 5.12). Deux services respectant l'unicité peuvent encore se tromper de clé.
  - Posée par : exécution headless
  - Responsable : sponsor
  - Bloquante : non
  - À revoir le : 2026-11-20
