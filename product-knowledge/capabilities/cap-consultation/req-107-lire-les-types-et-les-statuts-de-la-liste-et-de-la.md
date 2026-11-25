---
id: req-107
type: requirement
title: Lire les types et les statuts de la liste et de la page avec les mots de la méthode
status: active
template_version: 1
kind: functional
provenance: null
slice: null
opportunities:
  - opp-032
features: [ftr-028]
replaces: null
adrs: []
---

# req-107 · Lire les types et les statuts de la liste et de la page avec les mots de la méthode

## Requirement

Quand le système affiche le type et le statut d'un artefact dans la liste, sur sa page ou dans son historique, il doit les écrire comme la méthode installée les écrit, de la même façon sur l'accueil, et offrir pour chacun la même explication à la demande (`req-105`).

## Critères d'acceptation

### ac1 · La liste écrit les mots de la méthode et offre leur explication

```gherkin
Étant donné un artefact de type `requirement` au statut `in-progress`
Quand sa ligne `artifact-list-row` s'affiche
Alors `artifact-list-row-type` écrit « requirement » et la pastille `artifact-list-row-status` écrit le libellé (`label`) que la méthode installée donne à `in-progress` pour ce type, « En cours » dans la méthode installée ici, lu par `agf-method resolve --artefact requirement`, sans table de traduction d'agf-studio
Et chacun des deux offre `method-explanation-trigger`
```

### ac2 · La page écrit les mêmes mots

```gherkin
Étant donné le même artefact
Quand sa page s'affiche
Alors le tag `artifact-page-tag` écrit « requirement » et `artifact-page-status-badge` écrit le libellé de `in-progress`, comme dans la liste
Et ces deux textes sont identiques à ceux de la ligne de la liste et de l'accueil
```

### ac3 · La même explication partout

```gherkin
Étant donné le statut `in-progress` d'un `feature`, dont l'explication de l'accueil est « E1 »
Quand la personne ouvre l'explication de ce statut dans la liste, sur la page, puis dans l'historique par `artifact-history-explanation-trigger`
Alors `method-explanation-text` écrit « E1 » dans les trois écrans
```

### ac4 · Un statut hors des familles du design garde son mot

```gherkin
Étant donné un artefact de type `adr` au statut `accepted`, que les familles du design ne rangent pas (`req-070#ac3`)
Quand sa ligne et sa page s'affichent
Alors la pastille écrit le libellé que la méthode installée donne à `accepted` pour le type `adr` et offre son explication lue dans la méthode installée, qui écrit l'identifiant `accepted`
```

## Sources

- Revue du premier usage par un product owner novice, 2026-10-31 (`src-014`, § 2) [observé].
- `prd#d54` [déclaré], `design#cp1` : les types et les statuts sont les mots de la méthode, avec leur explication à la demande, et non une traduction ; `ftr-028` (« Terminé quand » 4) ; `req-017`, `req-070`, `req-073`.

## Hors périmètre

- Les couleurs et les familles de la pastille : `req-070`, `req-017`.
- Le contenu de l'explication et son indisponibilité : `req-105`.
- Une table de libellés propre à agf-studio : les libellés sont ceux de la méthode installée (`prd#d54`, `ftr-028#d13`).

## Décisions

- **d1** · 2026-11-05 · req-107#ac3 cite l'identifiant de test `artifact-history-explanation-trigger` pour ouvrir l'explication dans l'historique ; l'identifiant est ajouté à sc-004 par l'UX Designer.
  - Raison : Texte du product owner d'agf-studio du 2026-11-05 (ftr-028#d15), constat R11 de la revue ftr-028#d7.
  - Décidé par : Analyst
- **d2** · 2026-11-05 · req-107#ac1, #ac2 et #ac4 : la liste, la page et l'historique écrivent le statut par son libellé (`label`) que la méthode installée donne, le type tel que la méthode l'écrit ; l'identifiant du statut se lit dans le panneau d'explication ; req-107#ac3 inchangé, la même explication partout.
  - Raison : Décision ftr-028#d13 du product owner d'agf-studio, 2026-11-05 (réponse à ftr-028#q6) ; précise ftr-028#d2.
  - Décidé par : Analyst
- **d3** · 2026-11-06 · Passage au statut active confirmé : Si `replaces` est renseigné, le requirement remplacé devient `retired` dans le même changement. ; Si `provenance.verified` est false, le requirement reste signalé comme non vérifiée jusqu'à confirmation.
  - Raison : confirmé par analyst
  - Décidé par : analyst
