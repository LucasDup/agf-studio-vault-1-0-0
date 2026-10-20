---
id: cap-audit
type: capability
title: Audit et export forensique
status: retired
template_version: 3
---

# cap-audit · Audit et export forensique

## Finalité

**Intention :** Un Auditeur peut consulter le journal complet, les historiques du système, et produire un export forensique signé qui prouve la traçabilité des décisions de gouvernance.

**Réussite :** L'export forensique rassemble le journal d'approbations, le journal système, les références de commit, la preuve d'intégrité du projet, est signé avec une clé publique, et reste vérifiable avec des outils courants en dehors du produit.

## Utilisateurs servis

- **Auditeur** : consulte le journal système, génère l'export forensique complet et le signe pour la Direction des Risques et de la Conformité.

## Frontière

**Inclut :**

- Interface de lecture du journal d'approbations entier (qui, quand, type, artefact, contenu figé).
- Interface de lecture du journal système (événements, tentatives refusées, modifications, alertes).
- Génération d'export forensique archivé et signé PKIX.
- Verification d'intégrité de la chaîne de hash du journal.
- Validation de la complétude du projet (aucun journal perdu, aucun commit orphelin).
- Export vérifiable en dehors du produit avec outils standards.

**N'inclut pas :**

- Consultation du contenu des artefacts (voir `cap-consultation`).
- Demande de modification d'un artefact : voir `cap-demandes-modification`.
- Conformité RGPD et suppression : voir `cap-donnees-personnelles`.

## Provenance

- Code : `bmad-ihm:backend/src/main/java/tech/bank/bmadihm/adapter/in/web/auditor/ForensicExportController.java` `[observé]`
- Code : `bmad-ihm:backend/src/main/java/tech/bank/bmadihm/application/audit/ForensicExportService.java` `[observé]`
- Code : `bmad-ihm:backend/src/main/java/tech/bank/bmadihm/application/audit/ForensicExportService.java` `[observé]`
- Planification : BMAD PRD, FR37, FR38, FR39, FR40, FR41 (2026-10-14) `[document]`

## Questions ouvertes

- **q1** · 2026-10-20 · open · À propos de req-002 : l'image du job (maven:3.9-eclipse-temurin-21) fournit-elle déjà OpenSSL et unzip ? Le scénario les exige dans le PATH (bmad-ihm:frontend/e2e/tests/acr/acr3-forensic-export-verifiable-offline.spec.ts) [observé] ; le job n'installe que nodejs et postgresql-client (bmad-ihm:.gitlab-ci.yml) [observé]. [hypothèse] OpenSSL est déjà dans l'image, ce qui ne prouve pas la vérification sur un runner qui ne l'embarque pas.
  - Posée par : exécution headless
  - Responsable : sponsor
  - Bloquante : non
- **q2** · 2026-10-20 · open · À propos de req-008 : l'échec de capture doit-il être une entrée signée du journal d'approbations ou un affichage tiré du journal du système, et quels rôles le voient ? Aujourd'hui l'échec n'est écrit que dans le journal du système et pas dans le journal d'approbations [document] (opp-002) ; l'audit trail est servi aux rôles Lecteur, Validateur et Auditeur (bmad-ihm:backend/src/main/java/tech/bank/bmadihm/adapter/in/web/artifact/ArtifactAuditTrailController.java) [observé]. adr-001 réserve le journal d'approbations aux décisions de gouvernance : un échec technique en est-il une ? « audit trail » manque au product glossary (le code et l'interface l'emploient).
  - Posée par : exécution headless
  - Responsable : architecte
  - Bloquante : non
- **q3** · 2026-10-20 · open · À propos de req-012 : l'échec réseau est-il déjà couvert, et que reste-t-il à corriger ? Les échecs de la demande et du téléchargement affichent déjà un message et rendent le bouton (bmad-ihm:frontend/src/app/features/dashboard/auditor-dashboard/auditor-dashboard.component.ts, bmad-ihm:frontend/src/app/features/artifacts/artifact-list/artifact-list.component.ts) [observé], contrairement à ce que disait la revue de code de la Story 4.5 [document] (opp-003). Restent deux trous [observé] : une réponse sans contenu ne produit aucun fichier mais affiche le message de réussite, et une exception de création de l'adresse locale du fichier ou du clic laisse le bouton désactivé. ac1 et ac2 fixent donc un comportement existant ; ac3 et ac4 sont les écarts. Le même code est copié dans trois composants, dont l'export du journal du système de cap-administration (bmad-ihm:frontend/src/app/features/admin/system-logs/system-logs.component.ts).
  - Posée par : exécution headless
  - Responsable : sponsor
  - Bloquante : non

## Décisions

- **d1** · 2026-10-20 · Passage au statut retired confirmé : Aucun requirement du dossier n'est `proposed` ou `active`. ; Aucune feature `draft`, `validated`, `ready` ou `in-progress` n'a de requirements dans cette capability. ; Aucun KPI ou aucune opportunity `active` ne nomme encore cette capability comme périmètre ou comme capability touchée ; sinon ils sont d'abord repointés. ; `cap-nfr` ne peut jamais être retirée.
  - Raison : confirmé par coordinateur
  - Décidé par : coordinateur
