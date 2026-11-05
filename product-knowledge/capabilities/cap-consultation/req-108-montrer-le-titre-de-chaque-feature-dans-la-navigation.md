---
id: req-108
type: requirement
title: Montrer le titre de chaque feature dans la navigation de la livraison
status: active
template_version: 4
kind: functional
provenance: null
slice: null
opportunities:
  - opp-032
features: [ftr-028]
replaces: null
adrs: []
---

# req-108 · Montrer le titre de chaque feature dans la navigation de la livraison

## Requirement

Quand le système affiche la section de livraison de l'arbre de navigation, il doit écrire pour chaque feature son titre avant son nom de dossier.
Si le titre d'une feature est illisible, alors le système doit écrire son nom de dossier seul.

## Critères d'acceptation

### ac1 · Le titre précède le nom de dossier

```gherkin
Étant donné la feature `ftr-003`, dans le dossier `ftr-003-lire-la-connaissance-de-son-produit`, titrée « Lire la connaissance de son produit »
Quand la section de livraison de l'arbre s'affiche
Alors `shell-tree-artifact-title` de cette feature écrit « Lire la connaissance de son produit »
Et il précède `shell-tree-artifact-name`, qui écrit `ftr-003-lire-la-connaissance-de-son-produit`
```

### ac2 · Chaque feature a son titre

```gherkin
Étant donné un espace de 28 features lisibles
Quand la section de livraison de l'arbre s'affiche
Alors chacune des 28 lignes porte un `shell-tree-artifact-title` non vide
```

### ac3 · Un titre illisible n'est pas inventé

```gherkin
Étant donné une feature dont le titre est illisible
Quand la section de livraison de l'arbre s'affiche
Alors sa ligne écrit le nom de dossier seul, sans `shell-tree-artifact-title`
Et la ligne s'ouvre comme les autres
```

## Sources

- Revue du premier usage par un product owner novice, 2026-10-31 (`src-014`, § 4 et § 6) [observé] : « des noms de dossiers dans le désordre, pas des titres ».
- `ftr-028` (« Terminé quand » 5) ; `req-076` pour l'arbre.

## Hors périmètre

- L'ordre et le regroupement par statut des features : non demandés par `ftr-028`.
- Les titres dans la recherche : `req-077`.
- Les IDs cités sur l'accueil : `req-106`.

## Décisions

- **d1** · 2026-11-05 · Passage au statut active confirmé : Si `replaces` est renseigné, le requirement remplacé devient `retired` dans le même changement. ; Si `provenance.verified` est false, le requirement reste signalé comme non vérifiée jusqu'à confirmation.
  - Raison : confirmé par analyst
  - Décidé par : analyst
