---
id: req-022
type: requirement
title: Afficher le graphe local à côté d'un artefact
status: active
template_version: 1
kind: functional
provenance: null
slice: null
opportunities:
  - opp-014
features:
  - ftr-006
replaces: null
adrs: []
---

# req-022 · Afficher le graphe local à côté d'un artefact

## Requirement

Quand le système affiche la page d'un artefact, il doit afficher à côté de lui un graphe local qui relie l'artefact aux artefacts auxquels il est relié, dans les deux sens.
Si la lecture des liens échoue, alors le système doit dire que les liens sont indisponibles, sans montrer un graphe à un seul point.

## Critères d'acceptation

### ac1 · L'artefact et ses voisins

```gherkin
Étant donné un artefact A qui cite un artefact B, et un artefact C qui cite A
Quand la page de A s'affiche
Alors le graphe local contient trois points, A, B et C
Et un trait relie A à B et un trait relie C à A, dans le sens du lien
```

### ac2 · Aller à un voisin

```gherkin
Étant donné le graphe local de la page de A
Quand l'utilisateur choisit le point B
Alors la page de B s'affiche
```

### ac3 · Un artefact sans lien

```gherkin
Étant donné un artefact sans lien sortant ni entrant
Quand sa page s'affiche
Alors le graphe local contient un seul point, l'artefact lui-même
```

### ac4 · Un lien vers un ID absent du vault `[hypothèse]`

```gherkin
Étant donné un artefact A dont un champ de lien contient `ftr-901`, absent du vault
Quand la page de A s'affiche
Alors le graphe local contient un point « ftr-901 » marqué introuvable
Et un trait relie A à ce point
```

### ac5 · Deux champs qui lient la même paire

```gherkin
Étant donné un artefact A qui cite un artefact B dans deux champs de lien différents
Quand la page de A s'affiche
Alors un seul trait relie A à B
```

### ac6 · Des liens indisponibles

```gherkin
Étant donné un artefact A dont la lecture des liens échoue ou dépasse le délai
Quand la page de A s'affiche
Alors le graphe local dit que les liens sont indisponibles
Mais il ne montre pas un graphe réduit au seul point A
Et le corps de la page de A reste affiché
```

### ac7 · Aller à un voisin au clavier

```gherkin
Étant donné le graphe local de la page de A, qui relie A à B
Quand l'utilisateur atteint le point B au clavier et le choisit
Alors la page de B s'affiche
```

### ac8 · Deux artefacts qui se citent l'un l'autre

```gherkin
Étant donné un artefact A qui cite un artefact B, et B qui cite A
Quand la page de A s'affiche
Alors le graphe local contient deux points, A et B
Et un trait va de A à B et un autre de B à A
```

### ac9 · Un artefact qui se cite lui-même

```gherkin
Étant donné un artefact A dont un champ de lien contient son propre ID
Quand la page de A s'affiche
Alors ce lien n'ajoute ni point ni trait au graphe local
```

### ac10 · Choisir un point introuvable

```gherkin
Étant donné le graphe local de la page de A, avec un point « ftr-901 » marqué introuvable
Quand l'utilisateur choisit ce point
Alors la page de A reste affichée
Et le système dit que l'artefact ftr-901 est introuvable dans le vault
```

## Hors périmètre

- Les voisins des voisins : le graphe local montre les artefacts directement reliés `[hypothèse]`.
- Le graphe de tous les artefacts du vault (voir le requirement du graphe global de `cap-navigation`).

## Décisions

- **d1** · 2026-10-23 · Verdict global : bon (revue du code, tour 1, run code-reviewer-abcc6ab2) : Passé : aucun blocker ni major ; 3 minors (géométrie SVG écrite hors des jetons, identifiant artifact-links-panel qui n'englobe plus le graphe, identifiant du message « pas encore disponible » absent du catalogue de sc-005). Les captures suivent cp4, cp5 et les états st5 et st6 de sc-005.
  - Raison : If `replaces` is set, the replaced requirement becomes `retired` in the same change. | If `provenance.verified` is false, the requirement stays flagged as unverified until confirmed.
  - Décidé par : reviewer
- **d2** · 2026-10-23 · Passage au statut active confirmé : Si `replaces` est renseigné, le requirement remplacé devient `retired` dans le même changement. ; Si `provenance.verified` est false, le requirement reste signalé comme non vérifiée jusqu'à confirmation.
  - Raison : confirmé par reviewer
  - Décidé par : reviewer
