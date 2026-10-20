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

## Questions ouvertes

- **q1** · 2026-10-20 · open · Quel téléchargement d'artefact le Lecteur ou le Validateur a-t-il, et que doit-il afficher en cas d'échec ? La demande d'origine parle du téléchargement d'un artefact (opp-003), mais le front ne contient aucun téléchargement d'artefact : le seul téléchargement est l'archive de l'export forensique (bmad-ihm:frontend/src/app/core/artifact/artifact.service.ts, bmad-ihm:frontend/src/app/features/artifacts/artifact-list/artifact-list.component.ts) [observé]. Aucun requirement d'échec de téléchargement d'artefact n'est donc écrit ici ; l'échec de l'export est couvert dans cap-audit (req-012).
  - Posée par : exécution headless
  - Responsable : sponsor
  - Bloquante : non
- **q2** · 2026-10-20 · open · À propos de req-013 : quel téléchargement porte aujourd'hui un nom non ASCII ? Le back end nomme l'archive forensique « forensic-export-<8 caractères>.zip » (bmad-ihm:backend/src/main/java/tech/bank/bmadihm/adapter/in/web/auditor/ForensicExportController.java) [observé] et le front ne lit que filename="..." (bmad-ihm:frontend/src/app/features/artifacts/artifact-list/artifact-list.component.ts) [observé] : aucun nom non ASCII n'existe aujourd'hui, le requirement est préventif. Le même décodage est dupliqué dans trois composants (cap-audit, cap-administration). La RFC 5987 est remplacée par la RFC 8187, à syntaxe identique pour ce paramètre [hypothèse].
  - Posée par : exécution headless
  - Responsable : sponsor
  - Bloquante : non
