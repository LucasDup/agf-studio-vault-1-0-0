---
id: req-003
type: requirement
title: Une entrée du journal n'est pas écrite quand le service de signature est indisponible
status: retired
template_version: 1
kind: functional
provenance: null
slice: null
opportunities:
  - opp-001
features: []
replaces: null
adrs:
  - adr-013
---

# req-003 · Une entrée du journal n'est pas écrite quand le service de signature est indisponible

## Requirement

Si le service de signature est indisponible, ou ne répond pas dans son délai d'attente, pendant l'écriture d'une entrée du journal d'approbations, alors le système doit refuser l'écriture sans conserver aucune trace de l'événement qui empêcherait de le rejouer.

## Critères d'acceptation

### ac1 · Service de signature indisponible

```gherkin
Étant donné un journal d'approbations de trois entrées
Et un service de signature qui renvoie une erreur
Quand le système écrit un événement de source « github » et d'identifiant source « evt-100 »
Alors l'écriture est refusée avec une erreur
Et le journal compte toujours trois entrées
Et aucune trace de l'événement « evt-100 » n'existe dans le système
```

### ac2 · Service de signature sans réponse

```gherkin
Étant donné un service de signature qui ne répond pas dans son délai d'attente
Quand le système écrit un événement de source « github » et d'identifiant source « evt-101 »
Alors l'écriture est refusée avec une erreur à l'expiration du délai d'attente
Et aucune trace de l'événement « evt-101 » n'existe dans le système
```

### ac3 · Reprise après le retour du service

```gherkin
Étant donné l'écriture de l'événement « evt-100 » refusée parce que le service de signature était indisponible
Et un service de signature de nouveau disponible
Quand le système écrit de nouveau l'événement de source « github » et d'identifiant source « evt-100 »
Alors le journal compte quatre entrées
Et la nouvelle entrée est chaînée au hash de la troisième entrée
Et la vérification de la chaîne du journal ne signale aucune rupture
```

## Hors périmètre

- Le délai d'attente du service de signature lui-même n'est pas fixé ici (voir `opp-004`).

## Décisions

- **d1** · 2026-10-20 · Passage au statut retired confirmé : Soit elle est remplacée par un requirement `active` (qui la nomme dans `replaces`), soit chaque feature de `features` est `dropped`, soit le comportement a été supprimé par une feature `done`. ; Le fichier est conservé, jamais supprimé.
  - Raison : confirmé par coordinateur
  - Décidé par : coordinateur
