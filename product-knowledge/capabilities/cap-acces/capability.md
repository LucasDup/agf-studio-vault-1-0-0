---
id: cap-acces
type: capability
title: Accès et authentification
status: active
template_version: 3
---

# cap-acces · Accès et authentification

## Finalité

**Intention :** Le système peut authentifier un utilisateur via l'annuaire d'entreprise (OIDC/Ping Identity) et appliquer l'accès basé sur les rôles et les groupes, de sorte que seules les données accessibles à chaque rôle sont visibles.

**Réussite :** Un utilisateur se connecte une seule fois via son compte annuaire, ses rôles et groupes sont appliqués, et ses accès aux projets sont conformes à la politique de séparation des tâches.

## Utilisateurs servis

- **Lecteur** : se connecte par son compte annuaire et accède aux artefacts qu'il peut consulter.
- **Validateur** : accède aux artefacts à valider selon son groupe.
- **Auditeur** : se connecte et accède au journal complet et à l'export, indépendamment des autres rôles.
- **Admin** : gère la configuration des rôles et des groupes, sans jamais voir le contenu des artefacts.

## Frontière

**Inclut :**

- Authentification unique (SSO) via Ping Identity (OIDC).
- Récupération des rôles et des groupes depuis l'annuaire de la banque.
- Enforcement du mapping rôle/groupe dans l'interface et les APIs.
- Refus d'accès avant la rédaction du contenu de l'artefact.
- Guide contextuel par rôle dans l'écran « about » `[hypothèse]`.
- Session et expiration de session.

**N'inclut pas :**

- Édition d'un artefact : hors périmètre du produit.
- Gestion des droits Git au-delà du mapping : c'est le dépôt qui décide.
- Profil utilisateur ou historique personnel : ne pas persister les données de l'annuaire.

## Provenance

- Code : `bmad-ihm:backend/src/main/java/tech/bank/bmadihm/adapter/in/web/auth/OidcAuthenticationController.java` `[observé]`
- Code : `bmad-ihm:backend/src/main/java/tech/bank/bmadihm/application/security/RoleBasedAccessControl.java` `[observé]`
- Code : `bmad-ihm:frontend/src/app/shared/components/about-screen` `[observé]`
- Planification : BMAD PRD, FR1, FR2, FR3, FR4, FR5, FR6, FR7, FR8, FR9, FR52, FR53 (2026-10-14) `[document]`

## Questions ouvertes

- **q2** · 2026-10-20 · open · Le guide contextuel par rôle (FR52-53) existe-t-il au-delà de l'écran « about » ? Non vérifié dans le code.
  - Posée par : exécution headless
  - Responsable : analyste
  - Bloquante : non
