---
id: req-005
type: requirement
title: Une entrée du journal sans copie WORM déclenche un signal d'alerte
status: retired
template_version: 4
kind: functional
provenance: null
slice: null
opportunities:
  - opp-002
features: []
replaces: null
adrs:
  - adr-013
---

# req-005 · Une entrée du journal sans copie WORM déclenche un signal d'alerte

## Requirement

Tant qu'une entrée du journal d'approbations n'a pas de copie WORM plus de 15 minutes après son écriture, le système doit compter cette entrée dans un signal d'alerte exposé à l'exploitation.

## Critères d'acceptation

### ac1 · Une entrée sans copie après 15 minutes

```gherkin
Étant donné une entrée du journal d'approbations écrite à 10 h 00 dont la copie WORM a échoué
Quand l'exploitation lit le signal d'alerte à 10 h 16
Alors le signal indique une entrée sans copie WORM
```

### ac2 · Une entrée récente n'est pas comptée

```gherkin
Étant donné une entrée du journal d'approbations écrite à 10 h 00 dont la copie WORM n'est pas encore confirmée
Quand l'exploitation lit le signal d'alerte à 10 h 14
Alors le signal indique zéro entrée sans copie WORM
```

### ac3 · Des copies toutes confirmées

```gherkin
Étant donné trois entrées du journal d'approbations écrites à 10 h 00, toutes copiées dans le stockage WORM
Quand l'exploitation lit le signal d'alerte à 10 h 30
Alors le signal indique zéro entrée sans copie WORM
```

### ac4 · Plusieurs entrées sans copie

```gherkin
Étant donné deux entrées du journal d'approbations écrites à 10 h 00 dont la copie WORM a échoué
Et une troisième entrée écrite à 10 h 00 et copiée
Quand l'exploitation lit le signal d'alerte à 10 h 20
Alors le signal indique deux entrées sans copie WORM
```

## Hors périmètre

- L'acheminement du signal vers l'astreinte (règle d'alerte, outil de notification) relève de l'exploitation.
- La nouvelle tentative de copie avant tout signalement est couverte par `req-011`.

## Décisions

- **d1** · 2026-10-20 · Passage au statut retired confirmé : Soit elle est remplacée par un requirement `active` (qui la nomme dans `replaces`), soit chaque feature de `features` est `dropped`, soit le comportement a été supprimé par une feature `done`. ; Le fichier est conservé, jamais supprimé.
  - Raison : confirmé par coordinateur
  - Décidé par : coordinateur
