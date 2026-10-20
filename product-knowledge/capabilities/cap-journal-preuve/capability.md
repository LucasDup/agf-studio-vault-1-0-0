---
id: cap-journal-preuve
type: capability
title: Journal d'approbations et preuve
status: retired
template_version: 3
---

# cap-journal-preuve · Journal d'approbations et preuve

## Finalité

**Intention :** Le produit peut prouver qui a décidé quoi, quand et sur quel contenu, avec une intégrité vérifiable et indépendante du dépôt source.

**Réussite :** Chaque approbation est enregistrée dans un journal chaîné par hash, archivé hors de la base, accompagné d'un instantané de l'artefact, et la preuve survit à la suppression du dépôt Git.

## Utilisateurs servis

- **Auditeur** : exploite le journal pour vérifier qui a validé quoi et intègre son contenu dans l'export forensique.

## Frontière

**Inclut :**

- Entrées du journal chaînées par hash de précédent, chaînage détectable de rupture.
- Archivage WORM (write-once) hors de la base de production.
- Instantané SHA-256 et contenu complet de l'artefact à chaque approbation.
- Enregistrement des tentatives refusées (auto-approbation, rôles incompatibles).
- Rétention du journal selon les règles de conformité (année fiscale, délai de prescription).
- Exploitation du journal après suppression du dépôt Git.
- Détection et alerte de rupture de chaîne.

**N'inclut pas :**

- La génération de commentaires sur le commit : voir `cap-validation`.
- L'interface utilisateur de consultation du journal hors audit : voir `cap-audit`.
- L'approbation électronique qualifiée : hors périmètre.

## Provenance

- Code : `bmad-ihm:backend/src/main/java/tech/bank/bmadihm/application/eventlog/EventLogWriter.java` `[observé]`
- Code : `bmad-ihm:backend/src/main/java/tech/bank/bmadihm/application/eventlog/ChainStateVerificationService.java` `[observé]`
- Code : `bmad-ihm:db/migration/V000000000007__add_sync_tracking_to_projects.sql` `[observé]`
- Planification : BMAD PRD, FR27, FR28, FR29, FR30, FR31, FR32, FR33, FR34, FR35, FR36 (2026-10-14) `[document]`

## Questions ouvertes

- **q1** · 2026-10-20 · open · À propos de req-003 : que reçoit l'appelant quand l'écriture du journal est refusée faute de signature, et l'Approbation en cours est-elle alors refusée ? EventLogWriter signe avant l'INSERT dans une transaction, donc l'erreur se propage (bmad-ihm:backend/src/main/java/tech/bank/bmadihm/application/eventlog/EventLogWriter.java) [observé] ; ce que fait ApprovalService de cette erreur n'a pas été lu. Aucun délai d'attente propre aux appels Vault Transit n'est connu [document] (opp-004).
  - Posée par : exécution headless
  - Responsable : sponsor
  - Bloquante : non
- **q2** · 2026-10-20 · open · À propos de req-004 : quand le calcul rétroactif s'exécute-t-il ? Le commentaire du code annonce une activation par drapeau, désactivée par défaut en production, mais le code lance le calcul au démarrage dès qu'une entrée n'a pas de hash et ne lit aucun drapeau (bmad-ihm:backend/src/main/java/tech/bank/bmadihm/application/eventlog/EventLogHashChainBackfillJob.java) [observé]. Il s'exécute aussi dans une seule transaction : une interruption annule tout et la relance recommence au début [observé].
  - Posée par : exécution headless
  - Responsable : sponsor
  - Bloquante : non
- **q3** · 2026-10-20 · open · À propos de req-005, req-006 et req-007 : quel délai de signalement l'exploitation attend-elle ? Aucune source ne le donne ; les 15 minutes retenues sont [hypothèse], alignées sur la relève de secours de 15 minutes (adr-011). Le code ne contient aucune requête de rapprochement ni de tâche planifiée pour ces signaux, seulement un message de log qui la décrit (bmad-ihm:backend/src/main/java/tech/bank/bmadihm/application/eventlog/EventLogWriter.java) [observé] ; il expose déjà un compteur de rupture de chaîne (bmad-ihm:backend/src/main/java/tech/bank/bmadihm/application/eventlog/ChainStateVerificationService.java) [observé].
  - Posée par : exécution headless
  - Responsable : Admin
  - Bloquante : non
- **q4** · 2026-10-20 · open · À propos de req-006 : à partir de combien de partitions à venir faut-il alerter, et le journal du système est-il concerné ? Le journal d'approbations est créé avec 12 partitions d'avance (premake = 12, bmad-ihm:db/migration/V000000000018__partition_event_log_by_ts_utc.sql) [observé] et le journal du système avec la même avance (bmad-ihm:db/migration/V000000000023__partition_system_log_by_ts_utc.sql) [observé] ; le seuil de 6 est [hypothèse] (la moitié de l'avance). Une maintenance en défaut ne casse l'INSERT que 12 mois plus tard [document] (opp-002).
  - Posée par : exécution headless
  - Responsable : Admin
  - Bloquante : non
- **q5** · 2026-10-20 · open · À propos de req-007 : le signal doit-il aussi compter l'échec de lecture du contenu chez le serveur Git ? Aujourd'hui seule une exception interne écrit snapshot_capture_failed dans le journal du système ; une lecture Git qui échoue renvoie null, et la capture se termine par un simple message de log sans aucune trace dans le journal du système (bmad-ihm:backend/src/main/java/tech/bank/bmadihm/application/snapshot/ArtifactSnapshotCaptureService.java, bmad-ihm:backend/src/main/java/tech/bank/bmadihm/adapter/out/git/GitContentFetcherAdapter.java) [observé]. [hypothèse] ac1 pose que oui, car c'est la cause la plus probable d'un snapshot manquant.
  - Posée par : exécution headless
  - Responsable : Admin
  - Bloquante : non
- **q6** · 2026-10-20 · open · À propos de req-011 : combien de tentatives, quelle attente, et la nouvelle tentative peut-elle retarder la réponse à l'Approbation ? Aujourd'hui la copie part une fois, après le commit, dans le fil de la requête, et un échec est seulement journalisé (bmad-ihm:backend/src/main/java/tech/bank/bmadihm/application/eventlog/EventLogWriter.java) [observé] ; les valeurs de ac2 (3 tentatives, 500 ms, facteur 2) sont reprises de la nouvelle tentative des appels aux API Git (bmad-ihm:backend/src/main/resources/application.yml) [observé] et restent [hypothèse] pour le WORM. Le fait qu'un échec définitif ne fasse pas échouer la requête (fail-open) est la question ouverte architecture#q4 : ce requirement ne la tranche pas. Le chemin d'échec de la copie WORM demandé par opp-001 est démontré par les critères de req-005 et de ce requirement.
  - Posée par : exécution headless
  - Responsable : sponsor
  - Bloquante : non

## Décisions

- **d1** · 2026-10-20 · Passage au statut retired confirmé : Aucun requirement du dossier n'est `proposed` ou `active`. ; Aucune feature `draft`, `validated`, `ready` ou `in-progress` n'a de requirements dans cette capability. ; Aucun KPI ou aucune opportunity `active` ne nomme encore cette capability comme périmètre ou comme capability touchée ; sinon ils sont d'abord repointés. ; `cap-nfr` ne peut jamais être retirée.
  - Raison : confirmé par coordinateur
  - Décidé par : coordinateur
