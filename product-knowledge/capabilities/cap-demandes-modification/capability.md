---
id: cap-demandes-modification
type: capability
title: Demandes de modification
status: active
template_version: 3
---

# cap-demandes-modification · Demandes de modification

## Finalité

**Intention :** Un Lecteur ou un Validateur peut proposer une évolution sur un artefact déjà terminé par une demande de modification, qui elle-même passe par une validation à quatre yeux dans le produit.

**Réussite :** La demande de modification garde un lien vers l'artefact d'origine, suit une piste de gouvernance complète, et ne crée rien directement dans le dépôt Git.

## Utilisateurs servis

- **Lecteur** : ouvre une demande de modification sur un artefact dont il a lu le contenu.
- **Validateur** : valide une demande de modification, la rejette ou la commente, dans le respect de la séparation des tâches.

## Frontière

**Inclut :**

- Création d'une demande de modification sur un artefact `done` ou validé.
- Historique et traçabilité complète de la demande.
- Validation à quatre yeux de la demande (le même processus que les artefacts).
- Lien vers l'artefact d'origine et l'événement Git qui a fermé ce dernier.
- Statut propre au produit : ouverte, validée, rejetée.

**N'inclut pas :**

- Édition directe de l'artefact dans le produit : l'artefact se modifie dans le dépôt Git uniquement.
- Ticket de suivi métier : hors périmètre.
- Approche Pull Request : remplacée par cette capability.

## Provenance

- Code : `bmad-ihm:backend/src/main/java/tech/bank/bmadihm/adapter/in/web/changerequest/ChangeRequestController.java` `[observé]`
- Code : `bmad-ihm:backend/src/main/java/tech/bank/bmadihm/application/changerequest/ChangeRequestService.java` `[observé]`
- Code : `bmad-ihm:db/migration/V000000000025__create_change_request_table.sql` `[observé]`
- Planification : BMAD PRD, FR45, FR46, FR47, FR48, FR49, FR50, FR51, FR54, FR55 (2026-10-14) `[document]`
