---
id: req-006
type: requirement
title: Une partition future manquante du journal déclenche un signal d'alerte
status: retired
template_version: 1
kind: functional
provenance: null
slice: null
opportunities:
  - opp-002
features: []
replaces: null
adrs: []
---

# req-006 · Une partition future manquante du journal déclenche un signal d'alerte

## Requirement

Tant que le journal d'approbations compte moins de 6 partitions mensuelles à venir, le système doit exposer à l'exploitation, dans les 15 minutes qui suivent le passage sous ce seuil, un signal d'alerte qui indique le nombre de partitions à venir.

Une partition à venir est une partition mensuelle du journal d'approbations qui couvre un mois postérieur au mois en cours.

## Critères d'acceptation

### ac1 · Seuil respecté

```gherkin
Étant donné un journal d'approbations qui compte 6 partitions mensuelles à venir
Quand l'exploitation lit le signal d'alerte
Alors le signal indique 6 partitions à venir
Et le signal n'est pas en alerte
```

### ac2 · Sous le seuil

```gherkin
Étant donné un journal d'approbations dont la maintenance des partitions est arrêtée depuis plusieurs mois
Et qui compte désormais 5 partitions mensuelles à venir
Quand 15 minutes se sont écoulées depuis le passage à 5 partitions
Alors le signal indique 5 partitions à venir
Et le signal est en alerte
```

### ac3 · Retour à la normale

```gherkin
Étant donné un signal en alerte avec 5 partitions mensuelles à venir
Quand la maintenance des partitions crée les partitions manquantes pour porter le total à 12
Et que 15 minutes se sont écoulées
Alors le signal indique 12 partitions à venir
Et le signal n'est plus en alerte
```

## Hors périmètre

- Le journal du système est partitionné par le même mécanisme et n'est pas couvert ici.
- La reprise de la maintenance des partitions est une action d'exploitation.

## Décisions

- **d1** · 2026-10-20 · Passage au statut retired confirmé : Soit elle est remplacée par un requirement `active` (qui la nomme dans `replaces`), soit chaque feature de `features` est `dropped`, soit le comportement a été supprimé par une feature `done`. ; Le fichier est conservé, jamais supprimé.
  - Raison : confirmé par coordinateur
  - Décidé par : coordinateur
