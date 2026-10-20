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
features: []
replaces: null
adrs: []
---

# req-025 · Montrer le diff en ligne entre deux versions d'un artefact

## Requirement

Quand l'utilisateur choisit deux versions d'un artefact dans son historique, le système doit afficher leur diff en ligne, avec les passages ajoutés et retirés visibles dans le texte de l'artefact.
Si les deux versions ont le même contenu, alors le système doit dire qu'il n'y a aucune différence.

## Critères d'acceptation

### ac1 · Les passages ajoutés et retirés se voient

```gherkin
Étant donné une version 1 qui contient la phrase « Le délai est de 5 jours. » et une version 2 qui contient « Le délai est de 3 jours. »
Quand l'utilisateur choisit ces deux versions
Alors le texte montre « 5 » marqué comme retiré et « 3 » marqué comme ajouté, dans la même phrase
```

### ac2 · Aucune syntaxe technique

```gherkin
Étant donné deux versions d'un artefact qui diffèrent
Quand l'utilisateur affiche leur diff en ligne
Alors aucune ligne `@@`, `+++` ou `---` n'est visible
Et aucune ligne du texte ne commence par un `+` ou un `-` ajouté par l'affichage
```

### ac3 · Deux versions identiques

```gherkin
Étant donné deux versions d'un artefact qui ont le même contenu
Quand l'utilisateur choisit ces deux versions
Alors le système dit qu'il n'y a aucune différence
```

## Hors périmètre

- Les marques visuelles exactes de l'ajout et du retrait : elles relèvent du design.
- Restaurer une version : agf-studio est une vue en lecture.
