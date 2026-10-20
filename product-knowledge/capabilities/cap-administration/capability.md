---
id: cap-administration
type: capability
title: Vaults et repositories liés
status: active
template_version: 3
---

# cap-administration · Vaults et repositories liés

## Finalité

**Intention :** Un product owner peut configurer les vaults que l'application ouvre `[hypothèse]`, et un product owner ou un business analyst peut voir les repositories liés à un vault, tels que le vault les déclare dans `agf-method/config.toml`.

**Réussite :** Pour un vault ouvert, l'application liste chaque repository déclaré dans `agf-method/config.toml` avec son nom, son remote et sa branche.

## Utilisateurs servis

- **Product owner** : choisit les vaults que l'application ouvre `[hypothèse]`.
- **Product owner** et **business analyst** : voient les repositories liés au produit `[déclaré]` (cadrage d'agf-studio, 2026-10-20 : « un affichage qui montre les repositories qui ont été liés »).

## Frontière

**Inclut :**

- La configuration des vaults que l'application ouvre.
- L'affichage des repositories liés d'un vault, lus dans `agf-method/config.toml`.

**N'inclut pas :**

- Déclarer, modifier ou supprimer un repository lié : agf-studio le lit, il ne l'écrit pas `[hypothèse]` (agf-studio est une vue en lecture, `PRD` Périmètre).
- Lire le contenu d'un repository lié : seule la liste est montrée `[hypothèse]`.
- Le rôle d'administrateur, le mapping des groupes d'annuaire, le journal système et les webhooks de l'ancienne direction : ils ne font plus partie du produit (voir `prd#d2`).
- La lecture d'un artefact (voir `cap-consultation`).

## Provenance

- Cadrage d'agf-studio, product owner d'agf-studio, 2026-10-20 (`inbox/cadrage-agf-studio-2026-10-20.md`, transcription : « Autre point très important : on a la possibilité de lier des repositories ») `[déclaré]`
- `agf-method/config.toml` de ce vault : un repository déclaré, avec `name`, `remote` et `branch` `[observé]`

## Décisions

- **d1** · 2026-10-20 · La capability est réécrite pour agf-studio le 2026-10-20 : elle décrit la configuration des vaults ouverts et l'affichage des repositories liés, lus dans agf-method/config.toml, à la place de l'administration de l'ancienne direction.
  - Raison : Cadrage d'agf-studio [déclaré] (product owner d'agf-studio, 2026-10-20, inbox/cadrage-agf-studio-2026-10-20.md), réorientation prd#d2. Ce qu'on abandonne : le raccordement d'un dépôt Git par un Admin, le mapping des groupes, le journal système et les webhooks.
  - Décidé par : exécution headless

## Questions ouvertes

- **q4** · 2026-10-20 · open · Qui configure les vaults que l'application ouvre, et comment un vault se désigne-t-il (chemin local, remote git) ? Le cadrage ne le dit pas ; le product owner est supposé [hypothèse] ; lié à prd#q9, qui demande quels vaults ouvrir en premier.
  - Posée par : exécution headless
  - Responsable : product owner
  - Bloquante : non
