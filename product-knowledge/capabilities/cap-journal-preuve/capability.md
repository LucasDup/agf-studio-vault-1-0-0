---
id: cap-journal-preuve
type: capability
title: Journal d'approbations et preuve
status: retired
template_version: 4
without_journey: null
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

## Décisions

- **d1** · 2026-10-20 · Passage au statut retired confirmé : Aucun requirement du dossier n'est `proposed` ou `active`. ; Aucune feature `draft`, `validated`, `ready` ou `in-progress` n'a de requirements dans cette capability. ; Aucun KPI ou aucune opportunity `active` ne nomme encore cette capability comme périmètre ou comme capability touchée ; sinon ils sont d'abord repointés. ; `cap-nfr` ne peut jamais être retirée.
  - Raison : confirmé par coordinateur
  - Décidé par : coordinateur

## Questions ouvertes
