---
id: req-054
type: requirement
title: Calculer chaque semaine les utilisateurs actifs avec un agent
status: proposed
template_version: 3
kind: functional
provenance: null
opportunities: []
features:
  - ftr-002
replaces: null
adrs:
  - adr-050
  - adr-051
---

# req-054 · Calculer chaque semaine les utilisateurs actifs avec un agent

## Requirement

Le système doit calculer kpi-001 pour chaque semaine calendaire à partir des conversations de l'espace, dont chaque message d'utilisateur porte un pseudonyme stable de l'utilisateur et son rôle, sans qu'aucune identité n'apparaisse dans les données d'usage ; les autres événements d'usage (connexion, ouverture d'un espace, « OK ») viennent avec la tranche partagée (`cap-mesure-usage#d2`).

## Critères d'acceptation

### ac1 · Un utilisateur compte une fois par semaine

```gherkin
Étant donné un product owner qui envoie un message à un agent dans deux conversations de l'espace « ABC », l'une le lundi et l'autre le jeudi de la même semaine calendaire
Et un business analyst qui ouvre l'application cette semaine-là sans envoyer de message à un agent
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

### ac3 · Une semaine sans donnée est signalée manquante

```gherkin
Étant donné une semaine calendaire pour laquelle aucune conversation n'est enregistrée et la mesure n'a pas tourné
Quand kpi-001 est consulté pour cette semaine
Alors la semaine est signalée comme manquante et n'est pas comptée à zéro
```

### ac4 · Un utilisateur présent dans deux espaces compte une fois

```gherkin
Étant donné un product owner qui envoie un message à un agent dans l'espace « ABC » le lundi et dans l'espace « XYZ » le jeudi de la même semaine calendaire
Et un business analyst qui se connecte cette semaine-là sans envoyer de message à un agent
Quand kpi-001 est calculé pour cette semaine
Alors kpi-001 vaut 1 pour cette semaine
```

Tranche partagée (`prd#d32`) : ce critère n'est couvert par aucune story de la tranche locale.

## Décisions

- **d1** · 2026-10-21 · [déclaré] (product owner d'agf-studio, 2026-10-21) ac1 est réécrit pour l'espace unique de la tranche locale : un product owner qui envoie un message à un agent dans deux conversations de l'espace « ABC », le lundi et le jeudi de la même semaine calendaire, et un business analyste qui ouvre l'application sans envoyer de message donnent kpi-001 = 1. Le scénario entre deux espaces devient ac4, de la tranche partagée (prd#d32), couvert par aucune story de la tranche locale.
  - Raison : Le juge des tests de ftr-002 a demandé un scénario entre deux espaces (ftr-002#q10), que la tranche locale ne peut pas avoir : un seul espace est déclaré sur le poste (prd#d32, adr-053). Le critère ac1 d'origine exigeait deux espaces ; il est gardé en ac4 plutôt que perdu. sty-029 ne cite que req-054#ac1 à req-054#ac3 (vérifié).
  - Alternatives écartées : Ajouter un second espace au profil local pour couvrir l'ancien ac1 : écarté, le profil local n'a qu'un espace (adr-053).
  - Décidé par : coordinateur (délégation du product owner, 2026-10-21)
