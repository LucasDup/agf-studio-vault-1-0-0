---
id: req-104
type: requirement
title: Dire sur l'accueil ce que chaque chiffre compte
status: proposed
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

# req-104 · Dire sur l'accueil ce que chaque chiffre compte

## Requirement

Quand le système affiche sur l'accueil d'un espace un chiffre d'artefacts, il doit écrire avec lui ce qu'il compte : l'unité (des artefacts) et les statuts qu'il additionne, ou le type et le statut de son compte.

## Critères d'acceptation

### ac1 · Une tuile dit ce qu'elle compte

```gherkin
Étant donné un espace dont le groupe « en cours » additionne 8 artefacts aux statuts `in-progress` et `blocked`
Quand l'accueil s'affiche
Alors la tuile `vault-home-count-tile` du groupe « en cours » écrit « 8 »
Et `vault-home-count-tile-scope` de cette tuile écrit « artefacts » et les statuts `in-progress` et `blocked`
```

### ac2 · Le chiffre est la somme de ce que la tuile annonce

```gherkin
Étant donné la tuile du groupe « en cours » qui annonce les statuts `in-progress` et `blocked`
Quand on additionne, dans le décompte par type, les comptes de ces deux statuts
Alors la somme est égale au chiffre de la tuile
```

### ac3 · Un compte par type dit son type et son statut

```gherkin
Étant donné un type `requirement` qui compte 20 artefacts `active`
Quand l'accueil s'affiche
Alors le compte `vault-home-type-status-count` de cette ligne a pour nom accessible « 20 requirements au statut active »
Et le type et le statut y sont écrits comme la méthode installée les écrit, sans traduction
```

## Sources

- Revue du premier usage par un product owner novice, 2026-10-31 (`src-014`, § 2) [observé] : les compteurs 8 / 45 / 53 ne disent pas ce qu'ils comptent.
- `ftr-028` (« Terminé quand » 3), `prd#d54` (les mots du type et du statut sont ceux de la méthode installée), `req-072`, `req-030`.

## Hors périmètre

- Le regroupement des statuts en « en cours », « prévu » et « en vigueur » et la disposition des tuiles : `req-030`, `req-072`.
- L'explication d'un type ou d'un statut à la demande : `req-105`.
- Rendre une tuile cliquable : non demandé par `ftr-028`.
