---
id: req-025
type: requirement
title: Montrer le diff en ligne entre deux versions d'un artefact
status: proposed
template_version: 3
kind: functional
provenance: null
opportunities:
  - opp-016
features:
  - ftr-003
replaces: null
adrs: []
---

# req-025 · Montrer le diff en ligne entre deux versions d'un artefact

## Requirement

Quand l'utilisateur choisit deux versions d'un artefact dans la liste des modifications de cet artefact (voir `req-024`), le système doit afficher leur diff en ligne, avec les passages ajoutés et retirés visibles dans le texte de l'artefact.
Si les deux versions ont le même contenu, alors le système doit dire qu'il n'y a aucune différence.

## Critères d'acceptation

### ac1 · Les passages ajoutés et retirés se voient

```gherkin
Étant donné une version 1 qui contient la phrase « Le délai est de 5 jours. » et une version 2 qui contient « Le délai est de 3 jours. »
Quand l'utilisateur choisit ces deux versions
Alors le texte montre « 5 » marqué comme retiré et « 3 » marqué comme ajouté, dans la même phrase
```

### ac2 · Lisible sans la couleur seule, sans syntaxe technique

```gherkin
Étant donné deux versions d'un artefact qui diffèrent
Quand l'utilisateur affiche leur diff en ligne
Alors un passage retiré se distingue d'un passage ajouté autrement que par la couleur, par une marque ou un traitement du texte tel qu'un barré
Et aucune ligne `@@`, `+++` ou `---` de la syntaxe d'un diff n'est visible
```

### ac3 · Deux versions identiques

```gherkin
Étant donné deux versions d'un artefact qui ont le même contenu
Quand l'utilisateur choisit ces deux versions
Alors le système dit qu'il n'y a aucune différence
```

### ac4 · Un changement de statut

```gherkin
Étant donné une version 1 dont le frontmatter porte `status: draft` et une version 2 dont le frontmatter porte `status: active`
Quand l'utilisateur choisit ces deux versions
Alors le changement de statut s'affiche sous la forme de deux pastilles de statut, « draft » puis « active »
Et aucune ligne `status: draft` ni `status: active` du YAML n'est visible
```

### ac5 · La première version

```gherkin
Étant donné un artefact dont la liste des modifications ne contient qu'une seule version, sans version antérieure
Quand l'utilisateur choisit cette version
Alors le système dit qu'il s'agit de la première version de l'artefact
```

## Hors périmètre

- La marque visuelle exacte de l'ajout et du retrait : le design la choisit (`design#q13`).
- Restaurer une version : agf-studio est une vue en lecture.
- Pour la première version, le système dit que c'est la première version ; afficher tout le texte comme ajouté est l'autre choix, que le design ou l'experience peut préférer `[hypothèse]`.
