---
id: cap-demandes-modification
type: capability
title: Demandes de modification
status: retired
template_version: 4
without_journey: null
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

- Code : `bmad-ihm:backend/src/main/java/tech/bank/bmadihm/adapter/in/web/artifact/ChangeRequestController.java` `[observé]`
- Code : `bmad-ihm:backend/src/main/java/tech/bank/bmadihm/application/change/ChangeRequestService.java` `[observé]`
- Code : `bmad-ihm:db/migration/V000000000025__normalize_event_log_retention_to_months.sql` `[observé]`
- Planification : BMAD PRD, FR45, FR46, FR47, FR48, FR49, FR50, FR51, FR54, FR55 (2026-10-14) `[document]`

## Décisions

- **d1** · 2026-10-20 · Passage au statut retired confirmé : Aucun requirement du dossier n'est `proposed` ou `active`. ; Aucune feature `draft`, `validated`, `ready` ou `in-progress` n'a de requirements dans cette capability. ; Aucun KPI ou aucune opportunity `active` ne nomme encore cette capability comme périmètre ou comme capability touchée ; sinon ils sont d'abord repointés. ; `cap-nfr` ne peut jamais être retirée.
  - Raison : confirmé par coordinateur
  - Décidé par : coordinateur
