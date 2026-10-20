---
type: architecture
title: Architecture d'agf-studio
status: draft
template_version: 4
---

# Architecture d'agf-studio

## Paradigme

Architecture hexagonale (ports et adapters) en back end Spring Boot qui sert un front Angular : le domaine ne dépend d'aucun framework, les services d'application orchestrent, les adapters branchent le vault (scripts d'agf-method, fichiers, git) `[observé]` pour le découpage en couches, `[hypothèse]` pour les adapters du vault, qui n'existent pas encore.
Le produit est en lecture seule et ne garde aucun état : le vault est la seule source (`adr-014`).
Deux parties construites séparément (back end, front end) ne se rencontrent que par l'API HTTP du back end (voir « Contrats »).
Seule la règle « le domaine n'importe ni Spring, ni JPA, ni servlet » est vérifiée par un test d'architecture (`bmad-ihm:backend/src/test/java/tech/bank/bmadihm/architecture/HexagonalArchitectureTest.java`, `architecture#q1`).

| Couche | Emplacement |
|---|---|
| Domaine et ports (entrants, sortants) | `bmad-ihm:backend/src/main/java/tech/bank/bmadihm/domain/` |
| Services d'application | `bmad-ihm:backend/src/main/java/tech/bank/bmadihm/application/` |
| Adapters entrants (web) | `bmad-ihm:backend/src/main/java/tech/bank/bmadihm/adapter/in/web/` |
| Adapters sortants (scripts du vault, git, fichiers) | `bmad-ihm:backend/src/main/java/tech/bank/bmadihm/adapter/out/` |
| Interface web (Angular) | `bmad-ihm:frontend/src/app/` |

## Standards hérités

Contraintes d'entreprise lues le 2026-10-20 par `agf-company-knowledge`, épinglées par version.

| Standard | Version | S'applique à | Suivi par |
|---|---|---|---|
| `ck:2-architecture#2-1-architecture-hexagonale-java` | `4853a77` | Paradigme du back end (l'application ne dépend que du domaine, tout accès externe passe par un port) | Paradigme et `adr-013`, suivi en partie (`architecture#q1`) |
| `ck:2-architecture#2-3-conception-d-api-rest` | `a02aa42` | Conventions de l'API HTTP (noms, enveloppe `data`, erreurs, pagination, OpenAPI) | Conventions, `[hypothèse]` ; identifiant dans les URI non suivi (`architecture#q19`) |
| `ck:3-developpement-backend-java#3-1-stack-technique` | `636d758` | Versions du back end (Java 25, Spring Boot 4.x) | non suivi : `adr-013` garde Java 21 et Spring Boot 3.5 (`architecture#q14`) |
| `ck:6-developpement-frontend-angular` | `7599d1c` | Version d'Angular (19.x) et design system de l'entreprise | non suivi : Angular 20 (`architecture#q14`) ; design system : exception du PRD `prd#d6`, `adr-025` |
| `ck:7-securite#7-6-oidc-oauth2` | `6630f5f` | Authentification par Authorization Code avec PKCE, dès qu'il y a un OIDC | sans objet tant que `adr-024` n'authentifie personne (`architecture#q17`) |

La contrainte `ck:4-bases-de-donnees-offre-de-service` ne s'applique plus : le produit n'a aucune base (`adr-014`).

## Décisions

`adr-001` à `adr-012` décrivent la chaîne de preuve de BMAD-IHM et ne sont pas réécrites ; une décision remplacée l'est par la ligne `Remplace` d'une décision suivante, et le gabarit ne donne pas d'autre renvoi.
Sont remplacées : `adr-001` par `adr-014`, `adr-002` par `adr-015`, `adr-003` par `adr-016`, `adr-009` par `adr-017`, `adr-010` par `adr-024`, `adr-011` par `adr-023`, `adr-012` par `adr-021`, ainsi qu'`adr-004` par `adr-005` et `adr-007` par `adr-008` plus tôt.
`adr-005`, `adr-006` et `adr-008` restent en place et décrivent le code hérité (`architecture#q18`).

```mermaid
flowchart LR
  entrants["adapter/in (web)"] --> app["application"]
  app --> dom["domain"]
  sortants["adapter/out (vault, git)"] --> dom
  dom -.->|"interdit"| fw["Spring, JPA, servlet"]
  front["front Angular"] -->|"API HTTP"| entrants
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

### adr-013 · Le socle reste Angular 20 et Spring Boot 3.5 sur Java 21, en architecture hexagonale gardée par ArchUnit

- **Type :** decision
- **Porte sur :** all
- **Empêche :** Deux parties construites avec des piles ou des découpages différents, ou un back end sans frontière vérifiable entre le domaine et le reste.
- **Règle :** Le front est Angular 20 et le back end Spring Boot 3.5 sur Java 21, dans le repository bmad-ihm ; le back end garde les couches domain, application, adapter/in et adapter/out, et les tests ArchUnit du domaine (aucune dépendance à Spring, JPA ni servlet) restent en CI ; une couche ajoutée passe par une nouvelle décision.
- **Pourquoi :** Décision 5 du cadrage d'agf-studio [déclaré] (2026-10-20) ; proposition du coordinateur à partir du rapport d'analyse 03, sur la décision 5 du cadrage ; à confirmer par le product owner. Écartés : réécrire le front ou le back end (aucune raison donnée). [observé] versions dans bmad-ihm:backend/pom.xml et bmad-ihm:frontend/package.json, test dans bmad-ihm:backend/src/test/java/tech/bank/bmadihm/architecture/HexagonalArchitectureTest.java. Écart de version avec les contraintes d'entreprise, voir architecture#q14.
- **Depuis :** 2026-10-20
- **Décidé par :** exécution headless
- **Remplace :** aucune
- **Pas encore respectée par :** Seule la règle du domaine est testée ; les autres sens de dépendance ne le sont pas (architecture#q1).

### adr-014 · Aucune base de données : le vault, lu sur le disque, fait foi, et un cache en mémoire suit le HEAD git

- **Type :** decision
- **Porte sur :** all
- **Empêche :** Un état du produit stocké hors du vault, qui diverge de ce que le vault et git disent.
- **Règle :** Le back end ne persiste rien : il lit le vault dans un dossier local ou dans un clone complet persistant sur disque ; PostgreSQL, Flyway, Spring Session JDBC, JPA, HashiCorp Vault, S3 WORM, Bouncy Castle, Ping Identity OIDC, Resilience4j et Bucket4j quittent les dépendances ; un cache en mémoire, clé par le HEAD git du vault, remplace les tables d'index ; un HEAD nouveau vide le cache.
- **Pourquoi :** Décision 5 du cadrage [déclaré] ; proposition du coordinateur à partir du rapport d'analyse 03, sur la décision 5 du cadrage ; à confirmer par le product owner. Écarté : garder PostgreSQL pour l'index (il ne sert que l'index, les instantanés, les sessions et le journal de la chaîne de preuve, rapport 03 partie A3). Conséquence : le cache se perd au redémarrage, ce que la lecture seule accepte. Remplace adr-001 (journal signé en base) et retire la base qu'adr-002, adr-003, adr-010 et adr-011 supposaient.
- **Depuis :** 2026-10-20
- **Décidé par :** exécution headless
- **Remplace :** adr-001
- **Pas encore respectée par :** Le code hérité garde ses dépendances et ses migrations tant que le retrait n'est pas fait (bmad-ihm:backend/pom.xml, bmad-ihm:db/migration/) ; retrait par étapes, une feature par lot.

### adr-015 · Aucune chaîne de hash ni signature : le produit ne tient pas de journal signé

- **Type :** decision
- **Porte sur :** all
- **Empêche :** Un composant de signature ou de chaînage qui revient dans le back end sans décision, et redonne une dépendance à Vault et à une base.
- **Règle :** Le back end ne calcule ni hash chaîné, ni signature, ni export forensique ; le code de bmad-ihm:backend/src/main/java/tech/bank/bmadihm/infrastructure/crypto/ et de application/eventlog/ n'est pas repris.
- **Pourquoi :** Décision 3 du cadrage [déclaré] : la chaîne de preuve de BMAD-IHM n'est plus la direction du produit ; proposition du coordinateur à partir du rapport d'analyse 03, sur la décision 5 du cadrage ; à confirmer par le product owner. Ce que l'historique git et les fichiers d'historique de la méthode donnent remplace la preuve (adr-020). Remplace adr-002.
- **Depuis :** 2026-10-20
- **Décidé par :** exécution headless
- **Remplace :** adr-002
- **Pas encore respectée par :** Le code de signature existe encore dans bmad-ihm:backend/src/main/java/tech/bank/bmadihm/infrastructure/crypto/ ; il est retiré avec les dépendances (adr-014).

### adr-016 · Aucune copie WORM : le vault dans git est le seul support durable

- **Type :** decision
- **Porte sur :** all
- **Empêche :** Un appel de stockage externe qui revient dans l'application et crée un second support à tenir en accord avec le vault.
- **Règle :** Aucun adapter ne copie de donnée vers un stockage S3 ou un autre WORM ; le port WormWriterPort et son adapter ne sont pas repris.
- **Pourquoi :** Décision 3 du cadrage [déclaré] ; proposition du coordinateur à partir du rapport d'analyse 03, sur la décision 5 du cadrage ; à confirmer par le product owner. Remplace adr-003.
- **Depuis :** 2026-10-20
- **Décidé par :** exécution headless
- **Remplace :** adr-003
- **Pas encore respectée par :** bmad-ihm:backend/src/main/java/tech/bank/bmadihm/adapter/out/worm/ existe encore ; retiré avec les dépendances (adr-014).

### adr-017 · Aucune séparation des tâches ni approbation : le produit ne décide d'aucun état d'un artefact

- **Type :** decision
- **Porte sur :** all
- **Empêche :** Un contrôle de séparation des tâches ou un état d'approbation propre au produit, qui contredirait le statut écrit dans le vault.
- **Règle :** Le produit n'approuve, ne rejette et ne contrôle aucun acteur ; il affiche les statuts écrits dans les artefacts et ne les change pas.
- **Pourquoi :** Décision 3 du cadrage [déclaré] : la validation à quatre yeux n'est plus la direction du produit ; proposition du coordinateur à partir du rapport d'analyse 03, sur la décision 5 du cadrage ; à confirmer par le product owner. Remplace adr-009.
- **Depuis :** 2026-10-20
- **Décidé par :** exécution headless
- **Remplace :** adr-009
- **Pas encore respectée par :** bmad-ihm:backend/src/main/java/tech/bank/bmadihm/application/artifact/ApprovalService.java existe encore ; retiré avec la chaîne de preuve.

### adr-018 · Le vault se lit par les scripts d'agf-method, appelés comme processus ; le frontmatter ne s'analyse que pour le rendu

- **Type :** decision
- **Porte sur :** cap-consultation, cap-navigation, cap-historique, cap-administration
- **Empêche :** Deux lectures du format du vault, l'une dans les scripts et l'autre dans le back end, qui divergent quand la méthode change.
- **Règle :** Le back end appelle uv run agf-method/scripts/<x>.py comme processus et lit son JSON (links.py incoming, resolve, overview et requirements ; resolve.py --config et --artefact ; check.py ; entries.py verdict) ; Python 3.11 et uv sont des dépendances d'exécution de l'hôte et de l'image du back end ; le frontmatter et le corps markdown ne s'analysent en Java que pour le rendu ; le texte d'un artefact n'entre jamais dans la ligne de commande, seuls des ID et des options fixes y passent ; là où aucun script n'existe (liste de tous les artefacts, entrées d'un artefact en JSON, historique git, graphe complet des liens), le back end lit les fichiers ou git lui-même À TITRE PROVISOIRE, chaque lecture est nommée ainsi dans le code, et la lacune est un feedback pour agf-method, jamais un correctif des scripts.
- **Pourquoi :** Décision 6 du cadrage [déclaré], PRD d5 ; proposition du coordinateur à partir du rapport d'analyse 03, sur la décision 5 du cadrage ; à confirmer par le product owner. Écarté : réimplémenter les règles du vault en Java. Coût : environ 0,1 s par appel, 1 s pour check.py sur 56 artefacts [mesure] (rapport 03 partie B3), d'où le cache par HEAD (adr-014). Les lacunes sont déposées dans les feedbacks du rapport d'analyse 03.
- **Depuis :** 2026-10-20
- **Décidé par :** exécution headless
- **Remplace :** aucune
- **Pas encore respectée par :** Rien n'existe encore : le code hérité indexe par JGit et SQL (bmad-ihm:backend/src/main/java/tech/bank/bmadihm/application/indexing/ArtifactIndexingService.java).

### adr-019 · L'historique git et le diff se lisent par JGit sur un clone complet ou le dossier local, et le diff s'envoie au front mot à mot

- **Type :** decision
- **Porte sur :** cap-historique
- **Empêche :** Un historique tiré d'instantanés du produit ou d'un appel à l'API d'un fournisseur, qui ne dit pas ce que git enregistre.
- **Règle :** Le back end lit avec JGit, sans jamais écrire, les commits qui touchent le fichier d'un artefact en suivant les renommages (le nom de fichier porte le slug), le contenu du fichier à deux commits, et envoie au front le diff mot à mot du texte markdown ; il montre le nom de l'auteur et la date de git tels que git les enregistre ; un vault qui n'est pas un repository git n'a aucun historique, et l'artefact reste lisible.
- **Pourquoi :** Décision 3 du cadrage [déclaré] (qui a modifié et quand) ; proposition du coordinateur à partir du rapport d'analyse 03, sur la décision 5 du cadrage ; à confirmer par le product owner. Le clone en profondeur 1 du code hérité ne voit aucun historique [observé] (rapport 03 partie A2), donc un clone complet. Rendre l'auteur sous pseudonyme est une question ouverte (architecture#q15). JGit 6.10.0 est dans le code [observé] ; FollowFilter est documenté jusqu'à JGit 6.0 sur le web, pas pour 6.10 : non vérifié ; le diff mot à mot est à écrire, JGit donne des lignes.
- **Depuis :** 2026-10-20
- **Décidé par :** exécution headless
- **Remplace :** aucune
- **Pas encore respectée par :** bmad-ihm:backend/src/main/java/tech/bank/bmadihm/adapter/out/git/GitCloneAdapter.java clone en profondeur 1 et refuse un dossier local ; à retravailler.

### adr-020 · Le journal des décisions se construit des entrées restées dans les artefacts et de product-delivery/history/, datées par le commit git qui a ajouté chaque bloc

- **Type :** decision
- **Porte sur :** cap-historique
- **Empêche :** Un journal qui date un déplacement par une valeur inventée, ou qui lit une clé d'entrée qui n'est pas unique.
- **Règle :** Le journal lit les sections Décisions et Questions ouvertes des artefacts, les adr de l'architecture et les fichiers de product-delivery/history/ ; chaque entrée est identifiée par (fichier, origine, raison, position), jamais par son seul ID ; la date d'un déplacement vient du commit git qui a ajouté le bloc à l'historique, et sans commit elle est absente ; la décision qui en remplace une est trouvée par le champ Remplace de la remplaçante ; tant que la méthode n'expose ni les entrées ni la date et l'acteur d'un déplacement, la lecture est provisoire (adr-018).
- **Pourquoi :** Décision 3 du cadrage [déclaré] ; proposition du coordinateur à partir du rapport d'analyse 03, sur la décision 5 du cadrage ; à confirmer par le product owner. [observé] la date d'un déplacement et son acteur ne sont pas écrits, un ID se répète dans un fichier d'historique et deux grammaires coexistent (rapport 03 partie B1) : gap déposé, pas contourné par une convention propre au produit.
- **Depuis :** 2026-10-20
- **Décidé par :** exécution headless
- **Remplace :** aucune
- **Pas encore respectée par :** aucun

### adr-021 · Les statuts, les types et les champs de lien viennent des définitions de type ; le back end envoie au front un type, un statut, une famille et des liens typés

- **Type :** decision
- **Porte sur :** cap-consultation, cap-navigation
- **Empêche :** Une liste de statuts ou de types écrite en dur dans le front et dans le back end, qui diverge de la méthode, ou deux couleurs pour le même statut.
- **Règle :** Les statuts, les transitions et les champs de lien d'un type se lisent par resolve.py --artefact <type>, jamais en dur ; le contrat entre le back end et le front porte pour un artefact : son type, son statut, sa famille de pastille, ses champs de lien typés ; la famille est une des six du design (à venir : draft, new, proposed, parked, not-measurable ; prêt : validated, ready ; actif : exploring, in-progress, active ; bloqué : blocked ; terminé : done ; retiré : retired, dropped), calculée par le back end à partir du mot du statut et la même pour tous les types ; un statut hors de cette table est envoyé sans famille et le front le montre en famille neutre, sans le cacher ; les cinq documents vivants ont pour clé leur nom de type (prd, architecture, design, experience, product-glossary), comme links.py resolve.
- **Pourquoi :** Brief de la coordination, décisions 6 et 12 [déclaré] : le design (DESIGN.md, composant cp1) a six familles là où le brief en proposait trois, et c'est le design qui fait foi ; la table du design est une [hypothèse] qui s'écarte d'une règle du design system (design#q10). Aucun script ne donne la famille : gap pour agf-method (un champ par statut dans artefact.toml). promoted, statut calculé d'une opportunity que resolve.py ne liste pas, n'a pas de famille (design#q10). Proposition du coordinateur à partir du rapport d'analyse 03, sur la décision 5 du cadrage ; à confirmer par le product owner. Remplace adr-012 : plus aucun statut de validation ni de rejet propre au produit.
- **Depuis :** 2026-10-20
- **Décidé par :** exécution headless
- **Remplace :** adr-012
- **Pas encore respectée par :** aucun

### adr-022 · Les liens sortants viennent des champs de lien du frontmatter et des citations id#dN du corps, les liens entrants de links.py incoming ; les graphes sont calculés par artefact et en un passage, mis en cache par HEAD

- **Type :** decision
- **Porte sur :** cap-navigation
- **Empêche :** Deux sens de lien calculés par deux règles différentes, ou un graphe global qui coûte un appel de script par artefact.
- **Règle :** Les liens sortants d'un artefact se lisent dans ses champs de lien typés (frontmatter, lu pour le rendu) et dans les citations id#dN de son corps ; les liens entrants sont ceux de links.py incoming ; le graphe local se calcule par artefact ; le graphe global se calcule en un seul passage sur tous les artefacts et se met en cache par HEAD ; un lien vers un ID absent est un nœud introuvable, jamais ignoré.
- **Pourquoi :** Décision 6 du cadrage [déclaré], PRD d5 ; proposition du coordinateur à partir du rapport d'analyse 03, sur la décision 5 du cadrage ; à confirmer par le product owner. links.py incoming répond pour un ID à la fois [observé] (rapport 03 partie B3), donc N appels pour tout le vault : le passage unique est provisoire, comme adr-018, jusqu'à une commande de graphe d'agf-method. La bibliothèque de graphe est une [hypothèse] écrite dans le document, pas une décision.
- **Depuis :** 2026-10-20
- **Décidé par :** exécution headless
- **Remplace :** aucune
- **Pas encore respectée par :** aucun

### adr-023 · Le vault se relit au démarrage, sur une action « actualiser » et périodiquement sur le HEAD ; aucun webhook

- **Type :** decision
- **Porte sur :** cap-administration, cap-consultation
- **Empêche :** Un cache qui sert un vault périmé sans moyen de le renouveler, ou un point d'entrée entrant à protéger.
- **Règle :** Le back end lit le HEAD du vault au démarrage, à chaque action « actualiser » de l'utilisateur et à intervalle fixe ; un HEAD différent vide le cache (adr-014) ; le back end n'expose aucun webhook et aucune route sans l'action de l'utilisateur ; l'intervalle est une valeur de configuration.
- **Pourquoi :** Proposition du coordinateur à partir du rapport d'analyse 03, sur la décision 5 du cadrage ; à confirmer par le product owner. Écarté : le webhook signé et la relève à 15 minutes du code hérité, qui servaient la synchronisation en 30 secondes d'une chaîne de preuve (bmad-ihm:backend/src/main/java/tech/bank/bmadihm/application/sync/GitPollingScheduler.java). Remplace adr-011.
- **Depuis :** 2026-10-20
- **Décidé par :** exécution headless
- **Remplace :** adr-011
- **Pas encore respectée par :** bmad-ihm:backend/src/main/java/tech/bank/bmadihm/adapter/in/web/webhook/GitWebhookController.java existe encore ; retiré avec adr-014.

### adr-024 · Aucune authentification dans la première livraison : usage local ou d'une seule équipe

- **Type :** decision
- **Porte sur :** cap-acces, cap-nfr
- **Empêche :** Une authentification locale de secours, ou un déploiement partagé mis en service sans décision d'accès.
- **Règle :** Le back end n'authentifie personne et ne garde ni session ni rôle ; il n'écoute que l'adresse locale par défaut ; un déploiement partagé exige d'abord une décision d'architecture sur l'accès (architecture#q17).
- **Pourquoi :** Proposition du coordinateur à partir du rapport d'analyse 03, sur la décision 5 du cadrage ; à confirmer par le product owner. Écarté : garder Ping Identity et les quatre rôles, dont le back end hérité ne démarre pas sans variables d'annuaire (rapport 03 partie A4). Remplace adr-010. La contrainte ck:7-securite#7-6-oidc-oauth2 régit l'OIDC quand il y en a un ; sans authentification elle ne s'applique pas encore.
- **Depuis :** 2026-10-20
- **Décidé par :** exécution headless
- **Remplace :** adr-010
- **Pas encore respectée par :** bmad-ihm:backend/src/main/java/tech/bank/bmadihm/adapter/in/web/auth/SecurityConfig.java existe encore ; retiré avec adr-014.

### adr-025 · Angular Material est retiré par étapes, le CDK reste pour le comportement, et les composants visibles s'écrivent avec les classes du design system

- **Type :** decision
- **Porte sur :** cap-consultation, cap-navigation, cap-historique
- **Empêche :** Deux systèmes de composants et de tokens dans le même front, ou un composant visible qui reprend l'ombre, le rayon ou l'icône de Material contre le design.
- **Règle :** Les composants visibles sont écrits à partir des classes du design system « Agentic Factory » ; l'Angular CDK reste pour le comportement (overlay, a11y, défilement, mise en page, portal) ; un fichier de tokens du design system s'ajoute et les noms Material 3 actuels deviennent une couche d'alias jusqu'au renommage des fichiers qui les consomment ; les icônes passent à un jeu de traits proche de Lucide ; les polices du design system sont servies par le front sous public/fonts/ avec leurs fichiers de licence ; Angular Material se retire écran par écran, chaque écran réécrit n'en dépend plus.
- **Pourquoi :** Option B du rapport d'analyse 07a, proposée par la coordination ; à confirmer par le product owner. Écartés : thémer Material (l'option A, une longue traîne : ombres, rayons de 28 px, formulaires) et se passer aussi du CDK (l'option C, accessibilité à réécrire). Les licences de Bricolage Grotesque et de Hanken Grotesk sont non vérifiées tant que les fichiers ne sont pas obtenus (architecture#q20). Exception au design system de l'entreprise : voir le PRD d6.
- **Depuis :** 2026-10-20
- **Décidé par :** exécution headless
- **Remplace :** aucune
- **Pas encore respectée par :** bmad-ihm:frontend/src/styles/tokens/ porte les noms Material 3, bmad-ihm:frontend/public/fonts/ n'a ni Bricolage Grotesque ni Hanken Grotesk ; mise en conformité par écran.

## Conventions

| Sujet | Convention |
|---|---|
| Nommage (entités, fichiers, interfaces, événements) | Ports en `...Port` sous `domain/port/inbound` et `domain/port/outbound`, adapters en `...Adapter` `[ADOPTÉ]` (`bmad-ihm:backend/src/main/java/tech/bank/bmadihm/domain/port/`). Un artefact s'adresse par son ID (`ftr-002`), un document vivant par son nom de type (`prd`, `architecture`, `design`, `experience`, `product-glossary`) `[hypothèse]` (`adr-021`, `architecture#q19`). |
| Données et formats (identifiants, dates, erreurs, enveloppes) | Erreurs HTTP en `application/problem+json` `[ADOPTÉ]` (`bmad-ihm:backend/src/main/java/tech/bank/bmadihm/adapter/in/web/artifact/ArtifactExceptionHandler.java`). Préfixe `/api/v1`, ressources au pluriel en minuscules, réponse `{ "data": … }` `[hypothèse]` d'après `ck:2-architecture#2-3-conception-d-api-rest@a02aa42`. Les dates d'une entrée restent `AAAA-MM-JJ` comme la méthode les écrit ; celles de git gardent le fuseau que git enregistre ; le format affiché est une question du design (`experience#q20`). |
| État et transverse (mutation, erreurs, journalisation, configuration, authentification) | Aucune mutation : seules les lectures et l'action « actualiser » (`adr-023`). Un script d'agf-method échoue ou dépasse son délai : l'API répond une erreur nommant le vault et la commande, jamais les artefacts d'un autre vault (`req-028#ac3`). Aucun secret dans la configuration commitée ; le chemin d'un vault est une propriété du back end `[hypothèse]`. |

## Contrats

Le contrat HTTP est le code des controllers : le back end hérité n'a aucun fichier OpenAPI `[observé]` (`bmad-ihm:backend/pom.xml`). Les routes ci-dessous sont à créer `[hypothèse]`  ; les noms et les formes sont fixés par les requirements cités, pas par le code.

| Contrat | Type | Propriétaire | Emplacement |
|---|---|---|---|
| `GET /api/v1/vaults` : les vaults configurés par leur nom, et lesquels ne s'ouvrent pas (`req-028`) ; `GET /api/v1/vaults/{vault}/repositories` : nom, remote sans credential, branche (`req-027`) | API | back end | `bmad-ihm:backend/src/main/java/tech/bank/bmadihm/adapter/in/web/` |
| `GET /api/v1/vaults/{vault}/artifacts` : liste (clé, type, titre, statut, famille, fichier source ; `req-015`, `req-019`) ; `GET /api/v1/vaults/{vault}/overview` : comptes par type et par statut (`req-030`) | API | back end | `bmad-ihm:backend/src/main/java/tech/bank/bmadihm/adapter/in/web/artifact/` |
| `GET /api/v1/vaults/{vault}/artifacts/{key}` : frontmatter typé, corps markdown, statut, famille (`req-016`, `req-017`, `req-018`) ; `…/links` : liens sortants et entrants (`req-020`, `req-021`) | API | back end | `bmad-ihm:backend/src/main/java/tech/bank/bmadihm/adapter/in/web/artifact/` |
| `GET …/artifacts/{key}/graph` et `GET /api/v1/vaults/{vault}/graph` : nœuds et liens, nœud introuvable compris (`req-022`, `req-023`) | API | back end | `bmad-ihm:backend/src/main/java/tech/bank/bmadihm/adapter/in/web/artifact/` |
| `GET …/artifacts/{key}/history` ; `GET …/artifacts/{key}/diff?from=&to=` : diff mot à mot (`req-024`, `req-025`) ; `GET /api/v1/vaults/{vault}/decisions` : journal (`req-026`) | API | back end | `bmad-ihm:backend/src/main/java/tech/bank/bmadihm/adapter/in/web/artifact/` |
| `POST /api/v1/vaults/{vault}/refresh` : relit le HEAD et vide le cache (`adr-023`) | API | back end | `bmad-ihm:backend/src/main/java/tech/bank/bmadihm/adapter/in/web/` |
| Sorties JSON de `links.py`, `resolve.py`, `check.py`, `entries.py verdict` | données | agf-method (le back end ne les écrit pas) | `agf-method/scripts/` du vault ; formes à garder stables, lacunes en feedback (`adr-018`) |

## Pile technique

Versions lues dans les fichiers de build du code (`bmad-ihm:backend/pom.xml`, `bmad-ihm:frontend/package.json`, `bmad-ihm:frontend/Dockerfile`, `bmad-ihm:backend/Dockerfile`) ; le code en reste propriétaire. Retirés par `adr-014` : PostgreSQL 16, Flyway, Spring Vault 3.1.3, AWS SDK S3 2.25.33, Bouncy Castle 1.78.1, Resilience4j 2.3.0, Bucket4j 8.14.0, HashiCorp Vault, Terraform.

| Nom | Version |
|---|---|
| Java | 21 |
| Spring Boot | 3.5.3 |
| JGit | 6.10.0 (non vérifié pour le suivi des renommages, `adr-019`) |
| Caffeine | version gérée par Spring Boot 3.5.3 (cache par HEAD) |
| ArchUnit | 1.4.1 |
| Maven (image de build) | 3.9 |
| Angular, Angular CDK | 20.3, 20.2 (Angular Material 20.2 jusqu'à son retrait, `adr-025`) |
| TypeScript | 5.9 |
| marked (rendu du markdown) | 15.0 |
| Node.js (image de build) | 22 |
| Python et uv (hôte et image du back end) | Python 3.11 ou plus, déclaré par les scripts (`agf-method/scripts/links.py`) ; uv : version non fixée |

La bibliothèque de graphe n'est pas choisie : le code n'en a aucune `[observé]` et elle est une `[hypothèse]` à trancher à la première feature de graphe, sur ce que le design demande (nœud en `radius-sm`, trait de `stroke`, `design#q11`, `design#q12`).

## Repositories

| Repository | Rôle | Contenu |
|---|---|---|
| `bmad-ihm` | back end et front end (mono-repository) | Le back end Spring Boot, le front Angular, et, tant qu'ils ne sont pas retirés, le code de la chaîne de preuve de BMAD-IHM, ses migrations et son infrastructure (`adr-014`) ; le repository garde son nom. |

## Structure et déploiement

```mermaid
flowchart TB
  nav["Navigateur"] --> web["Front Angular"]
  web -->|"/api"| be["Back end Spring Boot"]
  be -->|"uv run, processus"| scripts["Scripts d'agf-method du vault"]
  be -->|"JGit, lecture"| git[("Vault : dossier avec .git")]
  scripts --> git
  be --> cache["Cache en mémoire, clé par HEAD"]
```

Exécution locale `[hypothèse]` : `ng serve` pour le front (proxy de `/api` vers le port 8080, `bmad-ihm:frontend/proxy.conf.json`, dont les routes `/oauth2` et `/login` tombent avec `adr-024`) et le jar Spring Boot pour le back end, avec une propriété qui donne le dossier du vault (une liste de dossiers pour plusieurs vaults), Java 21, Node 22 et `uv` avec Python 3.11 présents sur la machine.
Le back end hérité ne démarre pas sans variables d'annuaire `[observé]` (`bmad-ihm:backend/src/main/resources/application.yml`) : elles tombent avec `adr-024`.
L'image du back end n'a ni shell ni Python (`bmad-ihm:backend/Dockerfile`, image d'exécution minimale d'après `bmad-ihm:backend/pom.xml`) : `adr-018` impose Python et `uv` dans l'image, donc une image à revoir avant tout déploiement partagé (`architecture#q17`).
Aucun environnement, aucune infrastructure et aucune supervision ne sont décidés pour la première livraison, qui tourne en local (voir « Reporté »).

## Carte capabilities → architecture

Les capabilities `retired` (validation, demandes de modification, journal, audit, données personnelles) ne sont pas reprises ici.
Les emplacements des capabilities non retirées sont à créer `[hypothèse]`.

| Capability ou zone | Vit dans | Régie par |
|---|---|---|
| `cap-acces` | `bmad-ihm:backend/src/main/java/tech/bank/bmadihm/adapter/in/web/` | `adr-024` |
| `cap-administration` | `bmad-ihm:backend/src/main/java/tech/bank/bmadihm/adapter/in/web/` | `adr-014`, `adr-018`, `adr-023` |
| `cap-consultation` | `bmad-ihm:backend/src/main/java/tech/bank/bmadihm/application/artifact/` | `adr-018`, `adr-021`, `adr-025` |
| `cap-navigation` | `bmad-ihm:backend/src/main/java/tech/bank/bmadihm/application/artifact/` | `adr-018`, `adr-022`, `adr-025` |
| `cap-historique` | `bmad-ihm:backend/src/main/java/tech/bank/bmadihm/adapter/out/git/` | `adr-019`, `adr-020` |
| `cap-super-agent` | aucune : hors de la première livraison | `architecture#q16` |
| `cap-nfr` | transverse | conventions, `adr-013`, `adr-014`, `adr-024` |

## Reporté

- La discussion avec le super agent : hors de la première feature (`prd#d7`) ; à décider quand le runtime est tranché (`architecture#q16`).
- L'authentification et les rôles : inutiles en local ; à décider avant tout déploiement partagé (`architecture#q17`).
- La recherche à grande échelle : la liste se filtre en mémoire sur le cache ; à décider au-delà de quelques milliers d'artefacts `[hypothèse]`.
- Le clonage d'un vault distant par le produit, avec l'authentification d'un remote privé : la première livraison lit un dossier qui existe déjà ; à décider quand un vault n'est pas sur la machine du back end.
- La supervision, les traces et les logs : à décider avec le déploiement partagé.
- Un cache externe : inutile pour un vault lu par une équipe ; à décider si plusieurs instances du back end le partagent.

## Questions ouvertes

- **q1** · 2026-10-20 · open · Le test d'architecture doit-il garder plus que la règle du domaine, et quels noms de paquets garder ? Aujourd'hui le seul test de dépendance ne garde que le domaine (bmad-ihm:backend/src/test/java/tech/bank/bmadihm/architecture/HexagonalArchitectureTest.java), des services d'application importent des classes d'adapter, et le planning et la contrainte ck:2-architecture#2-1-architecture-hexagonale-java@4853a77 nomment la couche externe infrastructure là où le code a adapter/in et adapter/out. La question du JDBC direct tombe avec la base (adr-014).
  - Posée par : exécution headless
  - Responsable : sponsor
  - Bloquante : non
  - À revoir le : 2026-11-20
- **q12** · 2026-10-20 · open · Quelle est la politique de montée de version des composants épinglés ? Le planning note que le support open source de Spring Boot 3.5 s'arrête le 2026-06-30 et celui d'Angular 20 le 2026-11-28 (bmad-ihm:_bmad-output/planning-artifacts/architecture.md, section Starter Template Evaluation, 2026-05-10) ; le code épingle Spring Boot 3.5.3 et Angular 20.3.26 (bmad-ihm:backend/pom.xml, bmad-ihm:frontend/package-lock.json). Ces dates n'ont pas pu être revérifiées sur le web dans cette exécution (non vérifié).
  - Posée par : exécution headless
  - Responsable : sponsor
  - Bloquante : non
  - À revoir le : 2026-11-20
- **q14** · 2026-10-20 · open · Garder Angular 20, Spring Boot 3.5 et Java 21 est-il une exception aux contraintes d'entreprise, et faut-il l'écrire comme telle ? La contrainte ck:6-developpement-frontend-angular@7599d1c donne Angular 19.x, TypeScript 5.8 et Node 24, et ck:3-developpement-backend-java#3-1-stack-technique@636d758 donne Java 25 et Spring Boot 4.x ; le code a Angular 20.3, TypeScript 5.9, Java 21 et Spring Boot 3.5.3 (bmad-ihm:frontend/package.json, bmad-ihm:backend/pom.xml) et le cadrage garde ce socle « pour l'instant » [déclaré]. Aucune décision de type exception n'est écrite : la date de revue et le risque sont à donner par le product owner.
  - Posée par : exécution headless
  - Responsable : product owner d'agf-studio
  - Bloquante : non
  - À revoir le : 2026-11-20
- **q15** · 2026-10-20 · open · Le nom de l'auteur d'une modification s'affiche-t-il tel que git l'enregistre, sous pseudonyme ou remplacé par un rôle ? Le cadrage veut voir « qui a modifié et quand » [déclaré] ; la méthode écrit les personnes par rôle dans le vault et ne pseudonymise que ses logs (rapport d'analyse 03, partie B2), et les commits d'un vault portent la même identité quel que soit l'agent. adr-019 montre le nom de git tel quel en attendant la réponse [hypothèse].
  - Posée par : exécution headless
  - Responsable : product owner d'agf-studio
  - Bloquante : non
  - À revoir le : 2026-11-20
- **q16** · 2026-10-20 · open · Quel runtime pour la discussion avec le super agent : Claude Agent SDK, Copilot SDK ou proxy LiteLLM de l'entreprise (prd#q10) ? Les skills de la méthode ne tournent aujourd'hui que dans Claude Code ou Copilot (agf-method/help/agents.md), ce qui contraint le choix : un runtime qui ne les charge pas ne ferait pas agir le super agent sur un artefact. La discussion est hors de la première feature (prd#d7) ; aucun composant n'est prévu pour elle dans cette architecture.
  - Posée par : exécution headless
  - Responsable : Architect
  - Bloquante : non
  - À revoir le : 2026-11-20
- **q17** · 2026-10-20 · open · Quelle décision d'accès faut-il avant un déploiement partagé ? adr-024 laisse la première livraison sans authentification, pour un usage local ou d'une seule équipe ; le PRD ne dit pas si agf-studio tourne dans le réseau de l'entreprise (prd#q11), et la contrainte ck:7-securite#7-6-oidc-oauth2@6630f5f impose Authorization Code avec PKCE dès qu'il y a un OIDC.
  - Posée par : exécution headless
  - Responsable : product owner d'agf-studio
  - Bloquante : non
  - À revoir le : 2026-11-20
- **q18** · 2026-10-20 · open · adr-005, adr-006 et adr-008 sont-elles remplacées ? Elles décrivent la revue de gouvernance après merge, l'écriture limitée à un commentaire de commit et les demandes de modification natives de la chaîne de preuve ; la demande de coordination ne les liste pas parmi les décisions remplacées, et elles ne régissent aucune capability active. Elles restent en place et décrivent le code hérité (bmad-ihm:backend/src/main/java/tech/bank/bmadihm/application/artifact/ApprovalService.java, bmad-ihm:backend/src/main/java/tech/bank/bmadihm/application/change/ChangeProposalService.java) ; adr-006 reste vraie par sa borne, puisque adr-019 n'écrit jamais dans git.
  - Posée par : exécution headless
  - Responsable : Architect
  - Bloquante : non
  - À revoir le : 2026-11-20
- **q19** · 2026-10-20 · open · Les artefacts s'adressent-ils par leur ID dans les URI de l'API, malgré la contrainte ck:2-architecture#2-3-conception-d-api-rest@a02aa42 qui veut des identifiants techniques (UUID) et jamais d'identifiant fonctionnel ? Le vault n'a pas d'UUID : l'identité d'un artefact est son ID (ftr-002, req-014) et les cinq documents vivants n'ont que leur nom de type. Les conventions de l'API (enveloppe data, format d'erreur, pagination, documentation OpenAPI) sont une [hypothèse] tant que cette question et celle des conventions ne sont pas tranchées.
  - Posée par : exécution headless
  - Responsable : Architect
  - Bloquante : non
  - À revoir le : 2026-11-20
- **q20** · 2026-10-20 · open · Quelle est la licence de Bricolage Grotesque et de Hanken Grotesk, et comment le front obtient-il leurs fichiers (design#q18) ? La copie du design system ne contient ni les fichiers ni la licence ; JetBrains Mono est sous SIL OFL 1.1 [observé] (bmad-ihm:frontend/public/fonts/LICENSE-JetBrainsMono-OFL.txt). Non vérifié tant que les fichiers ne sont pas obtenus et leurs licences lues.
  - Posée par : exécution headless
  - Responsable : product owner d'agf-studio
  - Bloquante : non
  - À revoir le : 2026-11-20
