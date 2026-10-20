---
id: req-027
type: requirement
title: Lister les repositories liés d'un vault
status: proposed
template_version: 3
kind: functional
provenance: null
opportunities:
  - opp-018
features: []
replaces: null
adrs: []
---

# req-027 · Lister les repositories liés d'un vault

## Requirement

Quand l'utilisateur ouvre l'affichage des repositories d'un vault ouvert, le système doit lister chaque repository lié que le vault déclare, avec son nom, son remote et sa branche.

## Critères d'acceptation

### ac1 · Chaque repository lié est listé

```gherkin
Étant donné un vault dont `agf-method/config.toml` déclare deux repositories, « api » (remote `git@example.org:produit/api.git`, branche main) et « web » (remote `git@example.org:produit/web.git`, branche develop)
Quand l'utilisateur ouvre l'affichage des repositories
Alors la liste contient deux lignes
Et la première montre le nom « api », le remote `git@example.org:produit/api.git` et la branche main
Et la seconde montre le nom « web », le remote `git@example.org:produit/web.git` et la branche develop
```

### ac2 · Un vault sans repository lié

```gherkin
Étant donné un vault dont `agf-method/config.toml` ne déclare aucun repository
Quand l'utilisateur ouvre l'affichage des repositories
Alors le système dit qu'aucun repository n'est lié à ce vault
```

### ac3 · Un repository ajouté apparaît

```gherkin
Étant donné un vault dont l'affichage des repositories liste un repository
Et un second repository déclaré ensuite dans `agf-method/config.toml`
Quand l'utilisateur ouvre de nouveau l'affichage des repositories
Alors la liste contient les deux repositories
```

## Hors périmètre

- Déclarer, modifier ou supprimer un repository lié : le vault le déclare, agf-studio le lit.
- Lire le contenu d'un repository lié `[hypothèse]`.
- Source du comportement : `agf-method/config.toml` de ce vault déclare un repository par un bloc `[[repositories]]` avec `name`, `remote` et `branch` `[observé]`.
