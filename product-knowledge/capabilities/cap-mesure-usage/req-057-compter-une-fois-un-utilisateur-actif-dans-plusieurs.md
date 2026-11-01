---
id: req-057
type: requirement
title: Compter une fois un utilisateur actif dans plusieurs espaces
status: proposed
template_version: 4
kind: functional
provenance: null
slice: null
opportunities: []
features: [ftr-014]
replaces: null
adrs:
  - adr-018
  - adr-019
---

# req-057 · Compter une fois un utilisateur actif dans plusieurs espaces

## Requirement

Quand un utilisateur envoie un message à un agent dans plusieurs espaces pendant la même semaine calendaire, le système doit le compter une seule fois dans kpi-001 pour cette semaine.
Ce requirement appartient à la tranche partagée (`prd#d32`) : la tranche locale n'a qu'un espace déclaré. Il complète `req-054`, qui calcule kpi-001 pour un espace.

## Critères d'acceptation

### ac1 · Un utilisateur présent dans deux espaces compte une fois

```gherkin
Étant donné un product owner qui envoie un message à un agent dans l'espace « ABC » le lundi et dans l'espace « XYZ » le jeudi de la même semaine calendaire
Et un business analyst qui se connecte cette semaine-là sans envoyer de message à un agent
Quand kpi-001 est calculé pour cette semaine
Alors kpi-001 vaut 1 pour cette semaine
```

### ac2 · Deux utilisateurs dans deux espaces comptent deux fois

```gherkin
Étant donné un product owner qui envoie un message à un agent dans l'espace « ABC » le lundi
Et un business analyst qui envoie un message à un agent dans l'espace « XYZ » le jeudi de la même semaine calendaire
Quand kpi-001 est calculé pour cette semaine
Alors kpi-001 vaut 2 pour cette semaine
```

## Hors périmètre

- Le calcul de kpi-001 pour un seul espace : voir `req-054`.
- Les événements d'usage autres que les conversations : tranche partagée (`cap-mesure-usage#d2`).

## Décisions

- **d1** · 2026-10-21 · [déclaré] (product owner d'agf-studio, 2026-10-21) Le décompte d'un utilisateur présent dans plusieurs espaces est un requirement à part, de la tranche partagée (prd#d32), qui complète req-054 : un utilisateur qui écrit à un agent dans deux espaces la même semaine compte une fois dans kpi-001.
  - Raison : Le critère ac4 de req-054 ne pouvait être cité par aucune story de la tranche locale, qui n'a qu'un espace (adr-025) ; il quitte req-054 pour ne pas bloquer la couverture de ftr-002. Le requirement ne nomme aucune feature, la tranche partagée n'en a pas encore. ac2 (deux utilisateurs, deux espaces, kpi-001 = 2) est ajouté par l'analyste [hypothèse] pour borner le comptage.
  - Décidé par : coordinateur (délégation du product owner, 2026-10-21)
