---
id: req-021
type: requirement
title: Montrer les liens entrants d'un artefact, calculés à la lecture
status: active
template_version: 1
kind: functional
provenance: null
slice: null
opportunities:
  - opp-014
features:
  - ftr-003
replaces: null
adrs: []
---

# req-021 · Montrer les liens entrants d'un artefact, calculés à la lecture

## Requirement

Quand le système affiche la page d'un artefact, il doit lister les artefacts dont un champ de lien pointe vers lui, avec l'ID, le titre et le statut de chacun.
Si le calcul des liens entrants échoue ou dépasse 10 secondes `[hypothèse]`, alors le système doit afficher le reste de la page et dire que les liens entrants sont indisponibles.

## Critères d'acceptation

### ac1 · Les artefacts qui pointent vers celui-ci sont listés

```gherkin
Étant donné `opp-901` cité dans le champ `opportunities` de deux requirements, `req-902` et `req-903`
Quand la page de `opp-901` s'affiche
Alors la liste des liens entrants contient deux lignes, `req-902` et `req-903`
Et chaque ligne montre l'ID, le titre et le statut de l'artefact
```

### ac2 · Un lien retiré disparaît de la liste

```gherkin
Étant donné `req-903` modifié pour ne plus citer `opp-901`
Quand la page de `opp-901` s'affiche de nouveau
Alors la liste des liens entrants ne contient plus que `req-902`
```

### ac3 · Aucun lien entrant

```gherkin
Étant donné un artefact qu'aucun champ de lien ne cite
Quand sa page s'affiche
Alors la page dit qu'aucun artefact ne pointe vers lui
```

### ac4 · Le calcul échoue ou dépasse le délai

```gherkin
Étant donné un artefact cité par un autre artefact et dont le corps est lisible
Et le calcul de ses liens entrants qui échoue, ou qui dépasse 10 secondes `[hypothèse]`
Quand sa page s'affiche
Alors le corps de l'artefact s'affiche
Et la page dit que les liens entrants sont indisponibles
Et la page ne dit pas qu'aucun artefact ne pointe vers lui
```

## Hors périmètre

- Écrire un lien entrant dans l'artefact visé : les liens inverses ne sont jamais stockés.
- Source du comportement : les liens inverses se calculent à la lecture `[document]` (`agf-method/help/artefacts.md`, section Les liens) ; `links.py incoming <id>` expose les artefacts qui pointent vers un ID par un champ de lien `[observé]` (`links.py --help`).

## Décisions

- **d1** · 2026-10-21 · Revue du code : passed au tour 2 (run code-reviewer-4dde1e1a) : Passed, round 2: no blocker or major. Two minors: the incoming links process is not really stopped when the service gives up on it, and the loading message is announced twice. The five screenshots match sc-005, st9, cp4 and cp13.
  - Raison : If `replaces` is set, the replaced requirement becomes `retired` in the same change. | If `provenance.verified` is false, the requirement stays flagged as unverified until confirmed.
  - Décidé par : reviewer
- **d2** · 2026-10-21 · Passage au statut active confirmé : Si `replaces` est renseigné, le requirement remplacé devient `retired` dans le même changement. ; Si `provenance.verified` est false, le requirement reste signalé comme non vérifiée jusqu'à confirmation.
  - Raison : confirmé par reviewer
  - Décidé par : reviewer
