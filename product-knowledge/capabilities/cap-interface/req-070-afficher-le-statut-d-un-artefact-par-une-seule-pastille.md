---
id: req-070
type: requirement
title: Afficher le statut d'un artefact par une seule pastille
status: active
template_version: 1
kind: functional
provenance: null
slice: null
opportunities: []
features: [ftr-010]
replaces: null
adrs: []
---

# req-070 · Afficher le statut d'un artefact par une seule pastille

## Requirement

Quand le système affiche le statut d'un artefact, il doit l'afficher par la même pastille dans tous les écrans, avec le mot du statut et la marque de sa famille.

## Critères d'acceptation

### ac1 · La même pastille partout

```gherkin
Étant donné un artefact au statut `in-progress`
Quand son statut est affiché dans l'aperçu, dans la liste, dans une ligne de lien et dans la comparaison de deux versions
Alors la pastille est identique dans les quatre écrans : le mot « in-progress » en capitales, un point plein `navy` et un fond `navy-tint`
```

### ac2 · La marque de chaque famille

```gherkin
Étant donné quatre artefacts aux statuts `draft`, `done`, `blocked` et `retired`
Quand leurs pastilles s'affichent
Alors `draft` porte un anneau creux sur fond `background`, `done` un ✓ sur fond `surface`, `blocked` un ✕ en `red` sur fond `red-tint`, et `retired` un point plein `line-strong` sur fond `surface`
Et chaque pastille écrit le mot de son statut
```

### ac3 · Un statut qui n'est dans aucune famille

```gherkin
Étant donné un artefact de type `adr` au statut `accepted`, que les six familles du design ne rangent pas
Quand sa pastille s'affiche
Alors la pastille est neutre, sur fond `surface` et en `ink-muted`, et écrit le mot « accepted »
Et elle a la même forme que les autres pastilles
```

### ac4 · Un seul composant

```gherkin
Étant donné le fichier de tokens, dont on change le fond de la famille « Actif » (`navy-tint`)
Quand l'aperçu, la liste, une ligne de lien et la comparaison de deux versions sont rechargés
Alors toutes les pastilles `in-progress` et `active` des quatre écrans ont le nouveau fond, sans exception
```

## Sources

- Retour du product owner sur l'interface et audit de l'interface construite, 2026-10-23 (`src-009`) [observé] : la pastille existe en deux versions aux règles différentes
- Design : cp1 et « Familles de pastilles » [hypothèse]

## Hors périmètre

- Le code couleur par statut et son égalité d'un type à l'autre : `req-017#ac3`, `req-017#ac4`, `req-017#ac5`.
- La famille de `accepted` et de `superseded`, que le design ne range pas : elle reste neutre tant que `design#q10` est ouverte.

## Décisions

- **d1** · 2026-10-23 · Revue du code : passed au tour 1 (run code-reviewer-b98c83d8) : Validé : aucun retour. La liste reprend le composant unique app-status-badge, dont les règles suivent les familles de pastilles de design#cp1 (req-070#ac2 et #ac3 couverts par le nouveau test), et les cinq captures draft, done, blocked, retired et accepted sont conformes au design.
  - Raison : If `replaces` is set, the replaced requirement becomes `retired` in the same change. | If `provenance.verified` is false, the requirement stays flagged as unverified until confirmed.
  - Décidé par : reviewer
- **d2** · 2026-10-23 · Passage au statut active confirmé : Si `replaces` est renseigné, le requirement remplacé devient `retired` dans le même changement. ; Si `provenance.verified` est false, le requirement reste signalé comme non vérifiée jusqu'à confirmation.
  - Raison : confirmé par reviewer
  - Décidé par : reviewer
