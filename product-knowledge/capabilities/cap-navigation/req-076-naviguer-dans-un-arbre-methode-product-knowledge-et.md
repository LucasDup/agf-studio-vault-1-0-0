---
id: req-076
type: requirement
title: Naviguer dans un arbre Méthode, Product Knowledge et Product Delivery
status: proposed
template_version: 4
kind: functional
provenance: null
slice: navigation
opportunities: []
features: [ftr-012]
replaces: null
adrs: []
---

# req-076 · Naviguer dans un arbre Méthode, Product Knowledge et Product Delivery

## Requirement

Tant qu'un espace est ouvert, le système doit présenter à gauche un arbre dépliable séparant Méthode, Product Knowledge et Product Delivery, avec les artefacts du vault dans leur section respective et les entrées Équipe des agents, Artefacts et cycles de vie, Personnalisation dans Méthode.

## Critères d'acceptation

### ac1 · Les trois sections

```gherkin
Étant donné un espace contenant une capability dans product-knowledge et une feature dans product-delivery
Quand l'utilisateur ouvre cet espace
Alors l'arbre présente Méthode, Product Knowledge et Product Delivery
Et la capability est accessible sous Product Knowledge
Et la feature est accessible sous Product Delivery
Et Méthode présente Équipe des agents, Artefacts et cycles de vie et Personnalisation
```

### ac2 · Replier puis déplier une section

```gherkin
Étant donné la section Product Knowledge dépliée
Quand l'utilisateur la replie puis la déplie
Alors ses artefacts sont à nouveau accessibles dans l'arbre
Et les sections Méthode et Product Delivery restent accessibles
```

### ac3 · Regrouper les seuls artefacts

```gherkin
Étant donné la liste des artefacts avec leur type et leur chemin source
Quand l'arbre est affiché
Alors Product Knowledge précède Product Delivery après Méthode
Et chaque artefact apparaît dans la racine indiquée par son chemin source, puis sous son type
Et les dossiers intermédiaires sont des groupes non ouvrables comme artefacts
Et aucun fichier technique absent de la liste ne devient un artefact
Et les trois entrées Méthode indiquent « Explications à venir » sans simuler leur contenu
```

### ac4 · Distinguer attente, erreur et absence

```gherkin
Étant donné une liste en chargement, en échec ou chargée sans artefact
Quand l'utilisateur consulte l'arbre
Alors ces états portent respectivement une attente, une erreur avec Réessayer ou une indication de section vide
Et les sections, la recherche et le retour à l'aperçu restent accessibles
Et un échec ne présente pas les artefacts d'un autre espace
```

## Sources

- Navigation retenue le 2026-10-29, `experience#d19`, coque `sc-017` [document].

## Hors périmètre

- Les chemins source déterminent la racine puis les dossiers sous le type ; un type inconnu reste affiché sous son libellé. Les accès aux repositories et au journal restent dans la navigation d'espace, l'historique dans la lecture ; aucun nouveau graphe n'est requis ici.
- Le contenu explicatif de Méthode est un comportement distinct.

