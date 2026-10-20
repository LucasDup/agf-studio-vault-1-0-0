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

- Code : `bmad-ihm:backend/src/main/java/tech/bank/bmadihm/adapter/in/web/auth/SecurityConfig.java` `[observé]`
- Code : `bmad-ihm:backend/src/main/java/tech/bank/bmadihm/application/auth/EffectiveRoleService.java` `[observé]`
- Code : `bmad-ihm:frontend/src/app/shared/components/role-guide-panel` `[observé]`
- Planification : BMAD PRD, FR1, FR2, FR3, FR4, FR5, FR6, FR7, FR8, FR9, FR52, FR53 (2026-10-14) `[document]`

## Questions ouvertes

- **q2** · 2026-10-20 · open · Le guide contextuel par rôle (FR52-53) existe-t-il au-delà de l'écran « about » ? Non vérifié dans le code.
  - Posée par : exécution headless
  - Responsable : analyste
  - Bloquante : non
- **q3** · 2026-10-20 · open · À propos de req-014 : quels tokens remplacent les valeurs restantes du panneau ? Le panneau écrit en dur 18px et 14px de police, des hauteurs de ligne en pixels (24px, 20px) là où les tokens de typographie donnent un coefficient (1,6), une largeur de 380px, une hauteur maximale de calc(100vh - 80px), une ombre et un décalage de 16 et 64 en TypeScript (bmad-ihm:frontend/src/app/shared/components/role-guide-panel/role-guide-panel.component.scss, bmad-ihm:frontend/src/app/shared/components/role-guide-panel/role-guide-panel.component.ts) [observé]. Les tokens existent pour la police (title-large 18px, body-medium 14px), pour l'espacement (space-4 16px, space-16 64px) et pour l'élévation (bmad-ihm:frontend/src/styles/tokens/) [observé], mais aucun ne vaut 80px ou 380px. Passer à la hauteur de ligne des tokens change la mise en page (28,8px au lieu de 24px) : à confirmer avec le design (product-knowledge/DESIGN.md, cp13). [hypothèse] ac4 associe -16 à space-4 et 64 à space-16.
  - Posée par : exécution headless
  - Responsable : UX designer
  - Bloquante : non
