---
id: cap-donnees-personnelles
type: capability
title: Données personnelles et conformité RGPD
status: retired
template_version: 4
without_journey: null
---

# cap-donnees-personnelles · Données personnelles et conformité RGPD

## Finalité

**Intention :** Le produit respecte le droit à l'oubli et les obligations RGPD en supprimant les données personnelles (noms, adresses e-mail, identifiants annuaire) tout en préservant la preuve de gouvernance par remplacement de valeurs sensibles par des pseudonymes.

**Réussite :** Une demande d'effacement RGPD supprime toutes les traces du demandeur dans le produit, la preuve reste auditable avec les identités anonymisées, et l'intégrité du journal n'est pas compromise.

## Utilisateurs servis

- **Auditeur** : peut accéder à l'export forensique avec les données sensibles anonymisées après une demande d'effacement.

## Frontière

**Inclut :**

- Suppression des noms, e-mails, identifiants de l'annuaire du journal et des logs.
- Pseudonymisation des noms d'utilisateurs dans l'export forensique et le journal.
- Conservation de la structure et de l'intégrité du journal (dates, événements, chaîne de hash intacte).
- Traitement des demandes d'effacement par l'Admin avec audit.
- Conservation de la trace de l'effacement (« supprimé le JJ/MM/AAAA »).

**N'inclut pas :**

- Suppression des artefacts eux-mêmes (immuables, stockés dans le dépôt Git).
- Pseudonymisation dans l'interface de consultation : pas applicable (seul l'Admin approuve).
- Stockage de données sensibles au-delà du minimum technique (l'authentification reste OIDC).

## Provenance

- Code : `bmad-ihm:backend/src/main/java/tech/bank/bmadihm/adapter/in/web/admin/GdprErasureController.java` `[observé]`
- Code : `bmad-ihm:backend/src/main/java/tech/bank/bmadihm/application/artifact/GdprErasureService.java` `[observé]`
- Code : `bmad-ihm:db/migration/V000000000026__create_artifact_comment_table.sql` `[observé]`
- Planification : BMAD PRD, FR42, FR43 (2026-10-14) `[document]`

## Décisions

- **d1** · 2026-10-20 · Passage au statut retired confirmé : Aucun requirement du dossier n'est `proposed` ou `active`. ; Aucune feature `draft`, `validated`, `ready` ou `in-progress` n'a de requirements dans cette capability. ; Aucun KPI ou aucune opportunity `active` ne nomme encore cette capability comme périmètre ou comme capability touchée ; sinon ils sont d'abord repointés. ; `cap-nfr` ne peut jamais être retirée.
  - Raison : confirmé par coordinateur
  - Décidé par : coordinateur
