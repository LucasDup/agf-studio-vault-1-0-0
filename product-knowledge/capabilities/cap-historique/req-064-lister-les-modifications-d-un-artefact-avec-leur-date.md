---
id: req-064
type: requirement
title: Lister les modifications d'un artefact avec leur date affichée en JJ/MM/AAAA et leur auteur
status: proposed
template_version: 1
kind: functional
provenance: null
slice: null
opportunities:
  - opp-016
features: [ftr-003]
replaces: req-024
adrs:
  - adr-017
---

# req-064 · Lister les modifications d'un artefact avec leur date affichée en JJ/MM/AAAA et leur auteur

## Requirement

Quand l'utilisateur ouvre l'historique d'un artefact, le système doit lister les modifications du fichier de cet artefact enregistrées dans l'historique git du vault, de la plus récente à la plus ancienne, avec la date de la modification affichée en JJ/MM/AAAA et son auteur.
Si le vault n'est pas un repository git, alors le système doit dire qu'aucun historique n'est disponible et afficher quand même l'artefact.

## Critères d'acceptation

### ac1 · Les modifications de l'artefact

```gherkin
Étant donné un artefact modifié trois fois, les 2026-10-01, 2026-10-08 et 2026-10-15, par les auteurs « auteur-a », « auteur-b » et « auteur-c »
Quand l'utilisateur ouvre l'historique de cet artefact
Alors la liste contient trois lignes, dont les dates affichées sont, dans l'ordre, « 15/10/2026 », « 08/10/2026 » et « 01/10/2026 »
Et chaque ligne montre aussi l'auteur de la modification, dans l'ordre « auteur-c », « auteur-b », « auteur-a »
```

### ac2 · Une modification d'un autre fichier n'apparaît pas

```gherkin
Étant donné une modification qui touche un autre artefact du vault mais pas celui-ci
Quand l'utilisateur ouvre l'historique de cet artefact
Alors cette modification n'apparaît pas dans la liste
```

### ac3 · Un artefact sans modification enregistrée

```gherkin
Étant donné un artefact créé dans le vault mais jamais enregistré dans git
Quand l'utilisateur ouvre son historique
Alors le système dit qu'aucune modification n'est enregistrée pour cet artefact
```

### ac4 · Un vault qui n'est pas un repository git

```gherkin
Étant donné un vault qui n'est pas un repository git
Quand l'utilisateur ouvre l'historique d'un artefact
Alors le système dit qu'aucun historique n'est disponible
Et la page de l'artefact reste affichée
```

### ac5 · Un artefact dont le fichier a été renommé

```gherkin
Étant donné un artefact modifié le 2026-10-01 sous le nom de fichier « exemple-a.md », puis renommé « exemple-b.md » et modifié le 2026-10-08
Quand l'utilisateur ouvre l'historique de cet artefact
Alors la liste contient deux lignes, dont les dates affichées sont « 08/10/2026 » puis « 01/10/2026 »
```

## Hors périmètre

- Le diff de chaque modification (voir `req-025`).
- L'auteur est montré tel que git l'enregistre (`cap-historique#d3`) ; l'historique se lit avec JGit sur le clone du vault (`cap-historique#d2`, `adr-017`).
- La date affichée est la date calendaire que git enregistre, sans conversion de fuseau `[observé]` (`agf-studio-front:src/app/artifacts/artifact-history.component.ts`) ; seul son format d'affichage change : JJ/MM/AAAA (`experience#d7`).
- Ce requirement remplace `req-024`, dont l'écran affiche aujourd'hui la date en AAAA-MM-JJ `[observé]` (`agf-studio-front:src/app/artifacts/artifact-history.component.ts`) : le format attendu change le verdict de ses critères ac1 et ac5.
