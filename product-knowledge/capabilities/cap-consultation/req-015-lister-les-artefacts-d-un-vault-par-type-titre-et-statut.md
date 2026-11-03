---
id: req-015
type: requirement
title: Lister les artefacts d'un vault par type, titre et statut
status: active
template_version: 4
kind: functional
provenance: null
slice: null
opportunities:
  - opp-020
features:
  - ftr-003
replaces: null
adrs: []
---

# req-015 · Lister les artefacts d'un vault par type, titre et statut

## Requirement

Tant qu'un vault est ouvert, le système doit lister ses artefacts, classés par type puis par titre, avec le type, le titre et le statut de chacun.

## Critères d'acceptation

### ac1 · Chaque artefact est listé

```gherkin
Étant donné un vault qui contient un requirement « Export » au statut proposed et une feature « Relances » au statut draft
Quand l'utilisateur ouvre ce vault
Alors la liste contient deux lignes
Et la feature « Relances » précède le requirement « Export », car le type feature précède le type requirement
Et la ligne de la feature montre le type feature, le titre « Relances » et le statut draft
Et la ligne du requirement montre le type requirement, le titre « Export » et le statut proposed
```

### ac2 · Un document vivant sans ID est listé

```gherkin
Étant donné un vault dont le PRD n'a pas d'ID et porte le titre « Produit A » au statut draft
Quand l'utilisateur ouvre ce vault
Alors la liste contient une ligne de type prd, de titre « Produit A » et de statut draft
```

### ac3 · Un vault sans artefact

```gherkin
Étant donné un vault qui ne contient aucun artefact
Quand l'utilisateur ouvre ce vault
Alors la liste est vide
Et un message dit que le vault ne contient aucun artefact
```

### ac4 · Deux artefacts du même type

```gherkin
Étant donné un vault qui contient deux requirements, « Export » et « Archive »
Quand l'utilisateur ouvre ce vault
Alors « Archive » précède « Export » dans la liste
```

## Hors périmètre

- Le tri choisi par l'utilisateur et la recherche dans la liste : aucune opportunity ne les demande.
- Le filtre par statut : il appartient à l'aperçu du vault (voir `req-030`).
- Choisir le vault que l'application ouvre (voir `cap-administration`).

## Décisions

- **d1** · 2026-10-21 · Revue du code : passed au tour 2 (run code-reviewer-289c4308) : Réussi : aucun blocker ni major ; 1 minor (la clé de vault venue de l'URL est écrite telle quelle dans les journaux). Le front et le back respectent adr-015 (lecture provisoire nommée), adr-016 et adr-015, les critères ont des tests, et les cinq captures sont conformes à sc-003, st5, cp3 et cp16.
  - Raison : If `replaces` is set, the replaced requirement becomes `retired` in the same change. | If `provenance.verified` is false, the requirement stays flagged as unverified until confirmed.
  - Décidé par : reviewer
- **d2** · 2026-10-21 · Passage au statut active confirmé : Si `replaces` est renseigné, le requirement remplacé devient `retired` dans le même changement. ; Si `provenance.verified` est false, le requirement reste signalé comme non vérifiée jusqu'à confirmation.
  - Raison : confirmé par reviewer
  - Décidé par : reviewer
