---
id: cap-administration
type: capability
title: Administration et configuration
status: active
template_version: 3
---

# cap-administration · Administration et configuration

## Finalité

**Intention :** Un Admin peut raccorder un dépôt Git à la plateforme, configurer le mapping entre rôles et groupes d'annuaire, exploiter et surveiller le produit, sans jamais lire le contenu des artefacts.

**Réussite :** Le dépôt est indexé et accessible, les rôles et groupes sont correctement appliqués, les alertes système remontent au Système ou à des outils externes, et aucune tentative de contourner la séparation Admin/contenu n'est possible.

## Utilisateurs servis

- **Admin** : configure les connexions Git, gère les accès par rôle et groupe, surveille l'état du système et le journal technique.

## Frontière

**Inclut :**

- Configuration de la connexion au dépôt Git (URL, authentification en lecture seule, secret webhook).
- Configuration du mapping utilisateur : groupes de l'annuaire vers rôles du produit.
- Création de projets (raccordement d'un dépôt).
- Surveillance du statut de synchronisation et d'indexation.
- Interface de lecture du journal système (alertes, changements, erreurs, tentatives refusées).
- Gestion de la rétention du journal système.
- Webhooks avec authentification HMAC-SHA256, relayés vers Webhook Git ou polling.

**N'inclut pas :**

- Lecture du contenu des artefacts, même pour dépannage.
- Modification d'un artefact ou création de branche.
- Édition directe du journal : immutable.
- Gestion des rôles utilisateurs individuels (c'est l'annuaire qui les attribue).

## Provenance

- Code : `bmad-ihm:backend/src/main/java/tech/bank/bmadihm/adapter/in/web/admin/ProjectManagementController.java` `[observé]`
- Code : `bmad-ihm:backend/src/main/java/tech/bank/bmadihm/adapter/in/web/admin/SystemLogController.java` `[observé]`
- Code : `bmad-ihm:backend/src/main/java/tech/bank/bmadihm/adapter/in/web/webhook/GitWebhookController.java` `[observé]`
- Code : `bmad-ihm:db/migration/V000000000001__create_project_table.sql` `[observé]`
- Planification : BMAD PRD, FR13, FR41, FR44 (2026-10-14) `[document]`
