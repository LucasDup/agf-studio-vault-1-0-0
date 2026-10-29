---
id: req-077
type: requirement
title: Rechercher un artefact par son titre ou son ID
status: proposed
template_version: 4
kind: functional
provenance: null
slice: null
opportunities: []
features: [ftr-011]
replaces: null
adrs: []
---

# req-077 · Rechercher un artefact par son titre ou son ID

## Requirement

Tant qu'un espace est ouvert, le système doit permettre de rechercher ses artefacts par correspondance partielle sur le titre ou l'ID uniquement, avec des résultats affichant titre, type et statut, regroupés par Product Knowledge et Product Delivery.
Si aucun artefact ne correspond, alors le système doit le dire en conservant la saisie.

## Critères d'acceptation

### ac1 · Trouver par fragment de titre

```gherkin
Étant donné un artefact intitulé « Export des données » dans Product Knowledge
Quand l'utilisateur recherche « Export »
Alors le résultat « Export des données » apparaît avec son type et son statut
Et il est regroupé sous Product Knowledge
```

### ac2 · Trouver par fragment d'ID

```gherkin
Étant donné une feature d'ID ftr-900 dans Product Delivery
Quand l'utilisateur recherche « ftr-9 »
Alors la feature ftr-900 apparaît sous Product Delivery
```

### ac3 · Ne pas rechercher dans le corps

```gherkin
Étant donné un artefact dont seul le corps contient « motuniquecorps »
Quand l'utilisateur recherche « motuniquecorps »
Alors cet artefact n'apparaît pas dans les résultats
```

### ac4 · Aucun résultat

```gherkin
Étant donné aucun titre ni ID contenant « zzzintrouvable »
Quand l'utilisateur recherche « zzzintrouvable »
Alors un message indique qu'aucun artefact ne correspond
Et la saisie « zzzintrouvable » est conservée
```

### ac5 · Recherche avec le panneau central masqué

```gherkin
Étant donné le panneau central masqué et la conversation visible
Quand l'utilisateur accède à la recherche
Alors il peut saisir un titre ou un ID sans afficher préalablement le panneau central
```

## Sources

- Choix du 2026-10-29 : `experience#d19` [document].

## Hors périmètre

- Normalisation de la casse et des accents, classement, saisie vide, chargement et échec : sc-017#q1.

