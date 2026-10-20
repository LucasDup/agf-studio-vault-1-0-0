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
features:
  - ftr-001
replaces: null
adrs: []
---

# req-027 · Lister les repositories liés d'un vault

## Requirement

Quand l'utilisateur ouvre l'affichage des repositories d'un vault ouvert, le système doit lister chaque repository que le vault déclare, avec son nom, son remote et sa branche, le remote étant montré sans le credential qu'il peut contenir.

## Critères d'acceptation

### ac1 · Chaque repository lié est listé

```gherkin
Étant donné un vault qui déclare deux repositories, « api » (remote `git@example.org:produit/api.git`, branche main) et « web » (remote `git@example.org:produit/web.git`, branche develop)
Quand l'utilisateur ouvre l'affichage des repositories
Alors la liste contient deux lignes
Et la première montre le nom « api », le remote `git@example.org:produit/api.git` et la branche main
Et la seconde montre le nom « web », le remote `git@example.org:produit/web.git` et la branche develop
```

### ac2 · Un vault sans repository lié

```gherkin
Étant donné un vault qui ne déclare aucun repository
Quand l'utilisateur ouvre l'affichage des repositories
Alors le système dit qu'aucun repository n'est lié à ce vault
```

### ac3 · Un repository ajouté apparaît

```gherkin
Étant donné un vault dont l'affichage des repositories liste un repository
Et un second repository déclaré ensuite par le vault
Quand l'utilisateur ouvre de nouveau l'affichage des repositories
Alors la liste contient les deux repositories
```

### ac4 · Un remote qui contient un credential

```gherkin
Étant donné un vault qui déclare un repository « api » dont le remote est `https://utilisateur-a:secret-a@example.org/produit/api.git`
Quand l'utilisateur ouvre l'affichage des repositories
Alors la ligne de « api » montre le remote `https://example.org/produit/api.git`
Et ni « utilisateur-a » ni « secret-a » ne s'affiche
```

## Hors périmètre

- Déclarer, modifier ou supprimer un repository lié : le vault le déclare, agf-studio le lit.
- Lire le contenu d'un repository lié `[hypothèse]`.
- Source du comportement : `uv run agf-method/scripts/resolve.py --config` donne les repositories que le vault déclare, sous la clé `repositories[]` avec `name`, `remote` et `branch` `[observé]`.
- Le masquage d'un credential n'est demandé par aucune source : c'est un choix de prudence `[hypothèse]` du coordinateur.
