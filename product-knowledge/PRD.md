---
type: prd
title: "BMAD-IHM"
status: draft
template_version: 2
---

# PRD : BMAD-IHM

## Finalité

BMAD-IHM donne aux rôles non techniques d'une banque régulée un moyen de lire, commenter, valider et auditer les artefacts de conception (brief, PRD, architecture, epics, stories) que des agents IA produisent avec BMad-Method et qui ne vivent que dans un dépôt Git.
Il apporte la preuve que la régulation exige de ces artefacts : qui les a validés, quand, sur la base de quel commentaire, avec une intégrité vérifiable en dehors du système.
Ce PRD est lu par l'équipe produit et par les agents qui en dérivent les capabilities, l'expérience et l'architecture.

**Ce que le produit fait aujourd'hui.**
Le code porte déjà la chaîne complète, de l'indexation d'un dépôt Git à l'export forensique : les artefacts sont indexés et consultables, un Validateur approuve ou rejette sous séparation des tâches, chaque approbation entre dans le journal d'approbations, un Auditeur produit l'export forensique signé, et une demande de modification d'un artefact `done` crée un objet de suivi propre au produit `[observé]` (`bmad-ihm:backend/src/main/java/tech/bank/bmadihm/adapter/in/web/auditor/ForensicExportController.java`, `bmad-ihm:backend/src/main/java/tech/bank/bmadihm/adapter/out/worm/S3ObjectLockWormWriterAdapter.java`, `bmad-ihm:backend/src/main/java/tech/bank/bmadihm/adapter/in/web/artifact/ChangeRequestController.java`).
Le suivi de livraison du produit marque toutes les stories des cinq epics `done` au 2026-09-27, avec des restes explicites : le registre des tiers ICT et l'audit d'accessibilité par un tiers relèvent du sponsor, et la chaîne CI n'a pas tourné sur un vrai runner `[document]` (`sprint-status.yaml`, 2026-09-27, `bmad-ihm:_bmad-output/implementation-artifacts/sprint-status.yaml` ; `deferred-work.md`, `bmad-ihm:_bmad-output/implementation-artifacts/deferred-work.md`).
Aucune source ne dit si le produit est déjà utilisé par de vrais utilisateurs.

**Ce qui est visé.**
Le sponsor, CTO d'une banque régulée, vise une démonstration devant la Direction des Risques et de la Conformité, puis l'adoption interne, puis peut-être un don à la communauté BMad-Method `[document]` (Product Brief : BMAD-IHM, 2026-05-10, `bmad-ihm:_bmad-output/planning-artifacts/product-brief-ProjetBMADIHM.md`).
Le test d'adoption qu'il pose : « Montre-moi qui a validé le PRD du Mobile Banking v3, quand, et avec quel commentaire », en trois clics et cinq secondes `[document]` (même source).

## Vision

Si l'adoption interne se confirme, BMAD-IHM devient l'outil de référence de la banque pour gouverner les artefacts de conception produits par des agents IA, sans sortir de Git comme source de vérité `[document]` (Product Brief, 2026-05-10).
Une seconde trajectoire, non exclusive, est un don à la communauté BMad-Method comme interface officielle, avec un noyau commun et des packs réglementaires `[document]` (même source).
L'ambition affichée n'est pas commerciale : elle est de faire de la gouvernance des artefacts générés par IA, en milieu régulé, une discipline outillée `[document]` (même source).

## Utilisateurs

- **Rôles métier validateurs** (BA, PO, PM, architectes d'entreprise) : ils lisent les artefacts de leur périmètre, les commentent en langage métier et les valident sans terminal ni accès au dépôt.
  Le succès pour eux : valider sans créer de ticket IT ni demander d'extraction à un développeur `[document]` (PRD BMAD, 2026-10-14, section Success Criteria).
- **Auditeurs IT et Conformité** : ils retrouvent qui a validé quoi, et exportent une preuve qu'un régulateur accepte sans question supplémentaire sur la gouvernance.
  C'est la population la plus différenciante selon les sources `[document]` (Product Brief, 2026-05-10).
- **Rôles de suivi** (Scrum Master, pilotage agile) : ils repèrent ce qui attend une validation.
  Le code ne connaît pas ce profil à part : il n'y a que quatre rôles, et aucun écran de suivi de portefeuille `[observé]` (`bmad-ihm:backend/src/main/java/tech/bank/bmadihm/domain/EffectiveRole.java`, `bmad-ihm:frontend/src/app/app.routes.ts`).
- **Admins** : ils raccordent un projet à la plateforme, rattachent les rôles aux groupes de l'annuaire et exploitent le produit, sans lire le contenu des artefacts `[observé]` (`bmad-ihm:backend/src/main/java/tech/bank/bmadihm/adapter/in/web/admin/ProjectOnboardingController.java`).

**Non-utilisateurs.**
Les développeurs qui rédigent les artefacts avec leurs agents restent dans leurs outils Git et ne sont pas la cible `[hypothèse]`.
Le produit n'est pas destiné à d'autres banques en service partagé : l'offre multi-tenant est écartée `[document]` (PRD BMAD, 2026-10-14, section Vision).

## Périmètre

**Dans le périmètre**

Livré (lisible dans le code) :

- Rendre les artefacts du dépôt Git source consultables par les rôles non techniques, avec leurs métadonnées et leur statut `[observé]` (`bmad-ihm:frontend/src/app/features/artifacts`).
- Faire porter l'approbation par le journal d'approbations, chaîné par hash et archivé hors de la base, la décision faisant foi dans ce journal et non dans le dépôt `[observé]` (`bmad-ihm:db/migration/V000000000016__add_event_log_hash_chain_columns.sql`).
- Empêcher qu'un utilisateur approuve ce dont il est l'auteur, et séparer strictement quatre rôles : lecture, validation, audit, administration `[observé]` (`bmad-ihm:backend/src/main/java/tech/bank/bmadihm/application/auth/EffectiveRoleService.java`).
- Conserver la preuve indépendamment du dépôt source et la livrer sous forme d'export forensique signé, vérifiable hors du système `[observé]` (`bmad-ihm:backend/src/main/java/tech/bank/bmadihm/adapter/in/web/auditor/ForensicExportController.java`).
- Gouverner les évolutions d'un artefact après son premier build, par des demandes de modification suivies dans le produit et liées à l'artefact d'origine `[observé]` (`bmad-ihm:db/migration/V000000000029__create_change_proposal_table.sql`).
- Garder les données personnelles des commentaires effaçables sans rompre la preuve `[observé]` (`bmad-ihm:backend/src/main/java/tech/bank/bmadihm/adapter/in/web/admin/GdprErasureController.java`).

Visé, non livré ou non vérifié :

- Démontrer devant la Direction des Risques et de la Conformité quatre scénarios d'acceptation réglementaires, dont la vérification hors système de l'export `[document]` (PRD BMAD, 2026-10-14) ; les tests existent dans le dépôt, leur exécution en CI sur un vrai runner n'est pas établie `[document]` (`sprint-status.yaml`).
- Rester prêt pour DORA, la maîtrise des accès (ITGC), la recommandation ACPR sur les SI, le RGPD et la souveraineté de l'hébergement `[document]` (Product Brief, 2026-05-10).

**Hors périmètre**

- Éditer les artefacts depuis le produit : la source de vérité reste le dépôt Git, éditeur Markdown exclu durablement `[document]` (Product Brief, 2026-05-10).
- Écrire du contenu dans le dépôt Git source : seul un commentaire sur le commit est autorisé, et un test d'architecture verrouille cette limite `[observé]` (`bmad-ihm:backend/src/main/java/tech/bank/bmadihm/adapter/out/git/GitReviewCommentAdapter.java`).
- Générer des artefacts par IA : BMad-Method reste maître de la production `[document]` (Product Brief, 2026-05-10).
- Gérer les sprints, la capacité ou les tickets d'un outil de suivi, et intégrer Jira `[document]` (Product Brief, 2026-05-10).
- Offrir un service partagé à plusieurs banques `[document]` (PRD BMAD, 2026-10-14).
- Valoir preuve électronique qualifiée au sens d'eIDAS : l'approbation est un enregistrement d'audit horodaté ; le niveau qualifié est différé `[document]` (Product Brief, 2026-05-10).
- Différés : tableau kanban, tableaux de bord de portefeuille, notifications, séparation des tâches par groupe fonctionnel, archivage au format NF Z42-013 `[document]` (PRD BMAD, 2026-10-14, section Growth Features).

## Ce qui nous différencie

Les alternatives que les sources comparent sont un wiki avec un module de workflow d'approbation, des outils de documentation Git en lecture seule et BMad-Method seul en ligne de commande `[document]` (Product Brief, 2026-05-10).
L'écart revendiqué est l'intersection de quatre propriétés : Git comme source de vérité, reconnaissance des artefacts produits par agents IA, validation à quatre yeux dès la conception, preuve vérifiable hors du système `[document]` (même source).
Aucune étude de marché ne le confirme : c'est l'affirmation du sponsor, relue ici comme telle.

## Décisions

- **d1** · 2026-10-20 · Revue critique du PRD en l'état draft : aucun constat critique ; le PRD tient comme base de travail, avec sept questions ouvertes non bloquantes et un tag [hypothèse].
  - Raison : Checklist du PRD parcourue puis revue critique, exécutées l'une après l'autre en exécution headless ; les écarts entre les documents de planification et le code sont portés par les questions q2, q3, q4 et q5.
  - Décidé par : exécution headless

## Questions ouvertes

- **q1** · 2026-10-20 · open · Quel KPI de succès (north star) retenir pour BMAD-IHM ? Deux candidats viennent des sources : le cycle de préparation d'audit divisé par 5 (brief, 2026-05-10, indicateur primaire) et l'usage spontané de l'export forensique par la Direction des Risques et de la Conformité lors d'un audit réel (PRD BMAD, 2026-10-14, « seule métrique qui prouve la valeur »). Aucune référence chiffrée du cycle actuel n'existe dans les sources : « plusieurs semaines » n'est pas une mesure.
  - Posée par : exécution headless
  - Responsable : sponsor
  - Bloquante : non
- **q2** · 2026-10-20 · open · Le produit est-il mono-projet ou multi-projet aujourd'hui ? Le brief et le PRD BMAD disent mono-projet en v1 et multi-projet en v2, mais le code stocke plusieurs projets onboardés (table des projets, routes par identifiant de projet, vue « Mes projets ») sans limite visible à un seul.
  - Posée par : exécution headless
  - Responsable : sponsor
  - Bloquante : non
- **q3** · 2026-10-20 · open · Un même utilisateur peut-il cumuler les rôles Lecteur et Validateur ? Le PRD BMAD (matrice des rôles) l'autorise pour les BA, PO et PM, mais le code rejette tout cumul de deux rôles ou plus et traite les quatre rôles comme strictement exclusifs.
  - Posée par : exécution headless
  - Responsable : sponsor
  - Bloquante : non
- **q4** · 2026-10-20 · open · Le produit est-il « read-only » vis-à-vis du dépôt Git source ? Le PRD BMAD annonce en périmètre MVP des connecteurs read-only sans aucun connecteur d'écriture, alors que l'arbitrage du 2026-08-07 et le code autorisent un commentaire sur le commit de l'artefact (permission d'écriture de contenu accordée à l'application, limitée par un test d'architecture). La frontière à poser dans le périmètre est à confirmer.
  - Posée par : exécution headless
  - Responsable : sponsor
  - Bloquante : non
- **q5** · 2026-10-20 · open · Quel document fait foi sur l'intention produit : le brief (2026-05-10) ou le PRD BMAD (révisé jusqu'au 2026-10-14) ? Le brief n'a pas suivi les révisions du PRD : il décrit encore une Pull Request générée pour chaque demande de modification, une séparation des tâches sur deux couches, des connecteurs en lecture et écriture et trois scénarios d'acceptation, là où le PRD décrit un objet natif sans écriture Git, une couche unique et quatre scénarios.
  - Posée par : exécution headless
  - Responsable : sponsor
  - Bloquante : non
- **q6** · 2026-10-20 · open · Le produit est-il déjà utilisé par de vrais utilisateurs, et combien de projets sont onboardés ? Le README annonce « Epic 1 en cours » alors que le suivi de livraison marque les cinq epics en cours avec toutes leurs stories terminées ; aucune source ne donne de mesure d'usage, ce qui empêche de fixer une référence pour les indicateurs d'adoption.
  - Posée par : exécution headless
  - Responsable : sponsor
  - Bloquante : non
- **q7** · 2026-10-20 · open · Quelle échéance pour les engagements que le code ne peut pas livrer : registre des tiers ICT, audit d'accessibilité par un tiers, pré-revue par la Direction des Risques et de la Conformité, identification du responsable sécurité pour la validation de la chaîne de preuve ? Les sources les listent comme actions du sponsor sans date.
  - Posée par : exécution headless
  - Responsable : sponsor
  - Bloquante : non
