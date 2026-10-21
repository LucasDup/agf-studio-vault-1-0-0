---
type: architecture
title: Architecture d'agf-studio
status: draft
template_version: 4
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

## Décisions

`adr-001` à `adr-012` décrivent la chaîne de preuve de BMAD-IHM et ne sont pas réécrites ; le script n'envoie pas un adr remplacé à l'historique et le gabarit n'a pas de marque sur le bloc : la décision qui remplace dit `Remplace`, et la liste ci-dessous fait foi.
Remplacées : `adr-001` par `adr-014`, elle-même remplacée par `adr-027` ; `adr-002` par `adr-015` ; `adr-003` par `adr-016` ; `adr-005` par `adr-028` ; `adr-006` par `adr-030` ; `adr-008` par `adr-029` ; `adr-009` par `adr-017` ; `adr-010` par `adr-024` ; `adr-011` par `adr-023` ; `adr-012` par `adr-021`, elle-même remplacée par `adr-035` ; `adr-020` par `adr-034` ; `adr-022` par `adr-031` ; `adr-026` par `adr-036` ; `adr-017` par `adr-042` ; `adr-024` par `adr-041` ; `adr-027` par `adr-038` ; `adr-030` par `adr-044`, elle-même remplacée par `adr-048` ; `adr-033` par `adr-043` ; `adr-039` par `adr-046` ; `adr-040` par `adr-052` ; `adr-059` par `adr-063` ; `adr-045` par `adr-047` ; `adr-061` par `adr-062` (renvois de questions corrigés) ; `adr-004` et `adr-007` l'étaient déjà par `adr-005` et `adr-008`.
`adr-037` à `adr-052` installent la plateforme agentique (`prd#d12`) ; `adr-046` à `adr-052` viennent de la revue de l'architecture du 2026-10-20 ; `adr-053` à `adr-057` viennent de la revue du MVP du 2026-10-20 (deux tranches, `prd#d32`).
`adr-032` est une exception au standard d'entreprise, `adr-057` une exception à la règle de l'umbrella sur les mécanismes en double ; `adr-033` complète `adr-018` et `adr-024` sans les remplacer ; `adr-053` fait d'`adr-024` le profil local et d'`adr-041` le profil partagé.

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

### adr-026 · Le contrat HTTP est un fichier OpenAPI du repository bmad-ihm, écrit avant les controllers et le client du front

- **Type :** decision
- **Porte sur :** all
- **Empêche :** Un back end et un front construits séparément qui lisent deux formes différentes pour le diff, les graphes, l'historique ou le journal des décisions.
- **Règle :** Le contrat de l'API est le fichier bmad-ihm:contracts/openapi.yaml (chemin prévu, il n'existe pas encore [hypothèse]) ; il est écrit et relu avant les controllers et avant le client du front, et une route absente du fichier n'est pas construite ; il fixe pour chaque route le nom, les paramètres, la forme de la réponse et la forme de l'erreur, dont le diff (des segments de genre added, removed ou kept avec leur texte), le graphe (des nœuds avec clé, type, statut et titre, des liens avec source, cible et champ), l'historique (des commits avec identifiant, date, auteur et objet) et le journal des décisions (des entrées avec artefact d'origine, genre, ID, date, état ou raison, texte, rôle et décision remplacée) ; le fichier est le seul endroit où la forme se lit.
- **Pourquoi :** Revue 08r, constat 1 (aucun requirement ne fixe une forme JSON ; le code hérité n'a pas de fichier OpenAPI, bmad-ihm:backend/pom.xml) ; décision de la demande de coordination, à confirmer par le product owner. Écarté : laisser le code des controllers faire le contrat, que check.py ne lit pas. La contrainte ck:2-architecture#2-3-conception-d-api-rest@a02aa42 demande une documentation OpenAPI.
- **Depuis :** 2026-10-20
- **Décidé par :** exécution headless
- **Remplace :** aucune
- **Pas encore respectée par :** Le fichier n'existe pas ; il s'écrit avant la première route.

### adr-027 · Le cache en mémoire est clé par le HEAD git et l'état du dossier de travail, revérifié à chaque ouverture ; aucune base ; le vault se lit dans un dossier local

- **Type :** decision
- **Porte sur :** all
- **Empêche :** Une page plus ancienne que les fichiers du vault, ou une page qui mêle des frontmatters en cache et des liens frais des scripts.
- **Règle :** Le back end ne persiste rien ; dans la première livraison le vault se lit dans un dossier local seulement (le clone persistant est reporté) ; le cache en mémoire est clé par le HEAD git plus un condensat de l'état du dossier de travail (git status --porcelain) quand le dossier est un repository, et par un condensat des dates de modification sous product-knowledge/ et product-delivery/ quand il n'en est pas un ; chaque ouverture de page revérifie la clé, donc une page n'est jamais plus ancienne que les fichiers ; l'action « actualiser » ne fait que forcer le recalcul ; PostgreSQL, Flyway, Spring Session JDBC, JPA, HashiCorp Vault, S3 WORM, Bouncy Castle, Ping Identity OIDC, Resilience4j et Bucket4j restent hors des dépendances.
- **Pourquoi :** Revue 08r, constats 2, 6 et 13 ; décision de la demande de coordination, à confirmer par le product owner. Les agents écrivent sans committer, donc un cache clé par le seul HEAD sert des pages périmées et contredit req-021#ac2 et req-027#ac3 ; un vault sans git n'a pas de HEAD ; un clone persistant est reporté et ne peut pas rester dans la règle. Écarté : garder la relève périodique seule (adr-023). Remplace adr-014.
- **Depuis :** 2026-10-20
- **Décidé par :** exécution headless
- **Remplace :** adr-014
- **Pas encore respectée par :** Le code hérité garde ses dépendances jusqu'au retrait (bmad-ihm:backend/pom.xml) ; aucun cache n'existe encore.

### adr-028 · Le produit n'approuve ni ne rejette rien et ne tient aucune revue de gouvernance ni statut de rejet

- **Type :** decision
- **Porte sur :** all
- **Empêche :** Une revue de gouvernance ou un statut propre au produit qui contredit le statut écrit dans l'artefact.
- **Règle :** Le produit ne tient ni revue de gouvernance, ni statut de rejet (status_override), ni miroir de commentaire de commit ; il n'écrit aucun état d'artefact ; la règle d'adr-017 s'applique à ces cas.
- **Pourquoi :** Décision 3 du cadrage [déclaré] (2026-10-20) : la validation à quatre yeux n'est plus la direction du produit ; revue 08r, constat 3 (adr-005 contredit adr-017) ; décision de la demande de coordination, à confirmer par le product owner. Remplace adr-005.
- **Depuis :** 2026-10-20
- **Décidé par :** exécution headless
- **Remplace :** adr-005
- **Pas encore respectée par :** bmad-ihm:backend/src/main/java/tech/bank/bmadihm/application/artifact/RejectionService.java existe encore ; retiré avec la chaîne de preuve.

### adr-029 · Aucune demande de modification n'est tenue par le produit, ni en base ni dans git

- **Type :** decision
- **Porte sur :** all
- **Empêche :** Un objet de demande de modification natif qui exige une table que le produit n'a plus.
- **Règle :** Le produit ne crée, ne tient ni ne projette aucune demande de modification ; aucun code de application/change n'est repris.
- **Pourquoi :** Décision 3 du cadrage [déclaré] : les demandes de modification ne sont plus la direction du produit ; revue 08r, constat 3 (adr-008 contredit adr-014 et adr-017) ; décision de la demande de coordination, à confirmer par le product owner. Remplace adr-008.
- **Depuis :** 2026-10-20
- **Décidé par :** exécution headless
- **Remplace :** adr-008
- **Pas encore respectée par :** bmad-ihm:backend/src/main/java/tech/bank/bmadihm/application/change/ChangeProposalService.java existe encore ; retiré avec la chaîne de preuve.

### adr-030 · Le produit n'écrit jamais dans un repository, ni commentaire ni fichier, et ne demande aucune permission d'écriture au fournisseur git

- **Type :** decision
- **Porte sur :** all
- **Empêche :** Un glissement vers l'écriture dans le repository du vault ou du code, ou une permission d'écriture réclamée à GitHub.
- **Règle :** Aucun adapter n'appelle un endpoint qui écrit un contenu, une référence, un commit ou un commentaire ; JGit ne sert qu'en lecture ; le produit ne demande aucune permission d'écriture (Contents: Write) à un fournisseur git ; le test qui garde l'écriture reste en CI et se resserre à cette règle.
- **Pourquoi :** Décision 3 du cadrage [déclaré] et PRD (périmètre : vue en lecture) ; revue 08r, constat 3 (adr-006 autorise un commentaire de commit, ce que Conventions « Aucune mutation » contredit) ; décision de la demande de coordination, à confirmer par le product owner. Remplace adr-006.
- **Depuis :** 2026-10-20
- **Décidé par :** exécution headless
- **Remplace :** adr-006
- **Pas encore respectée par :** bmad-ihm:backend/src/test/java/tech/bank/bmadihm/architecture/GitWriteScopeRestrictionTest.java garde encore l'écriture d'un commentaire de commit ; à resserrer.

### adr-031 · Les liens sont les champs de lien typés seulement ; une mention d'ID dans un corps n'est pas un lien

- **Type :** decision
- **Porte sur :** cap-navigation
- **Empêche :** Un lien sortant qui n'a pas de lien entrant en face, et deux graphes qui se contredisent selon le côté qui construit l'arête.
- **Règle :** Un lien est un champ de lien typé du frontmatter ; les citations id#dN du corps ne sont pas des liens et ne s'affichent pas comme tels ; les liens sortants se lisent dans les champs que resolve.py --artefact <type> nomme, les liens entrants viennent de links.py incoming ; le graphe local se calcule par artefact ; le graphe global se calcule par N appels de links.py incoming en parallèle borné, une seule fois par clé de cache (adr-027) ; un lien vers un ID absent est un nœud introuvable.
- **Pourquoi :** La règle de la méthode : les liens sont des champs de lien, écrits du côté qui dépend (agf-method/help/artefacts.md [document]) ; revue 08r, constats 4 et 8 ; décision de la demande de coordination, à confirmer par le product owner, qui répond à cap-navigation#q1. Écarté : un second lecteur des liens en Java, que adr-018 interdit. Remplace adr-022.
- **Depuis :** 2026-10-20
- **Décidé par :** exécution headless
- **Remplace :** adr-022
- **Pas encore respectée par :** aucun

### adr-032 · Exception : le socle garde Java 21, Spring Boot 3.5.3 et Angular 20.3 contre les standards d'entreprise

- **Type :** exception
- **Porte sur :** all
- **Empêche :** Un écart au standard d'entreprise sans enregistrement, sans risque dit ni date de revue.
- **Règle :** Le produit garde Java 21, Spring Boot 3.5.3 et Angular 20.3 (adr-013) ; aucune montée de version n'est faite sans décision, et aucun déploiement partagé n'est fait avant la revue de cette exception.
- **Pourquoi :** Décision 5 du cadrage [déclaré] : Angular et Spring Boot sont conservés « pour l'instant » ; revue 08r, constat 5 ; décision de la demande de coordination, à confirmer par le product owner. Standards non suivis : ck:3-developpement-backend-java#3-1-stack-technique@636d758 (Java 25, « aucune alternative acceptée », Spring Boot 4.x) et ck:6-developpement-frontend-angular@7599d1c (Angular 19.x). Remplace la question architecture#q14.
- **Depuis :** 2026-10-20
- **Décidé par :** exécution headless
- **Remplace :** aucune
- **Pas encore respectée par :** aucun
- **Portée de l'exception :** Les versions Java 21, Spring Boot 3.5.3 et Angular 20.3 du repository bmad-ihm, contre Java 25 et Spring Boot 4.x (ck:3-developpement-backend-java#3-1-stack-technique@636d758) et Angular 19.x (ck:6-developpement-frontend-angular@7599d1c).
- **Risque et parades :** Fin du support open source de Spring Boot 3.5 (2026-06-30) et d'Angular 20 (2026-11-28) selon le document de planning de BMAD-IHM, dates non vérifiées sur le web ; parades : pas de déploiement partagé, revue avant la première feature construite, politique de montée de version décidée par le product owner. Responsable : product owner d'agf-studio.
- **À revoir avant le :** 2026-11-15

### adr-033 · Les appels de scripts sont bornés et validés avant tout processus, et le back end n'écoute que 127.0.0.1

- **Type :** decision
- **Porte sur :** cap-acces, cap-administration, cap-consultation, cap-navigation, cap-historique, cap-nfr
- **Empêche :** Un ID ou un nom de vault de l'URL qui devient une option ou un chemin d'une ligne de commande, un back end ouvert sur toutes les interfaces, ou des processus sans borne.
- **Règle :** Chaque {vault} et chaque {key} d'une route est validé avant qu'un processus ne démarre : le vault contre la liste configurée, la clé contre la forme d'ID de la méthode (<trigramme>-<nnn>) ou un nom de type de document vivant ; rien de ce que l'utilisateur fournit ne devient une option (--…) ; le back end fixe server.address=127.0.0.1 dans sa propre configuration dans la première livraison ; chaque appel de script a une limite de 10 secondes [hypothèse] (le chiffre de req-028#ac5) et un pool de processus borné ; Python 3.12 et uv 0.13 sont fixés pour l'hôte et l'image [hypothèse à vérifier dans l'image] ; cette décision complète adr-018 et adr-024 sans les remplacer.
- **Pourquoi :** Revue 08r, constats 7 et 12 ; décision de la demande de coordination, à confirmer par le product owner. uv 0.13.3 est celui de la machine de développement [observé], les scripts exigent Python 3.11 ou plus (agf-method/scripts/links.py) ; un démarrage à froid dans l'image n'est pas mesuré.
- **Depuis :** 2026-10-20
- **Décidé par :** exécution headless
- **Remplace :** aucune
- **Pas encore respectée par :** bmad-ihm:backend/src/main/resources/application.yml ne fixe que server.port, donc le back end écoute sur toutes les interfaces ; aucune validation d'ID ni de pool n'existe encore.

### adr-034 · Le journal des décisions lit les entrées des artefacts et de product-delivery/history/, trié par la date de l'entrée

- **Type :** decision
- **Porte sur :** cap-historique
- **Empêche :** Un journal trié par une date que le requirement ne donne pas, ou qui lit plus de sources que lui.
- **Règle :** Les sources sont les entrées restées dans les artefacts et les fichiers de product-delivery/history/ (req-026) ; les adr de l'architecture sont une extension [hypothèse] à confirmer ; la date affichée et triée est la date écrite dans l'entrée ; la date du commit git qui a ajouté le bloc à l'historique est une colonne en plus quand elle est connue ; une entrée est identifiée par (fichier, origine, raison, position), jamais par son seul ID ; la lecture est provisoire tant que la méthode n'expose ni les entrées ni la date d'un déplacement (adr-018).
- **Pourquoi :** Revue 08r, constat 9 : adr-020 triait par la date du commit, req-026#ac1 et ac2 par la date de l'entrée ; décision de la demande de coordination, à confirmer par le product owner. Remplace adr-020.
- **Depuis :** 2026-10-20
- **Décidé par :** exécution headless
- **Remplace :** adr-020
- **Pas encore respectée par :** aucun

### adr-035 · Statuts, types et champs de lien viennent de resolve.py --artefact ; la famille de pastille est calculée par le back end d'après le design

- **Type :** decision
- **Porte sur :** cap-consultation, cap-navigation
- **Empêche :** Une liste de statuts ou de types écrite en dur, ou deux couleurs pour le même statut.
- **Règle :** Les statuts, les transitions et les champs de lien d'un type se lisent par resolve.py --artefact <type>, jamais en dur, le résultat étant mis en cache car il est fixe par type ; le back end envoie un type, un statut, une famille et des liens typés ; la famille est calculée par le back end d'après la table du design (design#cp1) et la même pour tous les types ; un statut hors de la table est envoyé sans famille et le front le montre en famille neutre ; les cinq documents vivants ont pour clé leur nom de type (prd, architecture, design, experience, product-glossary).
- **Pourquoi :** Revue 08r, constats 14 et 19 ; la table des familles est du design [document] (product-knowledge/DESIGN.md), elle-même une [hypothèse] contre une règle du design system (design#q10), et n'est pas répétée ici ; aucun script ne donne la famille (gap pour agf-method) ; décision de la demande de coordination, à confirmer par le product owner. Remplace adr-021.
- **Depuis :** 2026-10-20
- **Décidé par :** exécution headless
- **Remplace :** adr-021
- **Pas encore respectée par :** aucun

### adr-036 · Le contrat d'une feature s'écrit d'abord dans son dossier contracts/, puis est copié dans bmad-ihm:contracts/openapi.yaml par la première story ; chaque feature qui change des routes écrit son propre fichier

- **Type :** decision
- **Porte sur :** all
- **Empêche :** Un fichier OpenAPI du code qui n'existe pas quand la feature est spécifiée, ou une feature qui change une route sans écrire le changement.
- **Règle :** Le fichier de contrat d'une feature, un par contrat dans le dossier contracts/ de la feature, est la source tant que le fichier du code n'existe pas ; la première story le copie dans bmad-ihm:contracts/openapi.yaml (chemin prévu [hypothèse]), qui devient alors la référence du contrat, comme adr-026 le dit ; une feature qui change ensuite des routes écrit ses propres fichiers, avec les seules sections changées, et le code reste la référence.
- **Pourquoi :** Proposition du coordinateur (brief 09d) [déclaré] ; à confirmer par le product owner. Le skill veut un fichier par contrat dans contracts/ de la feature et le code pour référence, alors qu'adr-026 fixait un seul fichier du code écrit avant les controllers : cette règle concilie les deux sans écrire le contrat deux fois comme référence. Remplace adr-026.
- **Depuis :** 2026-10-20
- **Décidé par :** exécution headless
- **Remplace :** adr-026
- **Pas encore respectée par :** bmad-ihm:contracts/openapi.yaml n'existe pas ; la première story de la première feature qui crée une route le crée à partir des fichiers de contracts/ de cette feature.

### adr-037 · La plateforme ajoute cinq ports à l'hexagonal : runtime d'agents, espace git, secrets, identité, mesure d'usage

- **Type :** decision
- **Porte sur :** all
- **Empêche :** Un appel au Copilot SDK, à git, au chiffrement, à GitHub ou à la base écrit directement dans un service d'application ou un contrôleur, qui lierait le domaine à une technologie.
- **Règle :** Tout accès externe nouveau passe par un port sortant défini dans le domaine ou l'application : AgentRuntimePort (sessions d'agents, Copilot SDK), SpaceRepositoryGitPort (clone, worktree, commit, fusion), SecretCipherPort (chiffrement des jetons), IdentityPort (connexion GitHub, appartenance à l'organisation et à l'habilitation), UsageEventPort (événements d'usage et conversations) ; chaque port a un seul adapter en production ; adr-013 reste la base du paradigme.
- **Pourquoi :** Règles non négociables de l'hexagonal de l'entreprise [document] (ck:2-architecture#2-1-architecture-hexagonale-java/regles-non-negociables@336af2a, règle 11 : tout accès à une ressource externe passe par un port) et réorientation en plateforme (prd#d12). Décidé avec le product owner d'agf-studio le 2026-10-20.
- **Depuis :** 2026-10-20
- **Décidé par :** Architect, avec le product owner d'agf-studio
- **Remplace :** aucune
- **Pas encore respectée par :** Aucun de ces ports n'existe encore dans bmad-ihm.

### adr-038 · L'état de la plateforme vit dans MongoDB : espaces, conversations, événements d'usage ; le vault reste la source des artefacts

- **Type :** decision
- **Porte sur :** cap-acces, cap-administration, cap-super-agent, cap-mesure-usage
- **Empêche :** Un état réparti entre fichiers, mémoire et base, ou un artefact recopié en base qui divergerait du vault.
- **Règle :** Trois agrégats, chacun un document MongoDB et une frontière transactionnelle : l'espace (trigramme, vault, repositories liés, jetons chiffrés, progression calculée), la conversation (espace, utilisateur pseudonymisé, messages, branche, état), l'événement d'usage ; aucun artefact du vault n'est copié en base, il se lit dans le vault par les scripts d'agf-method (adr-018) ; MongoDB tourne en conteneur en local et sur MongoDB Atlas sur AWS ; connexion en TLS avec vérification du certificat, avec un compte applicatif sans droit d'administration.
- **Pourquoi :** Le produit garde désormais un état (prd#d25, prd#d30, prd#d31) ; choix du product owner d'agf-studio [déclaré] (2026-10-20) : MongoDB, accès facile et le plus simple ; MongoDB Atlas est au catalogue de l'entreprise, sous réserve de l'accord de l'équipe ABD [document] (ck:4-bases-de-donnees-offre-de-service@3988ff9). Écarté : PostgreSQL (aussi au catalogue, moins naturel pour des conversations), tout garder dans git ou des fichiers (fragile pour les conversations et l'usage).
- **Depuis :** 2026-10-20
- **Décidé par :** Architect, avec le product owner d'agf-studio
- **Remplace :** adr-027
- **Pas encore respectée par :** bmad-ihm n'a aucune dépendance MongoDB ; l'accord d'ABD n'est pas obtenu.

### adr-039 · Un processus Copilot CLI par conversation, piloté par le Copilot SDK Java dans le pod du back end

- **Type :** decision
- **Porte sur :** cap-super-agent
- **Empêche :** Des conversations qui partagent un processus d'agent, et donc un jeton GitHub ou un worktree, entre deux utilisateurs.
- **Règle :** Chaque conversation ouvre sa propre session du Copilot SDK Java, avec le jeton GitHub de son utilisateur et le worktree de sa conversation comme dossier de travail ; la session ne reçoit aucun jeton d'un autre utilisateur ni d'un autre espace ; au MVP, les processus tournent dans le pod du back end. Alternative notée pour plus tard : des pods dédiés aux agents, plus isolés mais plus lourds.
- **Pourquoi :** Le Copilot SDK est en disponibilité générale depuis le 2026-06-02 et existe en Java (Maven, Gradle) [document] (github.blog, changelog du 2026-06-02) ; un client par utilisateur est le modèle recommandé par GitHub [document] (docs.github.com, Copilot SDK, GitHub OAuth) ; harnais réutilisé (prd#d13). Le chargement des agents et des skills d'agf-method reste à prouver (architecture#q24). Décidé avec le product owner d'agf-studio le 2026-10-20.
- **Depuis :** 2026-10-20
- **Décidé par :** Architect, avec le product owner d'agf-studio
- **Remplace :** aucune
- **Pas encore respectée par :** Aucun adapter du Copilot SDK dans bmad-ihm.

### adr-040 · Les jetons GitLab des espaces sont chiffrés par l'application en AES-GCM-256 et rangés dans MongoDB

- **Type :** decision
- **Porte sur :** cap-administration
- **Empêche :** Un jeton GitLab lisible en base, dans un journal ou dans une réponse de l'API.
- **Règle :** Le jeton est chiffré en AES-GCM-256 par SecretCipherPort avant d'être écrit dans le document de l'espace ; la clé vient d'une variable d'environnement, jamais d'un fichier commité ; le jeton n'est jamais renvoyé par l'API, jamais journalisé, et n'est déchiffré qu'au moment de l'appel à GitLab ; HashiCorp Vault pourra remplacer ce chiffrement si la sécurité le demande.
- **Pourquoi :** Choix du product owner d'agf-studio [déclaré] (2026-10-20), option la plus simple pour le MVP, utilisable en local. Contraintes [document] : chiffrement côté application recommandé (ck:7-securite#7-3-chiffrement-des-donnees-en-base/approche-recommandee-chiffrement-cote-client-cse@3ef49c0), secrets jamais commités, via variable d'environnement ou Vault (ck:7-securite#7-4-securite-backend-java/gestion-des-secrets@9a26e31). Écartés : Vault dès le MVP (une dépendance de plus), gestionnaire de secrets d'AWS (non documenté dans les contraintes d'entreprise, absent en local).
- **Depuis :** 2026-10-20
- **Décidé par :** Architect, avec le product owner d'agf-studio
- **Remplace :** aucune
- **Pas encore respectée par :** Aucun SecretCipherPort dans bmad-ihm.

### adr-041 · Connexion par GitHub OAuth avec les comptes gérés de l'entreprise, accès aux espaces par habilitation

- **Type :** decision
- **Porte sur :** cap-acces
- **Empêche :** Un serveur partagé ouvert sans connexion, ou un compte GitHub hors de l'entreprise qui entre dans un espace.
- **Règle :** L'utilisateur se connecte par GitHub OAuth, qui passe par le SSO de l'entreprise pour les comptes gérés ; IdentityPort vérifie l'appartenance à l'organisation GitHub de l'entreprise, puis l'habilitation agf-studio du trigramme avant d'ouvrir un espace ; le jeton GitHub reste en mémoire le temps de la session, n'est jamais écrit en base et sert aussi de licence Copilot (adr-039) ; il n'y a qu'un droit par espace au MVP.
- **Pourquoi :** Décisions du product owner d'agf-studio [déclaré] : prd#d28, prd#d29, prd#d30. La conformité au flux Authorization Code avec PKCE (ck:7-securite#7-6-oidc-oauth2@6630f5f) et la lecture de l'habilitation restent à prouver (architecture#q25, architecture#q26). Remplace l'absence d'authentification, qui ne tient pas sur un serveur partagé.
- **Depuis :** 2026-10-20
- **Décidé par :** Architect, avec le product owner d'agf-studio
- **Remplace :** adr-024
- **Pas encore respectée par :** bmad-ihm n'a pas de connexion GitHub.

### adr-042 · Les artefacts et leurs statuts ne changent que par les skills d'agf-method lancés par les agents

- **Type :** decision
- **Porte sur :** all
- **Empêche :** Deux chemins d'écriture d'un artefact, l'un par un écran d'agf-studio, l'autre par un skill, qui feraient diverger le vault des règles de la méthode.
- **Règle :** Le code propre d'agf-studio n'écrit jamais un fichier d'artefact, une entrée ou un statut ; toute écriture dans le vault vient d'un agent qui exécute un skill d'agf-method dans le worktree de sa conversation ; agf-studio orchestre (sessions, relecture, fusion) et lit le vault par les scripts d'agf-method (adr-018).
- **Pourquoi :** Réorientation en plateforme : les agents écrivent les artefacts (prd#d12, cap-super-agent) ; règle de la factory : agf-method possède le format du vault [déclaré] (prd#d5). Remplace adr-017, qui interdisait au produit de changer un statut quand il n'était qu'une vue en lecture.
- **Depuis :** 2026-10-20
- **Décidé par :** Architect, avec le product owner d'agf-studio
- **Remplace :** adr-017
- **Pas encore respectée par :** aucun

### adr-043 · Le même conteneur tourne en local et sur EKS, le front derrière CloudFront ; les appels de scripts restent bornés et validés

- **Type :** decision
- **Porte sur :** all
- **Empêche :** Un back end configuré différemment en local et sur le serveur, ou un appel de script d'agf-method sans borne sur un serveur partagé.
- **Règle :** Le back end est une seule image de conteneur, lancée en local et sur EKS avec la même configuration, aux valeurs près fournies par l'environnement ; le front est servi en fichiers statiques derrière CloudFront ; les clones des vaults vivent sur un volume persistant du pod du back end ; les appels aux scripts d'agf-method gardent les règles d'adr-033 (vault et clé validés, délai de 10 s, pool borné), sauf l'écoute sur 127.0.0.1 seulement, qui ne vaut plus qu'en local.
- **Pourquoi :** Hébergement décidé par le product owner d'agf-studio [déclaré] (prd#d21) ; EKS, Kubernetes et CloudFront sont non documentés dans les contraintes d'entreprise (architecture#q28 à venir). Un déploiement partagé attend la revue de l'exception adr-032 (2026-11-15). Remplace adr-033, dont l'écoute locale seule ne tient plus sur un serveur.
- **Depuis :** 2026-10-20
- **Décidé par :** Architect, avec le product owner d'agf-studio
- **Remplace :** adr-033
- **Pas encore respectée par :** bmad-ihm n'a ni image de conteneur pour EKS ni volume persistant prévu.

### adr-044 · Un clone du vault par espace, un worktree et une branche poussée dans GitLab par conversation, fusion par le bot sur « OK »

- **Type :** decision
- **Porte sur :** cap-super-agent, cap-administration
- **Empêche :** Deux conversations qui écrivent dans le même dossier, une fusion concurrente sur la branche principale, ou le travail d'une conversation abandonnée perdu avec le volume.
- **Règle :** Chaque espace a un clone de son vault sur le volume ; chaque conversation travaille dans son propre worktree, sur une branche agf-studio/conv-<id> poussée dans GitLab à chaque écriture d'un agent, avec le jeton du vault ; au clic sur « OK », le bot fusionne la branche dans la branche principale, une fusion à la fois par espace, puis supprime la branche ; un conflit que l'agent ne résout pas bloque la fusion ; une branche abandonnée est supprimée à la fin de sa rétention (jrn-013#q1) ; les repositories de code ne sont jamais écrits, leur jeton est en lecture seule ; le volume n'est qu'un cache, recréé depuis GitLab.
- **Pourquoi :** Décisions du product owner d'agf-studio [déclaré] : prd#d30 (branche par conversation, fusion par le bot), cap-super-agent#d4 (relecture et « OK »), recommandation de pousser les branches confirmée le 2026-10-20. Remplace adr-030 : agf-studio écrit désormais dans le vault. Droit de fusion du jeton et ordre des fusions à prouver (architecture#q27).
- **Depuis :** 2026-10-20
- **Décidé par :** Architect, avec le product owner d'agf-studio
- **Remplace :** adr-030
- **Pas encore respectée par :** bmad-ihm lit git en lecture seule par JGit (adr-019) et n'écrit rien.

### adr-045 · Un seul trigramme sur le serveur au MVP ; un pod et un volume par espace avant le deuxième trigramme

- **Type :** decision
- **Porte sur :** all
- **Empêche :** Un agent d'un trigramme qui lit le vault, le code ou les jetons d'un autre trigramme sur le volume ou dans le pod partagés.
- **Règle :** Au MVP, le serveur ne porte qu'un espace, celui d'agf-studio (prd#d16) ; chaque session d'agent reçoit le seul worktree de sa conversation comme dossier de travail, et les règles de permission du Copilot SDK refusent tout accès hors de ce dossier ; aucun deuxième trigramme n'est ouvert sur le serveur avant que chaque espace ait son propre pod d'agents, avec son propre volume et ses seuls jetons, le back end principal n'orchestrant que les sessions.
- **Pourquoi :** Les agents ont des outils de fichiers et de commandes, et tous les processus Copilot CLI d'un même pod partagent l'utilisateur système : un dossier par espace ne sépare pas les trigrammes. Principe du moindre privilège de l'entreprise [document] (ck:7-securite#7-1-architecture-reseau/principe-du-moindre-privilege@49c6674). Séparation en deux temps confirmée par le product owner d'agf-studio [déclaré] (2026-10-20). Écarté : un pod par conversation, trop lourd pour le gain.
- **Depuis :** 2026-10-20
- **Décidé par :** Architect, avec le product owner d'agf-studio
- **Remplace :** aucune
- **Pas encore respectée par :** Aucun pod d'agents par espace n'est prévu dans bmad-ihm.

### adr-046 · Chaque session d'agent tourne dans son propre conteneur, avec le seul jeton GitHub de son utilisateur et le seul worktree de sa conversation

- **Type :** decision
- **Porte sur :** cap-super-agent
- **Empêche :** Le shell d'un agent qui lit le jeton GitHub d'un autre utilisateur, la clé de chiffrement du back end ou les fichiers d'une autre conversation.
- **Règle :** Le back end pilote, par le Copilot SDK Java, un Copilot CLI lancé dans un conteneur dédié à chaque conversation ; ce conteneur ne monte que le worktree de la conversation et ne reçoit que le jeton GitHub de son utilisateur ; il ne reçoit ni la clé de chiffrement, ni un jeton GitLab, ni l'accès à MongoDB ; il est détruit à la fin de la conversation ou à l'expiration de sa rétention. Le confinement ne repose jamais sur les règles de permission du SDK seules, qui ne bornent pas un shell.
- **Pourquoi :** Revue de l'architecture du 2026-10-20 : tous les Copilot CLI d'un même pod partagent l'utilisateur système, et le SDK n'offre aucun bac à sable par dossier, seulement des points d'accroche par appel d'outil [document] (docs.github.com, Copilot SDK, hooks) ; principe du moindre privilège [document] (ck:7-securite#7-1-architecture-reseau/principe-du-moindre-privilege@49c6674). Choix du product owner d'agf-studio [déclaré] (2026-10-20) : un conteneur par session plutôt qu'un seul utilisateur sur le serveur. Remplace adr-039, qui lançait les processus dans le pod du back end.
- **Depuis :** 2026-10-20
- **Décidé par :** Architect, avec le product owner d'agf-studio
- **Remplace :** adr-039
- **Pas encore respectée par :** Aucun adapter du Copilot SDK ni conteneur de session dans bmad-ihm.

### adr-047 · Les espaces sont séparés par les conteneurs de session ; un seul trigramme sur le serveur au MVP

- **Type :** decision
- **Porte sur :** all
- **Empêche :** Un agent d'un trigramme qui atteint le vault, le code ou les jetons d'un autre trigramme.
- **Règle :** Un conteneur de session ne voit que le worktree de sa conversation (adr-046) : aucun volume partagé entre espaces n'y est monté ; les clones des espaces restent sur le volume du back end, que seul le back end lit et écrit ; au MVP, le serveur ne porte qu'un espace, celui d'agf-studio (prd#d16). Le volume du back end est un volume EBS, attaché à un seul nœud et à une seule zone de disponibilité ; plusieurs exemplaires du back end demanderaient un volume partagé (EFS).
- **Pourquoi :** Revue de l'architecture du 2026-10-20 : adr-045 attribuait à tort au Copilot SDK un confinement par dossier qu'il ne fournit pas, et un volume EBS se limite à un nœud et à une zone, pas à un pod [document] (documentation AWS EBS, mode ReadWriteOnce). Principe du moindre privilège [document] (ck:7-securite#7-1-architecture-reseau/principe-du-moindre-privilege@49c6674). Remplace adr-045.
- **Depuis :** 2026-10-20
- **Décidé par :** Architect, avec le product owner d'agf-studio
- **Remplace :** adr-045
- **Pas encore respectée par :** aucun

### adr-048 · Seul le back end fait les commits, pousse et fusionne ; la fusion se fait dans le clone de l'espace puis est poussée

- **Type :** decision
- **Porte sur :** cap-super-agent, cap-administration, cap-consultation
- **Empêche :** Deux auteurs de commits (l'agent par agf-git et le back end), un commit sans l'identité de l'utilisateur, ou une page qui montre l'ancien artefact juste après « OK ».
- **Règle :** L'agent écrit des fichiers dans son worktree et ne fait ni commit ni push : agf-git est désactivé dans la configuration d'agf-method de l'espace ; à la fin de chaque tour de l'agent, SpaceRepositoryGitPort fait le commit, avec l'utilisateur comme auteur, et pousse la branche agf-studio/conv-<id> dans GitLab avec le jeton du vault ; au clic sur « OK », le back end fusionne la branche dans la branche principale du clone de l'espace, une fusion à la fois par espace, pousse la branche principale, puis supprime la branche de la conversation ; une branche abandonnée est supprimée à la fin de sa rétention (jrn-013#q1) ; l'API lit la branche principale du clone, avec un cache dont la clé est le commit de cette branche ; la vue d'une conversation lit son worktree ; les repositories de code ne sont jamais écrits ; le volume n'est qu'un cache, recréé depuis GitLab. Le rôle et la portée du jeton qui pousse sur la branche principale protégée restent à fixer avec l'équipe GitLab (architecture#q27).
- **Pourquoi :** Revue de l'architecture du 2026-10-20 (lecture critique : deux auteurs de commits, lecture après fusion ambiguë) ; décisions du product owner d'agf-studio [déclaré] : prd#d30, cap-super-agent#d4. Fusionner dans une branche protégée demande le rôle Maintainer ou une autorisation nommée, et les jetons de projet expirent obligatoirement [document] (docs.gitlab.com, project access tokens). Remplace adr-044, qui ne disait ni qui fait les commits ni où se fait la fusion.
- **Depuis :** 2026-10-20
- **Décidé par :** Architect, avec le product owner d'agf-studio
- **Remplace :** adr-044
- **Pas encore respectée par :** bmad-ihm lit git en lecture seule par JGit (adr-019) et n'écrit rien.

### adr-049 · Avant chaque fusion, la branche principale est ramenée dans la conversation et check.py doit passer, IDs en double compris

- **Type :** decision
- **Porte sur :** cap-super-agent
- **Empêche :** Deux conversations du même espace qui créent chacune le même ID dans leur worktree et que git fusionne sans conflit.
- **Règle :** Au clic sur « OK », le back end ramène d'abord la branche principale du clone dans la branche de la conversation, puis lance check.py d'agf-method sur le résultat ; un ID en double ou toute autre erreur bloque la fusion, est dit à l'utilisateur dans la conversation, et l'agent corrige (par exemple en renumérotant) avant un nouveau « OK ».
- **Pourquoi :** Revue de l'architecture du 2026-10-20, constat critique de la lecture critique : les scripts d'agf-method numérotent un nouvel artefact à partir du plus grand ID présent dans le dossier [observé] (agf-method/scripts/vault.py), donc deux worktrees obtiennent le même numéro ; les fichiers ayant des noms différents, git ne voit aucun conflit. Complète adr-048.
- **Depuis :** 2026-10-20
- **Décidé par :** Architect, avec le product owner d'agf-studio
- **Remplace :** aucune
- **Pas encore respectée par :** aucun

### adr-050 · Chaque donnée de la plateforme a un seul écrivain ; l'espace se désigne par son trigramme ; le pseudonyme est stable et secret

- **Type :** decision
- **Porte sur :** cap-administration, cap-super-agent, cap-mesure-usage
- **Empêche :** Deux composants qui écrivent la même conversation ou la même liste de repositories liés, ou un pseudonyme qui ne permet pas de compter des personnes distinctes.
- **Règle :** Seul le service de conversation écrit l'agrégat conversation ; UsageEventPort n'écrit que des événements d'usage, qui portent le pseudonyme et le rôle de l'utilisateur ; le pseudonyme est un HMAC, à clé secrète, de l'identifiant GitHub, stable d'une session à l'autre ; la liste des repositories liés de l'agrégat espace fait foi pour les clones et les jetons, et la déclaration des repositories du vault (config.toml) n'est que le catalogue dans lequel le tech lead choisit ; l'espace se désigne dans l'API par son trigramme, vérifié contre MongoDB, ce qui remplace la clé {vault} lue dans la configuration.
- **Pourquoi :** Revue de l'architecture du 2026-10-20 (lecture critique : deux propriétaires des conversations, deux propriétaires des repositories liés, clé {vault} contre MongoDB) ; décisions du product owner d'agf-studio [déclaré] : prd#d25, prd#d31, cap-administration#d3 ; kpi-001 compte des personnes distinctes par semaine. Complète adr-038.
- **Depuis :** 2026-10-20
- **Décidé par :** Architect, avec le product owner d'agf-studio
- **Remplace :** aucune
- **Pas encore respectée par :** aucun

### adr-051 · Les conversations sont masquées de leurs secrets, chiffrées par l'application et lues par peu de personnes

- **Type :** decision
- **Porte sur :** cap-super-agent, cap-mesure-usage
- **Empêche :** Un jeton ou un secret affiché par une commande d'agent et conservé en clair dans une conversation.
- **Règle :** Avant d'écrire un message en base, le service de conversation masque les valeurs reconnues comme secrets (jetons, clés, mots de passe) ; le contenu des messages est chiffré par SecretCipherPort ; seul le product owner d'agf-studio peut relire les conversations pour l'analyse, sans voir l'identité derrière le pseudonyme ; la durée de conservation reste à fixer (prd#q22).
- **Pourquoi :** Revue de sécurité du 2026-10-20 : les agents ont des outils shell et une conversation peut contenir un secret, qu'il est interdit de journaliser [document] (ck:7-securite#7-7-journalisation-securite/ce-qu-il-ne-faut-jamais-journaliser@32371ae) ; chiffrement côté application recommandé [document] (ck:7-securite#7-3-chiffrement-des-donnees-en-base/approche-recommandee-chiffrement-cote-client-cse@3ef49c0) ; contenu gardé en entier avec utilisateurs pseudonymisés (prd#d31).
- **Depuis :** 2026-10-20
- **Décidé par :** Architect, avec le product owner d'agf-studio
- **Remplace :** aucune
- **Pas encore respectée par :** aucun

### adr-052 · Les jetons GitLab et les conversations sont chiffrés en AES-GCM-256 avec une clé versionnée, tournée et jamais donnée aux agents

- **Type :** decision
- **Porte sur :** cap-administration, cap-super-agent
- **Empêche :** Un jeton GitLab lisible en base, dans un journal, dans une réponse de l'API ou dans un conteneur d'agent, ou une clé qu'on ne peut pas changer sans tout perdre.
- **Règle :** SecretCipherPort chiffre en AES-256-GCM avec un nonce de 96 bits unique par chiffrement, et écrit la version de la clé avec chaque donnée chiffrée ; les clés viennent de variables d'environnement du back end, jamais d'un fichier commité ni d'un conteneur de session ; une nouvelle clé chiffre les nouvelles données et les anciennes sont rechiffrées à la rotation planifiée ; un jeton GitLab n'est jamais renvoyé par l'API ni journalisé, n'est déchiffré qu'au moment de l'appel à GitLab, et son expiration est signalée aux membres de l'espace avant l'échéance ; chaque remplacement d'un jeton est journalisé avec le pseudonyme de son auteur ; HashiCorp Vault pourra remplacer ces clés si la sécurité le demande.
- **Pourquoi :** Revue de sécurité du 2026-10-20 (clé fixe sans rotation, jetons sans expiration surveillée) ; AES-GCM recommandé, seuls les modes authentifiés autorisés [document] (ck:7-securite#7-2-cryptographie/chiffrement-symetrique-aes-gcm-256-obligatoire@1fa9067) ; secrets par variable d'environnement ou Vault [document] (ck:7-securite#7-4-securite-backend-java/gestion-des-secrets@9a26e31). Remplace adr-040.
- **Depuis :** 2026-10-20
- **Décidé par :** Architect, avec le product owner d'agf-studio
- **Remplace :** adr-040
- **Pas encore respectée par :** Aucun SecretCipherPort dans bmad-ihm.

### adr-053 · Deux profils d'un même back end : local sans connexion, un espace déclaré dans la configuration, l'utilisateur du poste ; partagé avec la connexion GitHub et les espaces de MongoDB

- **Type :** decision
- **Porte sur :** all
- **Empêche :** Un premier utilisateur qui attend la connexion GitHub, l'habilitation, les jetons GitLab et l'hébergement pour parler au super agent, ou deux codes distincts pour le poste et le serveur.
- **Règle :** Le même back end (adr-043) tourne sous deux profils. Profil local : aucune connexion, un seul espace déclaré dans la configuration du poste avec le chemin de son clone, aucun jeton GitLab, l'identité des commits lue dans la configuration git du poste, la fusion faite dans ce clone sans push, l'écoute sur 127.0.0.1 seulement, MongoDB en conteneur. Profil partagé : adr-041 (connexion et habilitation), adr-048 (push et fusion avec le jeton du vault), adr-052 (jetons chiffrés) et les espaces de MongoDB (adr-038). Les ports sont les mêmes ; seuls les adapters d'identité et d'espace git changent de réglage. Dans la tranche locale, la branche principale du clone n'est pas protégée et aucun jeton ne fusionne.
- **Pourquoi :** Tranches du product owner d'agf-studio [déclaré] (prd#d32, 2026-10-20) : le premier utilisateur de kpi-001 est l'équipe sur son propre vault. adr-024 avait raison pour le poste et adr-041 pour le serveur : les deux deviennent des profils. Décidé avec le product owner le 2026-10-20.
- **Depuis :** 2026-10-20
- **Décidé par :** Architect, avec le product owner d'agf-studio
- **Remplace :** aucune
- **Pas encore respectée par :** bmad-ihm n'a ni profil ni configuration d'espace.

### adr-054 · Les journaux d'agf-method d'une session d'agent sont copiés tels quels dans MongoDB à la fin de la conversation

- **Type :** decision
- **Porte sur :** cap-mesure-usage, cap-super-agent
- **Empêche :** La perte, avec le conteneur de session, des journaux d'usage, de feedback et de snapshot que les hooks d'agf-method écrivent dans agf-method/logs/, gitignoré.
- **Règle :** À la fin d'une conversation, avant de détruire le conteneur (adr-046), le back end lit agf-method/logs/ du worktree et écrit chaque fichier tel quel dans une collection MongoDB d'agrégat « journal de session » (trigramme, date, nom du fichier, contenu), sans le lire ni le transformer ; cette collection n'est pas chiffrée au-delà du chiffrement de la base, agf-method n'y écrivant jamais le texte de l'utilisateur (agf-method/help/privacy.md) ; les responsables de la méthode l'exportent eux-mêmes. UsageEventPort n'est pas concerné.
- **Pourquoi :** Revue du MVP par le coordinateur : la boucle de feedback de la méthode mourrait avec le conteneur. Choix du product owner d'agf-studio [déclaré] (2026-10-20) : « on peut être paresseux et stocker dans MongoDB pour commencer, pas idéal mais le plus rapide ». Alternative notée : un puits distant fourni par agf-method, feedback donné.
- **Depuis :** 2026-10-20
- **Décidé par :** Architect, avec le product owner d'agf-studio
- **Remplace :** aucune
- **Pas encore respectée par :** Aucun conteneur de session ni collection MongoDB dans bmad-ihm.

### adr-055 · La réponse d'un agent arrive au front en flux, par Server-Sent Events sur une route de la conversation ; le reste de l'API reste en requête-réponse

- **Type :** decision
- **Porte sur :** cap-super-agent
- **Empêche :** Une conversation qui attend la fin de la réponse pour l'afficher, contre req-039, ou une seconde pile de transport (WebSocket) pour une seule route.
- **Règle :** La route conversation-stream envoie en text/event-stream les événements de la session (début, fragment de texte, appel d'outil résumé, changements proposés, fin, erreur), un événement par ligne JSON ; les autres routes (créer une conversation, envoyer un message, relire, « OK », interrompre, lister) gardent l'enveloppe { data } et problem+json ; Cache-Control: no-store sur le flux ; le flux se reprend à partir du dernier événement reçu.
- **Pourquoi :** req-039 (retour en 1 s, début de réponse en 10 s) et experience sc10 (réponse au fil de l'eau) ; SSE suffit à un flux descendant et passe les proxys HTTP de l'entreprise sans règle nouvelle [hypothèse] ; WebSocket écarté pour cette raison. Décidé avec le product owner d'agf-studio le 2026-10-20.
- **Depuis :** 2026-10-20
- **Décidé par :** Architect, avec le product owner d'agf-studio
- **Remplace :** aucune
- **Pas encore respectée par :** bmad-ihm n'a aucune route en flux.

### adr-056 · Chaque session d'agent démarre sur le super agent, configuré par l'espace pour prendre la voix des autres agents et exécuter leurs skills

- **Type :** decision
- **Porte sur :** cap-super-agent, cap-administration
- **Empêche :** Un sélecteur d'agent dans agf-studio, ou un redémarrage de session pour changer d'agent, qui ferait perdre le contexte de la conversation.
- **Règle :** La session Copilot d'une conversation est ouverte avec le seul agent super agent ; la configuration d'agf-method de l'espace (custom/) étend le Supervisor pour qu'il adopte la voix et les principes de l'agent concerné (PM, Business Analyst, Architect, UX Designer) et exécute ses skills au lieu d'orienter l'utilisateur ; le message affiche la voix prise ; l'écart avec le Supervisor de la méthode, qui n'écrit aucun artefact, est remonté à agf-method en feedback, et la personnalisation est remplacée par la version de la méthode qui le permettra.
- **Pourquoi :** prd#d34, décision du product owner d'agf-studio [déclaré] (2026-10-20) ; agf-method/help/agents.md : le Supervisor oriente et n'écrit pas ; agf-customize permet d'étendre un agent dans custom/ [document] (agf-method/help/customization.md). Risque : un seul agent cumule les principes de quatre rôles ; à mesurer sur le taux de bonnes réponses (garde-fou de kpi-001).
- **Depuis :** 2026-10-20
- **Décidé par :** Architect, avec le product owner d'agf-studio
- **Remplace :** aucune
- **Pas encore respectée par :** Aucune configuration custom/ du super agent dans le vault.

### adr-057 · Exception : agf-studio garde son propre runtime d'agents et sa propre couche git, en double de ceux d'agf-orchestrator, jusqu'à ce que l'orchestrateur sépare ce runtime

- **Type :** exception
- **Porte sur :** cap-super-agent
- **Empêche :** Une dépendance d'agf-studio à agf-orchestrator (Python, Temporal, workflows sans utilisateur) avant que celui-ci n'ait isolé un runtime réutilisable, ou un refus de livrer tant qu'il ne l'a pas fait.
- **Règle :** AgentRuntimePort et SpaceRepositoryGitPort (adr-037) sont implémentés dans agf-studio avec le Copilot SDK Java, les conteneurs de session et JGit (adr-046, adr-048), bien que l'umbrella de la factory fasse déjà tourner des agents en conteneur, clone, commette, pousse et fusionne dans agf-orchestrator (ADR D02 et D04 de l'umbrella). La duplication est acceptée et datée : quand agf-orchestrator aura séparé son runtime (images, isolation, enregistrement des runs) de ses workflows, agf-studio le réutilisera et ces deux adapters seront remplacés. Les sessions interactives (réponse au fil de l'eau, utilisateur dans la boucle) restent la raison pour laquelle le runtime d'agf-studio n'est pas un workflow Temporal.
- **Pourquoi :** Revue du MVP par le coordinateur : la plateforme reconstruisait l'orchestrateur sans le dire. Décision du product owner d'agf-studio [déclaré] (2026-10-20) : « on peut réutiliser le runtime de l'orchestrateur ; j'accepte la duplication de code jusqu'à ce qu'on soit plus mûrs sur le repository de l'orchestrateur, avec une vraie séparation ». Règle de l'umbrella : une exception se lève avec le product owner, pas seule (AGENTS.md, Working rules).
- **Depuis :** 2026-10-20
- **Décidé par :** Architect, avec le product owner d'agf-studio
- **Remplace :** aucune
- **Pas encore respectée par :** aucun
- **Portée de l'exception :** AgentRuntimePort et SpaceRepositoryGitPort d'agf-studio, et leurs adapters.
- **Risque et parades :** Deux conceptions d'isolation et deux enregistrements d'usage dans la factory ; une correction de sécurité à porter deux fois.
- **À revoir avant le :** 2027-03-31

### adr-058 · Le contrat d'une feature s'écrit d'abord dans son dossier contracts/, puis est copié dans agf-studio-back:contracts/openapi.yaml par la première story ; chaque fichier de contrat est complet et ses schémas partagés sont identiques

- **Type :** decision
- **Porte sur :** all
- **Empêche :** Un fichier OpenAPI attendu dans un repository que le produit n'a plus, ou deux fichiers de contrat dont la fusion par le contrôle de contrat perd un paramètre ou garde la mauvaise version d'un schéma partagé.
- **Règle :** Le fichier de contrat d'une feature, un par contrat dans le dossier contracts/ de la feature, est la source tant que le fichier du code n'existe pas ; la première story le copie dans agf-studio-back:contracts/openapi.yaml, qui devient la référence ; une feature qui change ensuite des routes écrit ses propres fichiers, avec les seules sections changées. Un fichier de contrat complet ne référence que ses components.schemas, jamais components.parameters ni components.responses ; un schéma du même nom (Problem) est identique dans chaque fichier où il figure.
- **Pourquoi :** Les repositories du produit sont agf-studio-back et agf-studio-front (ftr-003#d9) [déclaré] ; agf-studio-back:ci/contract attend contracts/openapi.yaml et fusionne les fichiers de contrat complets par leurs paths et leurs components.schemas seulement, le dernier schéma du même nom l'emportant [observé]. Garde la règle d'adr-036 et en change le chemin.
- **Depuis :** 2026-10-21
- **Décidé par :** exécution headless
- **Remplace :** adr-036
- **Pas encore respectée par :** agf-studio-back:contracts/openapi.yaml n'existe pas ; sty-001 de ftr-003 le crée à partir des fichiers de contracts/ de la feature.

### adr-059 · Une session d'agent ne demande jamais d'approuver un outil : la liste d'autorisations de la méthode, étendue par le spike, et l'isolation du conteneur comme filet

- **Type :** decision
- **Porte sur :** cap-super-agent, cap-nfr
- **Empêche :** Une session d'agent bloquée sur une demande d'approbation d'outil qu'aucun écran d'agf-studio ne porte, ou un Copilot CLI lancé avec tous les outils autorisés en comptant sur la seule isolation.
- **Règle :** Le Copilot CLI d'une session démarre avec la liste d'autorisations que la méthode conseille (shell(uv:*) et write, agf-method/help/copilot.md), étendue des seuls outils que le spike spk-001 observe appelés par les skills de la méthode, listés dans cet ADR quand le spike est fait ; la session ne demande jamais à l'utilisateur d'approuver un outil, aucun écran d'agf-studio ne portant cette approbation ; l'isolation du conteneur de session (req-031, adr-046) est le filet de sécurité, pas la politique ; --allow-all-tools et --allow-all sont exclus.
- **Pourquoi :** [déclaré] (product owner d'agf-studio, 2026-10-21) : réponse à ftr-002#q4, qui opposait la liste conseillée par la méthode à l'autorisation de tout sous l'isolation du conteneur. La liste de la méthode est [document] (agf-method/help/copilot.md, section « Copilot CLI : éviter une validation par commande ») ; elle précise que shell(uv:*) laisse uv lancer n'importe quel script Python, risque que l'isolation du conteneur borne (req-031, adr-046). Écarté : tout autoriser (--allow-all-tools), qui ne laisse aucune règle d'interdiction à une session dont le shell est ouvert ; demander l'approbation à l'utilisateur, impossible sans écran. Les outils ajoutés par le spike sont [hypothèse] tant que spk-001 n'est pas fait. À revoir avant le 2026-11-20, après le spike (le script n'accepte une date de revue que pour une exception).
- **Depuis :** 2026-10-21
- **Décidé par :** coordinateur (délégation du product owner, 2026-10-21)
- **Remplace :** aucune
- **Pas encore respectée par :** aucun

### adr-060 · L'historique git et le diff se lisent par JGit ; l'auteur s'affiche tel que git l'enregistre, l'identité du commit étant celle de l'utilisateur qui a demandé

- **Type :** decision
- **Porte sur :** cap-historique
- **Empêche :** Un historique tiré d'instantanés du produit ou d'un appel à l'API d'un fournisseur, qui ne dit pas ce que git enregistre, ou un nom d'auteur pseudonymisé ou remplacé par un rôle qui ne dit plus qui a demandé la modification.
- **Règle :** Le back end lit avec JGit, sans jamais écrire, les commits qui touchent le fichier d'un artefact en suivant les renommages (le nom de fichier porte le slug), le contenu du fichier à deux commits, et envoie au front le diff mot à mot du texte markdown ; il montre le nom de l'auteur et la date de git tels que git les enregistre, sans pseudonyme ni rôle de remplacement, puisque les commits d'un espace portent l'identité de l'utilisateur qui a demandé (adr-048) ; un vault qui n'est pas un repository git n'a aucun historique, et l'artefact reste lisible.
- **Pourquoi :** [déclaré] (product owner d'agf-studio, 2026-10-21) : réponse à architecture#q15, l'auteur s'affiche tel que git l'enregistre, car les commits d'un espace portent l'identité de l'utilisateur qui a demandé (prd#d30). Reprend la règle d'adr-019 (décision 3 du cadrage [déclaré], qui modifié et quand) en levant la question de l'auteur. [observé] JGit 6.10.1 est dans le code (agf-studio-back:pom.xml) et l'adapter de lecture existe (agf-studio-back:src/main/java/fr/bpifrance/agfstudio/infrastructure/out/vault/JGitArtifactHistoryAdapter.java) ; le suivi des renommages par FollowFilter reste non vérifié pour 6.10 ; le diff mot à mot est à écrire, JGit donne des lignes. Remplace adr-019.
- **Depuis :** 2026-10-21
- **Décidé par :** coordinateur (délégation du product owner, 2026-10-21)
- **Remplace :** adr-019
- **Pas encore respectée par :** Aucun adapter de diff dans agf-studio-back : seul l'historique est lu (agf-studio-back:src/main/java/fr/bpifrance/agfstudio/infrastructure/out/vault/JGitArtifactHistoryAdapter.java) ; la route de diff est au contrat sans controller.

### adr-061 · agf-studio ne fait jamais tourner les rôles de la factory : il demande à l'orchestrateur de lancer un run pour une feature de l'espace et en relit l'état

- **Type :** decision
- **Porte sur :** cap-super-agent, cap-administration
- **Empêche :** Un second orchestrateur dans agf-studio (sessions de conception ou de construction enchaînées par son propre code), ou un écran d'agf-studio qui écrit les statuts d'une feature que la factory possède, ce qui ferait diverger le vault des règles de la méthode (adr-042).
- **Règle :** [hypothèse] Pour confier une feature `validated` et découpée à des agents, agf-studio demande à l'orchestrateur de lancer un run et ne fait tourner aucun rôle de la factory (concepteur, builder, tester, reviewer) lui-même ; trois choses seulement franchissent la frontière : (1) une demande de lancement d'un run, avec l'espace, la feature, le profil d'identifiants et le budget ; (2) les événements ou l'état du run, que le back end relaie à l'écran ; (3) ce que la factory écrit déjà dans le vault (décisions, statuts, tags de la feature), que le back end lit par le vault comme tout le reste (adr-018, adr-042) ; le back end n'écrit ni statut ni décision de la feature pendant un run, et ne passe jamais une étape manuelle de la méthode à la place d'une personne (l'orchestrateur attend un signal humain) ; un run lancé depuis agf-studio est crédité à l'utilisateur qui l'a demandé, comme les commits d'une conversation (prd#d30, adr-048) : le back end transmet son identité à la demande de lancement, et l'orchestrateur la porte dans l'enregistrement du run ; l'accès à l'orchestrateur est derrière un port sortant propre (un sixième port, nom proposé : FactoryRunPort), conformément à adr-037 ; adr-057 reste en vigueur : le runtime des conversations et le lanceur de la factory sont deux usages du même harnais, et leur partage d'image et de profil de harnais est une question ouverte (architecture#q35).
- **Pourquoi :** [document] (~/dev/agentic-factory/architecture/adr/adr-04-orchestrator-scope-and-boundary.md) : l'orchestrateur possède les workflows, les activités git et conteneurs, le lanceur, le contrat de run et les enregistrements de run ; il ne connaît pas le format du vault, il le lit par les scripts d'agf-method, et ne passe jamais une étape manuelle ; [document] (~/dev/agentic-factory/repositories/agf-orchestrator/README.md) : un run se lance aujourd'hui par la commande `agf-run` (file d'un produit ou d'un seul rôle) sur Temporal, écrit un dossier de run (task.json, result.json, record.json, events.jsonl) et laisse la feature `ready` avec son tag ou `validated` avec une question bloquante. Le besoin vient de opp-028 et de prd#d38 [déclaré] (product owner d'agf-studio, 2026-10-21) ; le choix de la frontière est une [hypothèse] de l'Architect (exécution headless), à confirmer par le product owner. Écartés : faire tourner les rôles de la factory dans les sessions d'agf-studio (un second orchestrateur, adr-057 le nomme déjà comme duplication à résorber, pas à étendre) ; laisser l'écran écrire les statuts de la feature (deux chemins d'écriture, contre adr-042). L'identité de l'utilisateur dans un run est une [hypothèse] : l'orchestrateur ne connaît aujourd'hui que le bot du groupe comme committer et l'agent comme auteur ([document] README de l'orchestrateur, variables AGF_GIT_COMMITTER_*), et aucun champ n'accueille l'utilisateur demandeur ; c'est un écart à lever avec l'orchestrateur. Le profil d'identifiants d'un run (copilot-subscription par défaut) porte la licence de l'utilisateur ou celle de la factory : non décidé, à régler avec la question sur l'accès à l'orchestrateur (architecture#q34).
- **Depuis :** 2026-10-21
- **Décidé par :** exécution headless
- **Remplace :** aucune
- **Pas encore respectée par :** aucun

### adr-062 · agf-studio ne fait jamais tourner les rôles de la factory : il demande à l'orchestrateur de lancer un run pour une feature de l'espace et en relit l'état

- **Type :** decision
- **Porte sur :** cap-super-agent, cap-administration
- **Empêche :** Un second orchestrateur dans agf-studio (sessions de conception ou de construction enchaînées par son propre code), ou un écran d'agf-studio qui écrit les statuts d'une feature que la factory possède, ce qui ferait diverger le vault des règles de la méthode (adr-042).
- **Règle :** [hypothèse] Pour confier une feature `validated` et découpée à des agents, agf-studio demande à l'orchestrateur de lancer un run et ne fait tourner aucun rôle de la factory (concepteur, builder, tester, reviewer) lui-même ; trois choses seulement franchissent la frontière : (1) une demande de lancement d'un run, avec l'espace, la feature, le profil d'identifiants et le budget ; (2) les événements ou l'état du run, que le back end relaie à l'écran ; (3) ce que la factory écrit déjà dans le vault (décisions, statuts, tags de la feature), que le back end lit par le vault comme tout le reste (adr-018, adr-042) ; le back end n'écrit ni statut ni décision de la feature pendant un run, et ne passe jamais une étape manuelle de la méthode à la place d'une personne (l'orchestrateur attend un signal humain) ; un run lancé depuis agf-studio est crédité à l'utilisateur qui l'a demandé, comme les commits d'une conversation (prd#d30, adr-048) : le back end transmet son identité à la demande de lancement, et l'orchestrateur la porte dans l'enregistrement du run ; l'accès à l'orchestrateur est derrière un port sortant propre (un sixième port, nom proposé : FactoryRunPort), conformément à adr-037 ; adr-057 reste en vigueur : le runtime des conversations et le lanceur de la factory sont deux usages du même harnais, et leur partage d'image et de profil de harnais est une question ouverte (architecture#q36).
- **Pourquoi :** [document] (~/dev/agentic-factory/architecture/adr/adr-04-orchestrator-scope-and-boundary.md) : l'orchestrateur possède les workflows, les activités git et conteneurs, le lanceur, le contrat de run et les enregistrements de run ; il ne connaît pas le format du vault, il le lit par les scripts d'agf-method, et ne passe jamais une étape manuelle ; [document] (~/dev/agentic-factory/repositories/agf-orchestrator/README.md) : un run se lance aujourd'hui par la commande `agf-run` (file d'un produit ou d'un seul rôle) sur Temporal, écrit un dossier de run (task.json, result.json, record.json, events.jsonl) et laisse la feature `ready` avec son tag ou `validated` avec une question bloquante. Le besoin vient de opp-028 et de prd#d38 [déclaré] (product owner d'agf-studio, 2026-10-21) ; le choix de la frontière est une [hypothèse] de l'Architect (exécution headless), à confirmer par le product owner. Écartés : faire tourner les rôles de la factory dans les sessions d'agf-studio (un second orchestrateur, adr-057 le nomme déjà comme duplication à résorber, pas à étendre) ; laisser l'écran écrire les statuts de la feature (deux chemins d'écriture, contre adr-042). L'identité de l'utilisateur dans un run est une [hypothèse] : l'orchestrateur ne connaît aujourd'hui que le bot du groupe comme committer et l'agent comme auteur ([document] README de l'orchestrateur, variables AGF_GIT_COMMITTER_*), et aucun champ n'accueille l'utilisateur demandeur ; c'est un écart à lever avec l'orchestrateur. Le profil d'identifiants d'un run (copilot-subscription par défaut) porte la licence de l'utilisateur ou celle de la factory : non décidé, à régler avec la question sur l'accès à l'orchestrateur (architecture#q35). Remplace adr-061, dont deux renvois de questions étaient faux (numéros des questions ouvertes écrites juste après).
- **Depuis :** 2026-10-21
- **Décidé par :** exécution headless
- **Remplace :** adr-061
- **Pas encore respectée par :** aucun

### adr-063 · Une session d'agent ne demande jamais d'approuver un outil : le gestionnaire de permissions approuve la lecture, l'écriture et les commandes uv, refuse le reste avec une raison lisible, et l'isolation du conteneur reste le filet

- **Type :** decision
- **Porte sur :** cap-super-agent, cap-nfr
- **Empêche :** Une session d'agent bloquée sur une demande d'approbation d'outil qu'aucun écran d'agf-studio ne porte, un Copilot CLI lancé avec tous les outils autorisés, ou une session qui s'arrête parce que ses lectures ne sont pas approuvées.
- **Règle :** Le gestionnaire de permissions que le back end donne à la session du Copilot SDK Java approuve trois familles de demandes et refuse tout le reste : (1) `read`, soit les lectures de fichiers que le CLI fait lui-même, y compris `glob` et la liste d'un dossier, dans le worktree de la conversation ; (2) `write` ; (3) `shell` dont la commande commence par `uv ` (shell(uv:*), la liste de agf-method/help/copilot.md). Toute autre demande est refusée avec une raison en français que l'agent peut lire et qui lui suffit pour changer de voie. La session ne demande jamais à l'utilisateur d'approuver un outil, aucun écran d'agf-studio ne portant cette approbation ; --allow-all-tools et --allow-all sont exclus. Le filtre « commence par uv » borne le programme lancé, pas ses entrées : une commande `uv run … <<< '…'` ou `uv run … << 'EOF'` passe avec un texte arbitraire, et c'est conforme à l'intention ; l'isolation du conteneur de session (req-031, adr-046) reste le filet de sécurité, pas la politique. Revue du 2026-10-21, après le spike spk-001.
- **Pourquoi :** [observé] (inbox/spike-spk-001/rapport-2026-10-21.md, §4 ; inbox/spike-spk-001/java/src/main/java/spike/Main.java ; inbox/spike-spk-001/stage-c-java-sdk.log) : sous Copilot CLI 1.0.102 piloté par le Copilot SDK Java 1.0.25, le CLI n'approuve seul que ses lectures en mode `-p` ; sous le SDK, elles sont des demandes à part, et le premier essai s'arrêtait faute de les approuver. Le log de l'étape C montre 8 lectures et 10 commandes `uv` approuvées, et deux commandes refusées puis contournées par l'agent : `find … | head` (remplacée par `glob`) et `echo '…' | uv run …` (remplacée par une forme `uv run`). Que le here-string passe le filtre est une affirmation du rapport : le log réduit tronque les commandes et n'en montre pas le texte [hypothèse]. La règle de départ est [déclaré] (product owner d'agf-studio, 2026-10-21) dans adr-059, dont ce texte reprend le principe et le complète des observations du spike ; la liste de la méthode est [document] (agf-method/help/copilot.md). Le prototype a tourné avec un modèle seul (claude-haiku-4.5) et une seule demande (agf-opportunity) : les skills qui appellent d'autres outils que ces trois familles restent à observer au fil des stories [hypothèse]. Remplace adr-059.
- **Depuis :** 2026-10-21
- **Décidé par :** exécution headless
- **Remplace :** adr-059
- **Pas encore respectée par :** aucun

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
| `runs` | API | back end | à écrire par la feature qui le porte (`adr-058`) |
| Sorties JSON de `links.py` et `resolve.py` | données | agf-method (le back end ne les écrit pas) | `agf-method/scripts/` du vault |

- `vaults` : `GET /api/v1/vaults`, les vaults configurés par leur clé ; un vault qui ne s'ouvre pas le dit sur `artifact-list` et `vault-overview`, en `404` (`req-028#ac3`) ou `422` (`req-028#ac4`). `repositories` : `GET …/vaults/{vault}/repositories`, nom, remote sans credential, branche et rôle du repository, lu dans la section « Repositories » de cette architecture, `null` quand elle ne le décrit pas (`req-027`) ; quand l'architecture n'a pas de section « Repositories » ou ne se lit pas, chaque repository est renvoyé avec `role: null` et la réponse dit que la section manque `[hypothèse]` (`ftr-005#q6`).
- `artifact-list` : `GET …/vaults/{vault}/artifacts`, avec `?type=` et `?status=` ; clé, type, titre, statut, famille, fichier source (`req-015`, `req-019`, `req-030`). `vault-overview` : `GET …/vaults/{vault}/overview`, les comptes par type et par statut et les trois groupes de `req-030` (`[hypothèse]`, `experience#q17`).
- `artifact` : `GET …/artifacts/{key}`, frontmatter typé, corps markdown, statut, famille et fichier source (`req-016` à `req-019`). `artifact-links` : `…/links`, liens sortants et entrants (`req-020`, `req-021`).
- `artifact-graph` : `…/artifacts/{key}/graph`, et `vault-graph` : `GET …/vaults/{vault}/graph` ; nœuds (clé, type, statut, titre) et liens (source, cible, champ), nœud introuvable compris (`req-022`, `req-023`).
- `artifact-history` : `…/history`, des commits (identifiant, date, auteur, objet) ; `artifact-diff` : `…/diff?from=&to=` où `from` et `to` sont des identifiants de commit, `from` absent pour la version précédente ; un état (`changed`, `identical`, `first-version`), le changement de statut en deux pastilles et les segments du corps de genre `added`, `removed` ou `kept` avec leur texte : le front ne lit jamais le YAML (`req-024`, `req-025`, `adr-018`).
- Une route de lecture dont le script ou la lecture git échoue ou dépasse le délai répond `503` avec `Retry-After` et un code `<contrat>-unavailable`, sauf les liens, qui le disent par sens dans une réponse `200` (`req-028#ac5`, `ck:2-architecture#2-3-conception-d-api-rest@a02aa42`).
- `decision-log` : `GET …/vaults/{vault}/decisions`, des entrées (artefact d'origine, genre, ID, date, état ou raison, texte, rôle, décision remplacée ; `req-026`). `refresh` : `POST …/vaults/{vault}/refresh` (`architecture#q22`).
- `conversations` : `GET`, `POST …/spaces/{trigramme}/conversations`, `GET`, `PATCH …/conversations/{id}` (abandon et reprise, `ftr-002#d11`), `POST …/conversations/{id}/messages`, `POST …/conversations/{id}/interruptions` ; une conversation porte son espace, l'artefact de départ, son état et la fin de sa rétention (`req-048`, `req-051`, `req-053`). `conversation-stream` : `GET …/conversations/{id}/stream`, les événements de la session en `text/event-stream`, la cause d'un échec de session typée (`adr-055`, `req-056`). `conversation-review` : `GET …/conversations/{id}/review`, les changements proposés en segments par artefact touché, à une révision ; `POST …/conversations/{id}/merges`, « OK » sur la révision relue, asynchrone, puis `GET …/merges/{mergeId}`, qui dit ce qui bloque ; une résolution de conflit par l'agent demande un nouveau « OK » (`req-049`, `req-050`, `adr-049`, `ftr-002#d10`). Aucun verbe dans les chemins, `202` et `Location` pour un traitement asynchrone `[document]` (`ck:2-architecture#2-3-conception-d-api-rest@a02aa42`). Les contrats des espaces, de la connexion, des jetons et de la progression restent à écrire (`architecture#q33`).
- `runs` `[hypothèse]` (`adr-062`) : lancer un run de la factory pour une feature d'un espace (`POST` sur la ressource `runs` de l'espace), lire l'état d'un run (`GET` d'un run) et lister les runs d'un espace (`GET` de la collection) ; la demande porte l'espace, la feature, le profil et le budget, l'identité de l'utilisateur est celle de la session ; aucun détail de route avant la feature qui le porte, à écrire dans son dossier `contracts/` (`adr-058`, `architecture#q35`).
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

## Repositories

| Repository | Rôle | Contenu |
|---|---|---|
| `agf-studio-back` | back end | Le back end Spring Boot qui lit le vault et sert l'API HTTP décrite par `contracts/openapi.yaml` (`adr-058`) `[déclaré]` ; il a déjà ses routes de lecture des artefacts `[observé]` (`agf-studio-back:src/main/java/fr/bpifrance/agfstudio/infrastructure/in/web/`, `agf-studio-back:contracts/openapi.yaml`). Remote `https://github.com/sandbox/agf-studio-back.git`, branche `main` (`agf-method/config.toml`). |
| `agf-studio-front` | front end | Le front Angular, l'interface web qui appelle l'API du back end et affiche les artefacts du vault `[déclaré]` ; il a déjà l'affichage de la liste, de la page, des liens et de l'historique d'un artefact `[observé]` (`agf-studio-front:src/app/artifacts/`). Remote `https://github.com/sandbox/agf-studio-front.git`, branche `main` (`agf-method/config.toml`). |
| `agf-studio-acceptance` | tests d'acceptation | Le repository de tests d'acceptation, celui du tester : les scénarios Gherkin des requirements et leurs page objects, lus par la CI de la factory `[déclaré]` ; il ne porte encore qu'un `README.md` `[observé]` (`agf-studio-acceptance:README.md`). Remote `https://github.com/sandbox/agf-studio-acceptance.git`, branche `main` (`agf-method/config.toml`). |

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
