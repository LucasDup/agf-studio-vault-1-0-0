# Revue contradictoire de l'architecture logicielle d'agf-studio (2026-11-04)

Revue demandée par le product owner sur les repositories du vault, sans aucune modification d'artefact ni de code.
Le rapport est écrit dans `inbox/` à sa demande, à côté de `revue-adr-2026-10-31.md`.
Les constats à corriger sont à appliquer par les skills des artefacts concernés et par les stories, après arbitrage.

## Suivi des corrections

Le product owner a demandé de corriger les constats par priorité décroissante. État au 2026-11-04 :

| Constat | État | Preuve |
|---|---|---|
| C1 | **Corrigé et publié** : `main` local et remote identiques à `259b4cf`. Une session du 2026-11-03 avait laissé une fusion résolue mais non validée : elle a été reprise. Seule la boucle `retention` reste câblée ; `lifecycle` et `maintain` subsistent sans appel de production, à retirer avec leurs tests. | 2 393 tests sur l'état C2 : les 2 échecs sont connus et liés au poste |
| C2 | **Corrigé, non publié** : branche `fix/c2-lost-pod-merge` (`131714a`), refusée par une première relecture indépendante, puis acceptée après corrections. Le push vers GitHub a été refusé (`Permission denied (publickey)`). Le blocage était réel : les 3 premiers tests échouent sans la correction. | 28 tests de reprise, suite complète ci-dessus |

Résiduels de C2, non bloquants : après un redémarrage, le nettoyage des refs dépend encore d'une lecture utilisateur qui recrée le lien de session ; un PUSH `absent` sur un pod frais conservé reste refusé, dans une fenêtre très étroite.

Les 2 échecs de la suite : `LocalEvolutionGitTest…AskpassChannel` lit `/proc` et ne peut pas passer sur macOS ; `MongoRuntimeJournalTest…restart` exige `AGF_TEST_MONGO_CONTAINER`, et il passe quand elle est fournie.

Rectification de C1 : le rapport disait que clôture, rétention et rotation resteraient en double après une fusion textuelle ; la fusion reprise avait déjà tranché pour une seule boucle câblée.

Découvert en corrigeant : la VM Docker du poste est pleine à 99 % (59 Go), ce qui fait échouer MongoDB sur disque. Les tests ont tourné sur un MongoDB en mémoire ; aucun volume n'a été supprimé. Interdire les pushs directs sur `main` reste à régler dans GitHub.

E1, E3 et E16 sont liés : allonger les tours occupe davantage les 4 workers et rend visible le défaut de reconnexion. Ils seront traités ensemble.

## 1. Verdict

**Note de la méthode : `faible`** (deux constats critiques). Elle mesure le risque présent, pas la qualité du travail : le noyau est solide, c'est ce qui l'entoure qui ne tient pas.

Trois choses sont vraies en même temps :

1. **Le noyau d'effets est bon.** Intention durable avant git, ordres signés, preuves lues sur le remote, revue exacte : aucun double effet n'a été trouvé, et la sûreté ne repose pas sur l'horloge.
2. **L'architecture écrite n'est plus celle qui existe.** Le document décrit l'état d'avant ftr-015 : 15 lignes d'Écarts sur 26 sont périmées, et sept packages, dont le runtime durable, soit 46 % du code de production du back end, vivent hors des couches qu'adr-012 définit.
3. **Le chemin nominal est bien mieux traité que les pannes.** Plusieurs états n'ont aucune sortie, et la promesse « le même back end tourne sur EKS » n'est démontrée par rien.

Le système est plus sûr qu'il n'est disponible : quand une preuve manque, il refuse d'agir. C'est le bon biais pour la correction des données, mais un refus sans sortie finit par bloquer un utilisateur, parfois tout un espace.

Le risque le plus urgent n'est pas technique : **aucune version du back end ne sert aujourd'hui tout le front** (C1).

## 2. Ce que la revue a lu

| Repository | Commit lu | État | Taille |
|---|---|---|---|
| agf-studio-back | `4ec7f93` | diverge d'`origin/main` `34b8302` : +22 / −13, 7 conflits | prod 261 fichiers, 22 683 lignes ; tests 221 fichiers, 27 597 lignes |
| agf-studio-front | `a065557` | égal au remote | prod 96 fichiers, 8 809 lignes TS ; tests 12 856 lignes |
| agf-studio-acceptance | `0d0dd39` | égal au remote, dernier commit le 23/10 | 61 features, 273 scénarios, 1 835 steps |
| vault | `fc9756f` | | 29 ADR `accepted` ou `proposed` lus par sondage |

Hors périmètre : `bmad-ihm`, `agf-studio-back-local-chat` et les worktrees, sauf pour les compter.

**Méthode.** Cinq relecteurs indépendants en contexte neuf : structure du back, runtime en angle adversaire, front, coutures entre repositories, vérification des affirmations du document contre le code et le web. Lints et `agf-method check` : 0 erreur, 37 avertissements, 36 informations.

**Lire les constats ainsi.**
- `[revérifié]` : l'Architect a relu lui-même le code cité.
- `[relecteur]` : rapporté avec sa preuve, non relu.
- **Rien n'a été exécuté** : ni build, ni test, ni conteneur. Tous les scénarios de panne viennent de la lecture du code. Une preuve à l'exécution reste à apporter avant toute correction lourde.
- Les numéros de ligne valent pour le commit lu ; `…/` vaut `src/main/java/fr/bpifrance/agfstudio/`.
- Les constats du back ont été recontrôlés sur `origin/main`, dans son état au dernier fetch (2026-11-03, 23:43) : 11 points sur 12 y sont présents, seul le filtre de session de la liste y est corrigé (`eedfa37`). Le constat E5 n'a pas été recontrôlé.

| Dimension | Verdict |
|---|---|
| Intégrité des effets (git, intentions, signatures) | solide |
| Domaine et lectures du vault | correcte |
| Secrets | correcte |
| Structure du front | correcte |
| Hexagone sur le cœur d'écriture | mince |
| Contrats entre repositories | mince |
| Portabilité vers EKS | mince |
| Reprise après panne | cassée |
| Vérité intégrée entre repositories | cassée |
| Acceptation de bout en bout | cassée |
| Livraison reproductible | cassée |
| Document d'architecture | cassée |

## 3. Ce qui tient, à ne pas toucher

- **Noyau d'effets.** Intention écrite avant l'effet, PUSH et MERGE jamais renvoyés à l'aveugle, gardes `force-with-lease` explicites. L'expiration seule n'autorise rien : le fencing repose sur la génération et l'arrêt prouvé. `[relecteur]`
- **Un seul écrivain par collection, avec compare-and-set.** Réserve : `cliStopped` et `returnedBy` débordent sur `runtime-public-operations` sans transaction. `[relecteur]`
- **Domaine quasi pur** : aucune dépendance à Spring, une seule à Jackson ; le SDK Copilot est confiné à `out/agent`. `[relecteur]`
- **Peu de copier-coller textuel** et aucune classe morte. `[relecteur]`
- **Conformité des routes** : 72 mappings Spring sur 73 sont au contrat, et l'exception est volontaire. Le travail manuel est très discipliné, ce qui rend les constats sur les contrôles automatiques moins urgents qu'ils n'en ont l'air. `[relecteur]`
- **Front moderne et prudent** : 100 % standalone, 38 composants OnPush sur 40, aucun cycle entre fichiers, `requestId` conservé, aucun rejeu automatique, aucun `bypassSecurityTrust`. `[relecteur]`

## 4. Les constats critiques

### C1 · Aucun `main` du back end ne sert le front

`agf-studio-back` a deux `main` divergents depuis `5d63bb7`, et le front a besoin des deux. `[relecteur]` pour la divergence, `[revérifié]` pour le côté local.

- `POST …/interruptions` v2, appelé par `agf-studio-front:src/app/runtime/runtime-interruption.ts:10`, n'existe que sur `origin/main` : il est absent de `RuntimeV2Controller` en local.
- `/changes`, deux routes `activity` et `repository-credentials` n'existent qu'en local.
- **Le plus grave n'est pas le conflit, c'est le doublon** : clôture, rétention et rotation existent chacune sous deux implémentations distinctes (sty-104 sur le remote, cycle de vie en local). Une fusion textuelle laisserait deux états du même objet.

Aucun mécanisme ne détecte une paire back-front incompatible, et 22 commits n'existent qu'en local.

**Correction.** Après un fetch, choisir **une** implémentation par sujet avant de résoudre les 7 conflits, pousser, puis interdire tout `main` divergent. Contrôler aussi les 5 worktrees qui gardent des commits uniques (`ftr-007-login`, `sty-095-096`, `sty-099-runtime-conversation`, `sty-103-runtime-recovery`, `sty-099-desktop-tracer`).

### C2 · Un pod perdu pendant « OK » bloque la conversation et tout l'espace

`agf-studio-back:…/infrastructure/runtime/RuntimeRecovery.java:784` `[revérifié]`

Scénario : le pod est évincé pendant le rebase, le contrôle ou la fusion. L'intention MERGE reste `DISPATCHED` ou `UNKNOWN`. Sur ce chemin, la reprise lève `publication-unproven` à chaque essai, sans jamais lire le remote, et la clôture lève `cleanup-effects-unproven` (`:625`). Le verrou d'espace reste pris, et `acquireSpace` répond `LOCKED` à tous les membres (`RuntimeJournalService.java:732`).

Ces deux refus ne sont cités par aucun test : le chemin n'est pas couvert. Reste à établir à l'exécution : si la tâche périodique d'`origin/main` (`sweepRetention`, `resumeCleanups`) libère ce verrou.

**Correction.** Pod absent signifie aucun écrivain : lire `main` sur le remote, terminer si la tête en descend, sinon refuser et libérer le verrou. À écrire d'abord comme un test d'injection de panne.

## 5. Les constats de gravité élevée

### Exploitation du runtime

| # | Constat | Preuve | Correction |
|---|---|---|---|
| E1 | **Un tour d'agent est plafonné à 120 s.** Au-delà, la session se ferme et la reprise lourde démarre. Un skill d'agf-method dépasse probablement ce délai `[hypothèse]`, donc l'usage normal déclenche le chemin de panne. Relevé `moyenne` par le relecteur, remonté ici. | `…/infrastructure/out/agent/RuntimeCopilotSession.java:91` `[revérifié]` | Délai d'inactivité entre deux événements, pas de durée totale. |
| E2 | **Le verrou d'espace dépend d'un seul utilisateur absent.** Back end tué pendant « OK » : seule la reprise du propriétaire reprend le verrou. adr-024 l'interdit. Sur `origin/main`, ce propriétaire retrouve au moins sa conversation (`eedfa37`). | `RuntimeJournalService.java:732`, `…/infrastructure/runtime/RuntimeRecords.java:67` `[revérifié]` | Réconciliateur serveur indépendant de toute session. |
| E3 | **Un utilisateur peut affamer tous les espaces.** 4 workers globaux, chacun bloqué sans délai sur `gate.lock()` : pendant une fin de 10 minutes, trois revues de la même conversation gèlent le pool. | `…/infrastructure/runtime/RuntimeConversations.java:82,198` `[revérifié]` | File par conversation, `tryLock` borné, pools séparés. |
| E4 | **Les ressources retenues ne sont jamais collectées.** Le plafond de 8 réseaux compte les pods retenus : après un redémarrage à 8 pods, plus aucune ouverture. Une panne pendant `open` laisse `ALLOCATING` sans reprise ni clôture. | `…/infrastructure/runtime/DockerConversationPods.java:400` `[revérifié]` ; `RuntimeRecovery.java:126` `[relecteur]` | Réconcilier tout agrégat ouvert au démarrage, TTL sur les restes. |
| E5 | **Un push refusé durablement n'a pas d'issue.** Un refus GitLab (hook, règle d'auteur) laisse `PENDING_PUSH`, qui bloque tour, revue et fin, en boucle. adr-025 prévoit `perdue`. | `RuntimeRecovery.java:563` `[relecteur]`, refus GitLab supposé | Refus explicite du remote : `perdue` sur décision de l'utilisateur, abandon permis. |

### Structure et portabilité

| # | Constat | Preuve | Correction |
|---|---|---|---|
| E6 | **Le cœur d'écriture est hors de l'hexagone.** Aucun cas d'usage d'écriture dans `application` ; domaine et application pèsent 20 % du code. `RuntimeConversations` : 1 811 lignes, 51 méthodes publiques, 78 `catch`, constructeur à classes concrètes. Le paradigme protège les lectures, pas ce qui compte. Relevé `critique` par un relecteur : ramené à `élevée`, car rien n'est cassé aujourd'hui. | `RuntimeConversations.java:184` `[revérifié]` | Extraire `application/conversation` et des ports pod, auxiliaire et records, tranche par tranche, derrière les tests existants. |
| E7 | **« Le même back end sur EKS » n'est pas tenu.** Aucun port runtime. Suspension, rotation et clôture après fusion passent par une relance sur volumes retenus et par stdin. Avec `emptyDir`, `restartPolicy: Never` et sans `pods/attach`, cela n'existe pas. | `RuntimeRecovery.java:240` `[revérifié]` ; effets EKS `[hypothèse]`, EKS non essayé | Voir la décision 1. |
| E8 | **Aucun garde sur les règles.** Pas d'ArchUnit ; 7 packages hors couches (69 fichiers, 10 385 lignes), alors qu'adr-012 exige une décision pour toute couche ajoutée. 27 imports entre adapters sortants, un cycle de 6 packages. | `agf-studio-back:pom.xml` `[revérifié]` pour ArchUnit, le reste `[relecteur]` | ArchUnit en CI avec gel des violations existantes, puis un ADR ou un déplacement. |
| E9 | **Neuf dimensions de configuration.** 768 combinaisons théoriques pour 4 à 5 modes utiles, contrôles de démarrage dispersés dans 4 classes. | `…/infrastructure/runtime/RuntimeProductionConfiguration.java:23` `[relecteur]` | Un enum `RuntimeMode` et une seule configuration validée au démarrage. |
| E10 | **Les routes de l'accueil manquent sous `local-full`.** `HomeReadController` exige le profil `local`, que `ci/local-full` n'active pas, alors que le front les appelle. Le test de graphe active ce profil et masque l'écart. Retirer `@Profile` seul étendrait l'exception `adr-008`, bornée à ce profil. | `…/infrastructure/in/web/HomeReadController.java:12` `[revérifié]` | Trancher à la revue d'`adr-008` du 2026-11-15, puis aligner le test sur `ci/local-full`. |

### Contrats, acceptation, livraison

| # | Constat | Preuve | Correction |
|---|---|---|---|
| E11 | **`ci/contract` compare le contrat à lui-même.** `/v3/api-docs` ressert le fichier embarqué : trois opérations sans code passent (`getMerge`, `interruptions` v2, `confirmations`). Sa base est un tag de 263 commits de retard. | `…/VersionedContractCustomizer.java:41`, `agf-studio-back:ci/contract:30`, `agf-studio-back:pom.xml:79` `[revérifié]` | Test bidirectionnel `RequestMappingHandlerMapping` contre `openapi.yaml`, plus comparaison des schémas sans le customizer. |
| E12 | **L'acceptation ne garde plus rien.** 0 appel `/api/v2`, 6 features couvertes sur 27, jusqu'à 68 scénarios ftr-002 en 404, `/internal/clock` absent du back end, noms de variables encore marqués `[hypothèse]`, ADR cités sous d'anciens numéros (`adr-053`, `adr-070`). Rien ne la déclenche. | `agf-studio-acceptance:compose.yaml:39,56` `[revérifié]`, les comptes `[relecteur]` | Reporter sur `local-full` et v2, ou archiver ; puis en faire un contrôle bloquant. Un test qui ne tourne pas coûte sans rien prouver. |
| E13 | **Aucune pile unique reproductible.** 11 Dockerfiles dont 6 sans digest, aucun pipeline, l'image attendue par compose n'installe pas `agf-method`, `ci/local-full` ne gère pas le front. | `agf-studio-back:.agf/app.Dockerfile:5` `[relecteur]` | Un compose racine et un manifeste épinglant trois commits et les digests, dans un vrai pipeline. |

### Front

| # | Constat | Preuve | Correction |
|---|---|---|---|
| E14 | **La relecture v2 contredit adr-017.** adr-017 : un échec de `parse` ou une divergence avec le manifeste « interdit OK ». Le v1 le fait ; en v2, l'échec est avalé et `canApprove` n'en tient pas compte. Ni rendu diff2html, ni téléchargement. L'utilisateur peut approuver ce qui ne s'affiche pas correctement. | `agf-studio-front:src/app/runtime/runtime-review-presentation.ts:22`, `runtime-tracer.store.ts:216`, à comparer à `conversation/workflow.service.ts:36` `[revérifié]` | Propager l'échec dans `canApprove`, réutiliser `RawPatchComponent`. |
| E15 | **Une image Markdown est un canal d'exfiltration, et aucune CSP n'existe.** `image` n'est pas surchargé dans le rendu, et une réponse d'agent passe par `[innerHTML]`. Un contenu du vault qui influence l'agent peut faire charger une URL externe. Aucun en-tête de sécurité côté nginx ni back end, contre la Convention du document. | `agf-studio-front:src/app/artifacts/markdown.ts:25`, `agf-studio-front:.agf/` et `agf-studio-back:src/main` `[revérifié]` ; chargement réel `[hypothèse]` | Images distantes rendues en lien, CSP `img-src 'self' data:`, en-têtes obligatoires. |
| E16 | **Les fermetures normales consomment le budget de reconnexion.** Le back ferme le flux à 25 s, chaque fin compte, seul `refresh` remet à zéro : après environ 2 min 40 sans relecture, le flux s'arrête et reste `retrying`. Le plafond E1 masque ce défaut pendant un tour ; **corriger E1 le rendrait visible**. Les deux vont ensemble. | `agf-studio-front:src/app/runtime/runtime-tracer.store.ts:1030`, `…/infrastructure/runtime/RuntimeV2Controller.java:202` `[revérifié]` | Remettre à zéro à l'ouverture, ne compter que les échecs. |
| E17 | **Un store-dieu de production s'appelle « tracer ».** 1 077 lignes, 38 signals, 32 méthodes async, callback qui masque une dépendance mutuelle. Le composant tracer est un diagnostic, son store est le chemin de production. | `agf-studio-front:src/app/runtime/runtime-tracer.store.ts:51` `[relecteur]` | Renommer, extraire commandes, gardes pures et lecteur de flux. |

### Gouvernance

| # | Constat | Preuve | Correction |
|---|---|---|---|
| E18 | **Le document ne décrit plus le code.** 15 Écarts périmés sur 26, dont 6 résolus ou faux encore listés ; il annonce 7 opérations pour 75, un seul `README.md` pour l'acceptation, une image d'auxiliaire qui n'existerait pas. 634 lignes pour une cible de 300. Il induit en erreur tout agent qui le lit. | Annexe A `[relecteur]`, points majeurs `[revérifié]` | Réécrire Paradigme, Repositories, Interfaces et Écarts depuis le code. |
| E19 | **Du code actif sous des ADR seulement proposés, et des décisions sans ADR.** adr-028 et adr-029 sont `proposed` mais construits. `local-full`, `runtime-slice` et `/api/v2` n'apparaissent dans aucun ADR. | `agf-studio-back:ci/local-full:499` `[relecteur]` | Accepter ou refuser avant sty-106 ; un ADR profils et versionnement. |
| E20 | **Socle hors support, à 11 jours de sa revue.** Spring Boot 3.5.3 (OSS fini le 2026-06-30, dernière 3.5.16, courante 4.1.2) ; nginx 1.27 en fin de vie depuis 2025-06-24 ; Angular 20 en LTS jusqu'au 2026-11-28. La parade d'`adr-002` (« revue avant la première feature construite ») n'a pas été tenue. | Annexe B `[relecteur]`, sources web non recontrôlées | Décision 4. |

## 6. Constats de gravité moyenne

| # | Constat | Emplacement | Correction |
|---|---|---|---|
| M1 | Deux conversations v1 et v2 (2 462 lignes et 19 routes contre 28 routes), aucun `deprecated`, aucune date de retrait. Pas d'abstraction commune à créer pour deux implémentations. | `…/infrastructure/local/LocalChatController.java:16` | Décision 2. |
| M2 | Second lecteur du vault en Java : la regex lit les entrées Markdown, et 8 champs de lien sont codés en dur (manquent `contributes_to`, `journeys`, `kpis`, `scope`, `supersedes`). Déjà noté aux Écarts, mais `entries list` et `links artefacts` existent. | `…/infrastructure/out/vault/FileSystemDecisionLogAdapter.java:40`, `FileSystemArtifactReaderAdapter.java:46` `[revérifié]` | Passer par les commandes de la méthode et `resolve --artefact`. |
| M3 | Versions de méthode contradictoires : le back accepte 0.12.0, `attest.py` exige 0.11.0, le poste a 0.12.0. Pin répété dans 11 fichiers de build et 27 tests. | `agf-studio-back:container/attest.py:13` | Un `versions.json` unique. |
| M4 | Types du front écrits à la main (164), 33 appels `http<T>` sans validation, `jsonString` recopie Jackson. | `agf-studio-front:src/app/runtime/runtime-model.ts:4`, `runtime-resolution.ts:185` | Types générés depuis un commit épinglé, vecteurs dans `contracts/`. |
| M5 | Motif « demande incertaine » recopié, deux parseurs SSE, deux interfaces de revue. La règle de trois est franchie. | `agf-studio-front:src/app/conversation/workflow.service.ts:49` | Une primitive `guardedRequest` et un lecteur SSE commun. |
| M6 | Deux sources de vérité pour les brouillons : brouillon perdu après changement de vault. | `agf-studio-front:src/app/runtime/runtime-workspace.service.ts:183` | Une seule Map, dans le store. |
| M7 | Frontières du front sans outil : cycle `artifacts`↔`runtime`, `WorkspaceComponent` à 23 imports, ni ESLint ni Prettier. Harnesses hors CI, 13 sur 15 sur la seule route tracer. | `agf-studio-front:src/app/artifacts/method-help.component.ts:6` | `core/` et `shared/`, règle d'imports, harnesses en CI. |
| M8 | Chaque lecture d'artefact écrit dans le journal (cinq CAS, une intention, deux messages), sans compaction ; à 4 096 messages ou 8 Mio, un effet ne se règle plus. Le flux relit l'agrégat deux fois toutes les 150 ms et ne porte pas le `:hb` de la Convention. | `…/domain/runtime/journal/Journal.java:258`, `RuntimeV2Controller.java:202` | Canal de lecture signé, compaction, réserve de règlement. |
| M9 | Trente minutes sans message suspendent une conversation pendant une attente humaine : reçus remplacés, fusion `blocked`. | `RuntimeConversations.java:133` | Exclure les attentes humaines. |
| M10 | Code d'acceptation dans le chemin de production (`readOnlyAcceptance`, `acceptance-pod-logs`, refusé seulement en `local-full`). | `RuntimeConversations.java:184,360` | Décorateur fourni depuis `src/test`. |
| M11 | Répétitions sans abstraction : 11 `ProcessBuilder`, 8 sites HMAC, 35 `new ObjectMapper`. À l'inverse, 11 `UseCase` à une seule implémentation, utilisés par 11 contrôleurs sur 23. | `…/infrastructure/out/evolution/LocalEvolutionGit.java:830` | `BoundedProcess` et un helper crypto ; généraliser ou retirer les `UseCase`. |
| M12 | Conventions de données divergentes : `<data>/<space>/vault` contre `vaults/<trigramme>/`, `~/.local/share` contre `~/.agf-studio`. La connexion éteinte d'adr-025 n'existe pas sous `local-full`. | `ReadCloneConfiguration.java:42`, `agf-studio-back:ci/local-full:495` | Aligner le code ou l'ADR. |

## 7. Complexité : ce qui est mérité, ce qui ne l'est pas

**Essentielle, à garder :** journal d'intentions, ordres signés, preuves distantes, revue exacte, verrou d'espace. Un agent qui écrit dans le dépôt d'un client justifie cette rigueur.

**Accidentelle, à retirer :** la pile de relance, environ 1 100 lignes et un registre de claims. Elle existe parce que `stopPrevious` arrête aussi l'auxiliaire (`DockerConversationPods.java:381-386`), contre adr-025. Un `FENCE` sur l'auxiliaire vivant, permis par le contrat, la supprime pour le cas courant, et **réduit aussi le risque EKS** (E7). `[relecteur]` C'est le meilleur levier du rapport : moins de code et moins de risque.

**Ce qu'il ne faut pas faire.**
- Pas de monorepo maintenant : il ne réglerait ni la divergence de `main` ni l'absence de gate. À réévaluer si l'essentiel des stories reste à cheval sur back et front une fois le manifeste en place.
- Pas de microservices ni de second module Maven généralisé : seul l'auxiliaire justifie un module, car `container/auxiliary/package-runtime.sh:14-16` l'isole déjà en copiant des dossiers.
- Pas d'abstraction commune entre v1 et v2 : il faut retirer v1, pas l'unifier.
- Pas de multi-réplica : la mémoire de processus (sessions, verrous, `live`) est acceptable à un seul exemplaire. Le coût réel à dire au product owner : chaque déploiement interrompt tout le monde.

## 8. Décisions à prendre

| # | Décision | Recommandation | Échéance |
|---|---|---|---|
| 1 | EKS reste-t-il « le même back end » ? | Oui, mais à prouver : un spike court sur un vrai cluster (`emptyDir`, pas d'attach, contrôle sous `restricted`) avant de construire davantage sur Docker. Il répond aussi à `architecture#q43` et `architecture#q45`. Sinon, dire que le MVP est Docker sur un hôte unique. | Avant sty-106 |
| 2 | Quand v1 s'arrête-t-il ? | Dater son retrait à la preuve de sty-106 ; `adr-009` se revoit le 2026-11-15. | 2026-11-15 |
| 3 | adr-012 s'étend-il au runtime ? | Oui : un nouvel ADR de couches, qui ramène le runtime sous l'hexagone. Sinon, l'écrire comme exception. | Avant toute nouvelle story du runtime |
| 4 | Quel socle ? | Passer à Spring Boot 3.5.16 et nginx ≥ 1.30 tout de suite, à faible coût ; décider Spring Boot 4 et Angular à la revue d'`adr-002`. Le standard Angular 19.x étant lui-même hors support, le signaler au propriétaire de la contrainte. | 2026-11-15 |
| 5 | adr-028 et adr-029 ? | Accepter ou refuser : le code les applique déjà. | Avant sty-106 |

## 9. Ordre conseillé

**Maintenant.**
1. Réunir les deux `main` du back (C1). Rien de ce qui suit n'a de sens avant.
2. Mises à jour de faible coût : Spring Boot 3.5.16, nginx, CSP et en-têtes (E15, E20).
3. Corrections bornées du front et du tour : E14, E1 et E16 ensemble.
4. Décisions 2, 4 et `adr-008` à la revue du 2026-11-15.

**Avant d'activer `local-full` (sty-106).**
5. Sorties de panne, chacune par un test d'injection : C2, E2, E4, E5.
6. Isoler les pools (E3).
7. Contrat bidirectionnel (E11) et ArchUnit en gel (E8).
8. Spike EKS et décisions 1, 3, 5.

**Ensuite.**
9. `FENCE` sur auxiliaire vivant, puis retrait de la pile de relance.
10. Extraction de `application/conversation` (E6) et enum de mode (E9).
11. Découpe du store (E17), types générés (M4), pile reproductible (E13), acceptation v2 (E12), retrait de v1.

La réécriture du document (E18) peut démarrer tout de suite, en parallèle : elle ne dépend que du résultat de C1.

## 10. Ce qui n'a pas été vérifié

- Tout comportement à l'exécution, et EKS, GitLab réel, SDK Copilot sous charge.
- Lus en survol seulement : `AuxiliaryCompletion`, `AuxiliaryResolution`, `RuntimeCompletionReports`, le superviseur Python.
- Le contrat a été comparé au code sur méthode et chemin, pas sur les schémas.
- Taille du bundle à jour : `dist/` date du 02/11 (831 Ko en initial, au-dessus du budget d'alerte de 500 Ko).
- Durée de la suite de tests, couverture réelle des combinaisons de configuration.
- Exploitabilité des CVE citées ; la disponibilité générale du SDK Java.
- Dates de support : endoflife.date est une source secondaire.

**Écarts de la revue elle-même.**
- `findings.md` prévoit un résultat sans fichier de rapport : celui-ci existe à la demande du product owner.
- Les relecteurs ont utilisé git et des commandes de lecture hors de la règle des commandes de la méthode, et l'Architect a lancé un `find` sur le vault.
- Le relecteur des coutures a lancé `git merge-tree --write-tree` : des objets non référencés restent dans `.git` d'`agf-studio-back`, sans effet sur les refs ni le code, et `git gc` les retirera.

## Annexe A · Écarts du document périmés

Références aux lignes d'`ARCHITECTURE.md` au commit `fc9756f`. 11 lignes restent vraies.

| Ligne | adr | État | Preuve |
|---|---|---|---|
| 209 | adr-027 | partiel | sty-107 `done`, preuve fournisseur absente |
| 210 | adr-012 | partiel | 10 ports sortants ; ArchUnit toujours absent |
| 213 | adr-023 | partiel | `ManagedReadClones.java:48` ; pas de `refresh` |
| 214 | adr-001 | résolu | tokens dans `styles.css`, polices avec licences |
| 215 | prototype | partiel | mémoire seulement en `local-ephemeral` |
| 216 | adr-024 | partiel | `container/auxiliary/Dockerfile` ; vrai pour l'éphémère |
| 217 | adr-003, adr-022 | partiel | pods Docker ; OAuth absent |
| 219 | adr-025 | partiel | `ci/local-full:436` sur 127.0.0.1 ; EKS absent |
| 221 | adr-028 | partiel | sty-104 `done` |
| 224 | jeton de lancement | résolu | `LocalOriginFilter.java:23` |
| 225 | validateur | résolu | `ArtifactKey.java:8` |
| 229 | adr-018 | partiel | `MongoSpaceStore`, pseudonyme ; ni membre ni saut du guide |
| 230 | adr-019 | résolu | `AesGcmSecretCipher.java:33` |
| 231 | adr-004 | faux | les routes sont dans `openapi.yaml:1222,2100` |
| 233 | adr-005, adr-025 | résolu | `LoginController.java:31`, `SECRET_FOUND` |

Hors tableau, faux : lignes 14, 17, 75, 81, 185, 195 à 199. Lignes 107 à 110 : `space-setup`, `space-code-repositories` et `conversation-attachments` pointent vers `openapi.yaml`, où ces routes n'existent pas. Non cités par le document : `infrastructure/{runtime,login,gitlab,repository,secret,auxiliary,contract}` et, côté front, `credentials`, `launch`, `progression`, `runtime`, `session`.

Ports : 19 existent, dont 9 hors de `domain/port/outbound`, contre la Convention. `AgentRuntimePort`, `IdentityPort`, `UsageEventPort`, `GitLabTokenPort` et `FactoryRunPort` sont nommés mais absents.

## Annexe B · Pile et dates

Relevé du relecteur de vérification le 2026-11-04, non recontrôlé.

| Élément | En place | Situation |
|---|---|---|
| Spring Boot | 3.5.3 | OSS fini le 2026-06-30, dernière 3.5.16, courante 4.1.2 |
| Java | 21 (acceptance en 25) | Temurin 21 soutenu jusqu'en 2029-12 |
| Angular | 20.3.34 | LTS jusqu'au 2026-11-28, dernière 22.2.4 ; standard 19.x hors support depuis 2026-05-19 |
| Karma | utilisé | déprécié |
| Copilot SDK Java | 1.0.25 | stable 1.0.28 ; dépôt archivé, déplacé dans `github/copilot-sdk` |
| JGit | 6.10.1 | dernière de la 6.10 ; dernière 7.8.0 |
| marked | 15.0.0 | dernière 18.1.3 |
| MongoDB | 8.0.12 ; `mongo:8` non épinglé en acceptance | dernière 8.0.34 |
| nginx | 1.27 | fin de vie le 2025-06-24 |

| Échéance | Sujet |
|---|---|
| dépassée (2026-11-02) | `architecture#q47`, revue du protocole |
| 2026-11-15 | revues d'`adr-002`, `adr-008`, `adr-009`, `adr-027` |
| 2026-11-16 | `adr-026` (proposé) |
| 2026-12-01 | `adr-011` |
| 2026-12-22 | `adr-005` |
