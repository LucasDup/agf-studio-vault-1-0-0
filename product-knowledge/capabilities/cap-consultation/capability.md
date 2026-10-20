---
id: cap-consultation
type: capability
title: Consultation des artefacts
status: active
template_version: 3
---

# cap-consultation · Consultation des artefacts

## Finalité

**Intention :** Un Lecteur, un Validateur ou un Auditeur peut trouver et lire un artefact du dépôt Git source, avec son statut et son historique, sans terminal ni accès au dépôt.

**Réussite :** L'artefact est rendu dans l'interface avec son contenu, ses métadonnées, son statut de validation, et l'historique de ses approbations.

## Utilisateurs servis

- **Lecteur** : consulte les artefacts, leur contenu rendu et leur historique d'approbations.
- **Validateur** : consulte les artefacts avant d'y répondre (voir `cap-validation`).
- **Auditeur** : consulte les artefacts et le journal pour préparer l'export forensique.

## Frontière

**Inclut :**

- Liste des projets accessibles selon les rôles et les groupes de l'annuaire.
- Liste des artefacts filtrée par phase et par statut, recherche sur titre et contenu.
- Contenu rendu d'un artefact en HTML, panneaux de métadonnées (frontmatter).
- Historique d'approbations d'un artefact : qui, quand, type d'approbation.
- Tableaux de bord synthétiques par rôle (nombre d'artefacts en attente, derniers validés).
- Indexation automatique des artefacts du dépôt et leur mise à jour via webhook ou polling.
- Signalement dégradé d'un dépôt supprimé ou indisponible `[hypothèse]`.

**N'inclut pas :**

- Approuver, rejeter ou commenter un artefact (voir `cap-validation`).
- Éditer un artefact ou écrire dans le dépôt : exclu durablement.
- Lecture du journal système ou forensique : réservé à l'Auditeur (voir `cap-audit`).
- L'Admin ne lit jamais le contenu des artefacts (voir `cap-administration`, `cap-acces`).

## Provenance

- Code : `bmad-ihm:frontend/src/app/features/artifacts/artifact-list` `[observé]`
- Code : `bmad-ihm:backend/src/main/java/tech/bank/bmadihm/adapter/in/web/artifact/ArtifactContentController.java` `[observé]`
- Code : `bmad-ihm:backend/src/main/java/tech/bank/bmadihm/application/sync/GitSyncWorker.java` `[observé]`
- Code : `bmad-ihm:db/migration/V000000000004__create_artifact_index.sql` `[observé]`
- Planification : BMAD PRD, FR10, FR11, FR12, FR14, FR15, FR16, FR17, FR18 (2026-10-14) `[document]`
