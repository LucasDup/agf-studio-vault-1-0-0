---
id: sc-017
type: screen
title: "Coque commune et composants partagés de l'espace"
status: draft
template_version: 2
journeys: []
prototype: null
---

# sc-017 · Coque commune et composants partagés de l'espace

## Rôle

Reconnaître l'application et l'espace sous le bandeau commun, et lire un statut, une attente ou un état sans contenu de la même façon sur chaque écran (`req-069`, `req-070`, `req-071`).

## Accès depuis

Tout écran de l'espace : le bandeau `design#cp12` s'ouvre en tête de chacun, et la pastille `design#cp1`, le squelette `design#cp29` et le message d'état `design#cp8` sont les composants que ces écrans reprennent.

## États

| ID | État | Traitement |
|---|---|---|
| st1 | Contenu attendu | Le squelette `design#cp29` prend la place du contenu, sous le bandeau déjà affiché (`req-071#ac1`, `req-071#ac2`) |
| st2 | Écran sans contenu | Le message d'état `design#cp8` dit une phrase et donne une sortie, sous le bandeau (`req-071#ac3`, `req-071#ac4`, `req-071#ac5`, `req-071#ac6`) |

## Éléments et identifiants de test

Chaque identifiant de ce tableau est porté par le composant lui-même, une seule fois : l'écran qui l'emploie garde son propre identifiant sur l'élément qui l'entoure (par exemple `artifact-page-status-badge` autour de `status-badge`).

| Élément | data-testid |
|---|---|
| Bandeau commun de l'espace | `shell-banner` |
| Nom de l'application dans le bandeau | `shell-banner-logo` |
| Nom de l'espace dans le bandeau | `shell-banner-space` |
| Pastille de statut | `status-badge` |
| Message d'état | `state-message` |
| Titre d'un message d'état | `state-message-title` |
| Phrase d'un message d'état | `state-message-text` |
| Sortie d'un message d'état | `state-message-exit` |
| Squelette de chargement | `loading-skeleton` |
| Un bloc du squelette de chargement | `loading-skeleton-block` |

## Décisions

- **d1** · 2026-10-23 · Les éléments communs que ftr-010 introduit (le bandeau de design#cp12, la pastille de design#cp1, le message d'état de design#cp8 et le squelette de design#cp29) sont déclarés une seule fois, sur cet écran : le catalogue refuse le même identifiant sur deux écrans, et ces éléments sont un composant unique (req-070#ac4). L'écran qui emploie un composant garde son identifiant sur l'élément qui l'entoure, le composant porte le sien à l'intérieur.
  - Raison : Le juge de test de ftr-010 a marqué à clarifier 18 critères (req-068#ac2, req-069#ac1, ac2, ac4, req-070#ac1 à ac4, req-071#ac1 à ac6) dont les scénarios lisent shell-banner, status-badge, state-message et loading-skeleton sans que rien ne les déclare. Un identifiant par écran obligerait chaque écran à renommer un même composant et le tester à écrire un repère par écran. Alternative écartée : un identifiant préfixé par écran, soit une dizaine par écran.
  - Décidé par : UX designer
