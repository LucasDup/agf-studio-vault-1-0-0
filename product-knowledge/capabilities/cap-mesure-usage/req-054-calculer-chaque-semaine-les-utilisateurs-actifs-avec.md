---
id: req-054
type: requirement
title: Calculer chaque semaine les utilisateurs actifs avec un agent
status: proposed
template_version: 3
kind: functional
provenance: null
opportunities: []
features: []
replaces: null
adrs:
  - adr-050
  - adr-051
---

# req-054 · Calculer chaque semaine les utilisateurs actifs avec un agent

## Requirement

Le système doit calculer kpi-001 pour chaque semaine calendaire à partir d'événements d'usage (connexion, ouverture d'un espace, message à un agent, « OK ») qui portent chacun un pseudonyme stable de l'utilisateur et son rôle, sans qu'aucune identité n'apparaisse dans les données d'usage.

## Critères d'acceptation

### ac1 · Un utilisateur compte une fois par semaine

```gherkin
Étant donné un product owner qui envoie un message à un agent dans l'espace « ABC » le lundi et dans l'espace « XYZ » le jeudi de la même semaine calendaire
Et un business analyst qui se connecte cette semaine-là sans envoyer de message à un agent
Quand kpi-001 est calculé pour cette semaine
Alors kpi-001 vaut 1 pour cette semaine
```

### ac2 · Le pseudonyme est stable et aucune identité n'apparaît

```gherkin
Étant donné un utilisateur « dev-a », product owner, qui envoie un message à un agent pendant deux semaines calendaires
Quand les données d'usage de ces deux semaines sont consultées
Alors ses événements portent le même pseudonyme et le rôle product owner
Et ni « dev-a » ni aucune autre identité n'apparaît dans les données d'usage
```

### ac3 · Les événements d'usage enregistrés

```gherkin
Étant donné un utilisateur qui se connecte, ouvre l'espace « ABC », envoie un message à un agent puis clique « OK »
Quand les données d'usage de la semaine sont consultées
Alors elles contiennent un événement connexion, un événement ouverture d'un espace, un événement message à un agent et un événement « OK », pour ce même pseudonyme
```
