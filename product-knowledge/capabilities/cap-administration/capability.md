---
id: cap-administration
type: capability
title: Configuration des vaults et repositories
status: active
template_version: 3
---

# cap-administration · Configuration des vaults et repositories

## Finalité

**Intention :** Un product owner peut configurer les vaults que l'application ouvre `[hypothèse]`, et un product owner ou un business analyst peut choisir l'un de ces vaults pour l'ouvrir et voir les repositories que le vault déclare.

**Réussite :** Pour un vault ouvert, l'application liste chaque repository que le vault déclare avec son nom, son remote et sa branche.

## Utilisateurs servis

- **Product owner** : choisit les vaults que l'application ouvre `[hypothèse]`.
- **Product owner** et **business analyst** : voient les repositories liés au produit `[déclaré]` (cadrage d'agf-studio, 2026-10-20 : « un affichage qui montre les repositories qui ont été liés »).

## Frontière

**Inclut :**

- Choisir et ouvrir un vault configuré.
- La configuration des vaults que l'application ouvre.
- L'affichage des repositories que le vault déclare.

**N'inclut pas :**

- Déclarer, modifier ou supprimer un repository lié : agf-studio le lit, il ne l'écrit pas `[hypothèse]` (agf-studio est une vue en lecture, `PRD` Périmètre).
- Lire le contenu d'un repository lié : seule la liste est montrée `[hypothèse]`.
- Le rôle d'administrateur, le mapping des groupes d'annuaire, le journal système et les webhooks de l'ancienne direction : ils ne font plus partie du produit (voir `prd#d2`).
- La lecture d'un artefact (voir `cap-consultation`).

## Provenance

- Cadrage d'agf-studio, product owner d'agf-studio, 2026-10-20 (`inbox/cadrage-agf-studio-2026-10-20.md`, transcription : « Autre point très important : on a la possibilité de lier des repositories ») `[déclaré]`
- `uv run agf-method/scripts/resolve.py --config` : les repositories que le vault déclare, sous la clé `repositories[]` avec `name`, `remote` et `branch` `[observé]`

## Décisions

- **d1** · 2026-10-20 · La capability est réécrite pour agf-studio le 2026-10-20 : elle décrit la configuration des vaults ouverts et l'affichage des repositories liés, lus dans agf-method/config.toml, à la place de l'administration de l'ancienne direction.
  - Raison : Cadrage d'agf-studio [déclaré] (product owner d'agf-studio, 2026-10-20, inbox/cadrage-agf-studio-2026-10-20.md), réorientation prd#d2. Ce qu'on abandonne : le raccordement d'un dépôt Git par un Admin, le mapping des groupes, le journal système et les webhooks.
  - Décidé par : exécution headless
- **d2** · 2026-10-20 · Le squelette réécrit le 2026-10-20 est approuvé au titre de l'analyste par le coordinateur, faute d'analyste dans la boucle ; le product owner relit.
  - Raison : Revue 06r, constat 3 : une capability `active` suppose un squelette approuvé.
  - Décidé par : coordinateur

## Questions ouvertes

- **q4** · 2026-10-20 · open · Qui configure les vaults que l'application ouvre, et comment un vault se désigne-t-il (chemin local, remote git) ? Le cadrage ne le dit pas ; le product owner est supposé [hypothèse] ; lié à prd#q9, qui demande quels vaults ouvrir en premier.
  - Posée par : exécution headless
  - Responsable : product owner
  - Bloquante : non
