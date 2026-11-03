---
id: req-017
type: requirement
title: Rendre le frontmatter en tags et en pastilles de statut
status: active
template_version: 4
kind: functional
provenance: null
slice: null
opportunities:
  - opp-013
features:
  - ftr-003
replaces: null
adrs: []
---

# req-017 · Rendre le frontmatter en tags et en pastilles de statut

## Requirement

Quand le système affiche la page d'un artefact, il doit rendre son frontmatter en tags et en pastille de statut à code couleur, et non en YAML.
Si le frontmatter de l'artefact est illisible, alors le système doit dire que le frontmatter est illisible et afficher quand même le corps.

## Critères d'acceptation

### ac1 · Le statut est une pastille, le type est un tag

```gherkin
Étant donné un artefact dont le frontmatter porte `type: requirement` et `status: active`
Quand la page de l'artefact s'affiche
Alors le statut « active » apparaît dans une pastille de statut
Et le type « requirement » apparaît comme un tag `[hypothèse]`
Et aucune ligne `clé: valeur` ni aucun séparateur `---` du YAML n'est visible au sommet de la page
```

### ac2 · Un champ de lien n'est pas rendu en tags ici

```gherkin
Étant donné un artefact dont le champ `opportunities` contient `opp-901` et `opp-902`
Quand la page de l'artefact s'affiche
Alors le frontmatter rendu ne montre aucun tag « opp-901 » ni « opp-902 »
Et ces deux ID apparaissent une seule fois, dans la liste des liens sortants (voir `req-020`)
```

### ac3 · Le code couleur est le même pour tous les types

```gherkin
Étant donné une capability et un requirement qui ont tous deux le statut active
Quand leurs pages s'affichent
Alors leurs pastilles de statut ont la même couleur
```

### ac4 · Deux statuts ont deux couleurs

```gherkin
Étant donné deux requirements, l'un au statut active et l'autre au statut retired
Quand leurs pages s'affichent
Alors leurs pastilles de statut ont deux couleurs différentes
```

### ac5 · Un statut sans couleur définie

```gherkin
Étant donné un artefact dont le statut est « en-attente », une valeur à laquelle aucune couleur n'est attribuée
Quand la page de l'artefact s'affiche
Alors le statut « en-attente » apparaît dans une pastille de couleur neutre
Et le mot « en-attente » est écrit dans la pastille
```

### ac6 · Un frontmatter illisible

```gherkin
Étant donné un artefact dont le frontmatter n'est pas du YAML valide et dont le corps contient un titre « Besoin »
Quand la page de l'artefact s'affiche
Alors la page dit que le frontmatter est illisible
Et le corps de l'artefact s'affiche, avec l'intertitre « Besoin »
```

## Hors périmètre

- Les couleurs elles-mêmes (voir `cap-consultation#q3`) et la liste des champs rendus en tags (voir `cap-consultation#q4`) : elles relèvent du design.
- Les champs de lien (`opportunities`, `features`, `replaces`, `adrs`) : ils sont rendus par le requirement des liens sortants (`req-020`), donc une seule fois.
- Le type rendu comme un tag est une `[hypothèse]` : le cadrage dit « des petits tags, des pastilles » sans lister de champs.

## Décisions

- **d1** · 2026-10-21 · Revue du code : passed au tour 3 (run code-reviewer-e8f09d63) : Validé : aucun blocker ni major. Le diff couvre req-017#ac1 à ac6, et les six captures sont conformes à cp1, cp2 et sc-004. Il reste 3 minors : le titre d'un frontmatter illisible peut reprendre la valeur YAML cassée, la marque de la pastille neutre utilise une couleur hors jetons, et des noms de classe sont écrits en entier au lieu d'être importés.
  - Raison : If `replaces` is set, the replaced requirement becomes `retired` in the same change. | If `provenance.verified` is false, the requirement stays flagged as unverified until confirmed.
  - Décidé par : reviewer
- **d2** · 2026-10-21 · Passage au statut active confirmé : Si `replaces` est renseigné, le requirement remplacé devient `retired` dans le même changement. ; Si `provenance.verified` est false, le requirement reste signalé comme non vérifiée jusqu'à confirmation.
  - Raison : confirmé par reviewer
  - Décidé par : reviewer
