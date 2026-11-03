---
id: cap-audit
type: capability
title: Audit et export forensique
status: retired
template_version: 4
without_journey: null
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

## Décisions

- **d1** · 2026-10-20 · Passage au statut retired confirmé : Aucun requirement du dossier n'est `proposed` ou `active`. ; Aucune feature `draft`, `validated`, `ready` ou `in-progress` n'a de requirements dans cette capability. ; Aucun KPI ou aucune opportunity `active` ne nomme encore cette capability comme périmètre ou comme capability touchée ; sinon ils sont d'abord repointés. ; `cap-nfr` ne peut jamais être retirée.
  - Raison : confirmé par coordinateur
  - Décidé par : coordinateur
