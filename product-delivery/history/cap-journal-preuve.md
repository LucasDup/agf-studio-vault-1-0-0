# Historique : cap-journal-preuve

Décisions et questions sorties de l'artefact ou conservées de la session : répondues, abandonnées, remplacées, corrigées ou jugées utiles à tous.
Ce fichier est écrit par les scripts, jamais à la main.

## Décisions

## Questions ouvertes

Origine : cap-journal-preuve · dropped · - · - · r1
- **q1** · 2026-10-20 · dropped · À propos de req-003 : que reçoit l'appelant quand l'écriture du journal est refusée faute de signature, et l'Approbation en cours est-elle alors refusée ? EventLogWriter signe avant l'INSERT dans une transaction, donc l'erreur se propage (bmad-ihm:backend/src/main/java/tech/bank/bmadihm/application/eventlog/EventLogWriter.java) [observé] ; ce que fait ApprovalService de cette erreur n'a pas été lu. Aucun délai d'attente propre aux appels Vault Transit n'est connu [document] (opp-004).
  - Posée par : exécution headless
  - Responsable : sponsor
  - Bloquante : non
  - Raison : Capability retirée par la réorientation vers agf-studio (prd#d19) ; la question n'a plus d'objet

Origine : cap-journal-preuve · dropped · - · - · r1
- **q2** · 2026-10-20 · dropped · À propos de req-004 : quand le calcul rétroactif s'exécute-t-il ? Le commentaire du code annonce une activation par drapeau, désactivée par défaut en production, mais le code lance le calcul au démarrage dès qu'une entrée n'a pas de hash et ne lit aucun drapeau (bmad-ihm:backend/src/main/java/tech/bank/bmadihm/application/eventlog/EventLogHashChainBackfillJob.java) [observé]. Il s'exécute aussi dans une seule transaction : une interruption annule tout et la relance recommence au début [observé].
  - Posée par : exécution headless
  - Responsable : sponsor
  - Bloquante : non
  - Raison : Capability retirée par la réorientation vers agf-studio (prd#d19) ; la question n'a plus d'objet

Origine : cap-journal-preuve · dropped · - · - · r1
- **q3** · 2026-10-20 · dropped · À propos de req-005, req-006 et req-007 : quel délai de signalement l'exploitation attend-elle ? Aucune source ne le donne ; les 15 minutes retenues sont [hypothèse], alignées sur la relève de secours de 15 minutes (adr-103). Le code ne contient aucune requête de rapprochement ni de tâche planifiée pour ces signaux, seulement un message de log qui la décrit (bmad-ihm:backend/src/main/java/tech/bank/bmadihm/application/eventlog/EventLogWriter.java) [observé] ; il expose déjà un compteur de rupture de chaîne (bmad-ihm:backend/src/main/java/tech/bank/bmadihm/application/eventlog/ChainStateVerificationService.java) [observé].
  - Posée par : exécution headless
  - Responsable : Admin
  - Bloquante : non
  - Raison : Capability retirée par la réorientation vers agf-studio (prd#d19) ; la question n'a plus d'objet

Origine : cap-journal-preuve · dropped · - · - · r1
- **q4** · 2026-10-20 · dropped · À propos de req-006 : à partir de combien de partitions à venir faut-il alerter, et le journal du système est-il concerné ? Le journal d'approbations est créé avec 12 partitions d'avance (premake = 12, bmad-ihm:db/migration/V000000000018__partition_event_log_by_ts_utc.sql) [observé] et le journal du système avec la même avance (bmad-ihm:db/migration/V000000000023__partition_system_log_by_ts_utc.sql) [observé] ; le seuil de 6 est [hypothèse] (la moitié de l'avance). Une maintenance en défaut ne casse l'INSERT que 12 mois plus tard [document] (opp-002).
  - Posée par : exécution headless
  - Responsable : Admin
  - Bloquante : non
  - Raison : Capability retirée par la réorientation vers agf-studio (prd#d19) ; la question n'a plus d'objet

Origine : cap-journal-preuve · dropped · - · - · r1
- **q5** · 2026-10-20 · dropped · À propos de req-007 : le signal doit-il aussi compter l'échec de lecture du contenu chez le serveur Git ? Aujourd'hui seule une exception interne écrit snapshot_capture_failed dans le journal du système ; une lecture Git qui échoue renvoie null, et la capture se termine par un simple message de log sans aucune trace dans le journal du système (bmad-ihm:backend/src/main/java/tech/bank/bmadihm/application/snapshot/ArtifactSnapshotCaptureService.java, bmad-ihm:backend/src/main/java/tech/bank/bmadihm/adapter/out/git/GitContentFetcherAdapter.java) [observé]. [hypothèse] ac1 pose que oui, car c'est la cause la plus probable d'un snapshot manquant.
  - Posée par : exécution headless
  - Responsable : Admin
  - Bloquante : non
  - Raison : Capability retirée par la réorientation vers agf-studio (prd#d19) ; la question n'a plus d'objet

Origine : cap-journal-preuve · dropped · - · - · r1
- **q6** · 2026-10-20 · dropped · À propos de req-011 : combien de tentatives, quelle attente, et la nouvelle tentative peut-elle retarder la réponse à l'Approbation ? Aujourd'hui la copie part une fois, après le commit, dans le fil de la requête, et un échec est seulement journalisé (bmad-ihm:backend/src/main/java/tech/bank/bmadihm/application/eventlog/EventLogWriter.java) [observé] ; les valeurs de ac2 (3 tentatives, 500 ms, facteur 2) sont reprises de la nouvelle tentative des appels aux API Git (bmad-ihm:backend/src/main/resources/application.yml) [observé] et restent [hypothèse] pour le WORM. Le fait qu'un échec définitif ne fasse pas échouer la requête (fail-open) est la question ouverte architecture#q4 : ce requirement ne la tranche pas. Le chemin d'échec de la copie WORM demandé par opp-001 est démontré par les critères de req-005 et de ce requirement.
  - Posée par : exécution headless
  - Responsable : sponsor
  - Bloquante : non
  - Raison : Capability retirée par la réorientation vers agf-studio (prd#d19) ; la question n'a plus d'objet
