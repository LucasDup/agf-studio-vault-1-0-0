---
id: req-004
type: requirement
title: Le calcul rétroactif des hashes du journal aboutit après une interruption
status: retired
template_version: 4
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

# req-004 · Le calcul rétroactif des hashes du journal aboutit après une interruption

## Requirement

Quand le calcul rétroactif des hashes et des signatures du journal d'approbations est relancé après une interruption, le système doit aboutir à un journal dont toutes les entrées sont chaînées et signées, quel que soit le point d'interruption.
Si le service de signature échoue pendant le calcul, alors le système doit terminer le calcul en erreur sans le déclarer réussi.

## Critères d'acceptation

### ac1 · Calcul complet

```gherkin
Étant donné un journal de dix entrées dont aucune n'a de hash
Quand le calcul rétroactif s'exécute avec un service de signature disponible
Alors les dix entrées ont un hash de précédent, un hash d'entrée et une signature
Et la première entrée n'a pas de hash de précédent
Et la vérification de la chaîne du journal ne signale aucune rupture
```

### ac2 · Interruption par le service de signature

```gherkin
Étant donné un journal de dix entrées dont aucune n'a de hash
Et un service de signature qui échoue à la cinquième demande
Quand le calcul rétroactif s'exécute
Alors le calcul se termine en erreur
Et le calcul n'est pas consigné comme terminé avec succès
```

### ac3 · Relance après interruption

```gherkin
Étant donné le calcul rétroactif interrompu à la cinquième entrée d'un journal de dix entrées
Et un service de signature de nouveau disponible
Quand le calcul rétroactif est relancé
Alors les dix entrées ont un hash de précédent, un hash d'entrée et une signature
Et la vérification de la chaîne du journal ne signale aucune rupture
```

### ac4 · Relance sans rien à calculer

```gherkin
Étant donné un journal dont toutes les entrées ont un hash et une signature
Quand le calcul rétroactif est relancé
Alors aucune entrée n'est modifiée
Et le calcul se termine sans erreur
```

## Hors périmètre

- Le déclenchement du calcul (au démarrage ou sur demande) n'est pas fixé ici.

## Décisions

- **d1** · 2026-10-20 · Passage au statut retired confirmé : Soit elle est remplacée par un requirement `active` (qui la nomme dans `replaces`), soit chaque feature de `features` est `dropped`, soit le comportement a été supprimé par une feature `done`. ; Le fichier est conservé, jamais supprimé.
  - Raison : confirmé par coordinateur
  - Décidé par : coordinateur
