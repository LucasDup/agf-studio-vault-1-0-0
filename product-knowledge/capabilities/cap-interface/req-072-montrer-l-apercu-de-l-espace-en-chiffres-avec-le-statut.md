---
id: req-072
type: requirement
title: Montrer l'aperçu de l'espace en chiffres, avec le statut choisi par sa pastille
status: active
template_version: 4
kind: functional
provenance: null
slice: null
opportunities: []
features: [ftr-010]
replaces: null
adrs: []
---

# req-072 · Montrer l'aperçu de l'espace en chiffres, avec le statut choisi par sa pastille

## Requirement

Quand l'utilisateur ouvre l'aperçu d'un espace, le système doit montrer les trois tuiles de chiffres sur toute la largeur du contenu, puis le décompte par type avec une pastille de statut et son compte, et laisser choisir un statut en cliquant sa pastille.

## Critères d'acceptation

### ac1 · Les trois tuiles ouvrent l'écran

```gherkin
Étant donné un espace qui compte 3 artefacts en cours, 36 prévus et 42 en vigueur
Quand l'aperçu s'affiche
Alors trois tuiles sur fond `surface` occupent ensemble toute la largeur du contenu, sur une seule ligne, au-dessus du décompte par type
Et chaque tuile écrit son libellé en capitales en JetBrains Mono 12 px et son compte en JetBrains Mono 40 px
```

### ac2 · Le décompte par type, en pastilles

```gherkin
Étant donné un type `requirement` qui compte 20 artefacts `active` et 33 `proposed`
Quand l'aperçu s'affiche
Alors la ligne du type écrit son nom en `body-strong`, puis la pastille `active` suivie de « 20 » et la pastille `proposed` suivie de « 33 », les comptes en JetBrains Mono
Et la ligne n'écrit aucun « statut : nombre » en texte brut
```

### ac3 · Le statut se choisit par sa pastille

```gherkin
Étant donné l'aperçu d'un espace
Quand l'utilisateur clique la pastille `active` du type `requirement`
Alors la liste des artefacts ne montre que ceux au statut `active`, de tous les types
Et toutes les pastilles `active` du décompte sont marquées pressées par un contour `ink` d'un pixel, sans fond plein sombre
Et l'aperçu n'a aucune seconde rangée de boutons de statut
```

### ac4 · Lever le choix

```gherkin
Étant donné un statut choisi dans l'aperçu
Quand l'utilisateur clique de nouveau une pastille de ce statut
Alors le choix est levé, les pastilles ne sont plus marquées pressées, et la liste montre tous les artefacts
```

### ac5 · Un espace sans artefact

```gherkin
Étant donné un espace qui ne contient aucun artefact
Quand l'aperçu s'affiche
Alors le message d'état de `req-030#ac3` remplace les tuiles, le décompte et la liste
Et aucune tuile, aucun compte et aucun groupe ne sont affichés
```

## Sources

- Retour du product owner sur l'interface et audit de l'interface construite, 2026-10-23 (`src-009`) [observé] : douze boutons identiques, comptes en texte brut, tuiles collées à gauche
- Design : cp15, `design#d9` [hypothèse] ; experience : « Aperçu du vault », `experience#d11`

## Hors périmètre

- Les groupes « en cours », « prévu » et « en vigueur », leur compte et la liste d'un statut : `req-030`.
- La liste elle-même, groupée par type : `req-073`.

## Décisions

- **d1** · 2026-10-23 · Verdict global : bon (revue du code, tour 1, run code-reviewer-e65a5301) : Réussi : 0 blocker, 0 major, 2 minors (tuiles en trois colonnes fixes sans repli à 320 px ; le nom de groupe « Lister les artefacts d'un statut » a disparu avec l'ancienne rangée de boutons). Les captures de l'aperçu montrent ce que demandent req-072#ac1 à ac5 et req-070#ac1 : trois tuiles pleine largeur, des pastilles suivies de leur compte en mono, un contour ink d'un pixel sur la pastille pressée et aucune seconde rangée de boutons.
  - Raison : If `replaces` is set, the replaced requirement becomes `retired` in the same change. | If `provenance.verified` is false, the requirement stays flagged as unverified until confirmed.
  - Décidé par : reviewer
- **d2** · 2026-10-23 · Passage au statut active confirmé : Si `replaces` est renseigné, le requirement remplacé devient `retired` dans le même changement. ; Si `provenance.verified` est false, le requirement reste signalé comme non vérifiée jusqu'à confirmation.
  - Raison : confirmé par reviewer
  - Décidé par : reviewer
