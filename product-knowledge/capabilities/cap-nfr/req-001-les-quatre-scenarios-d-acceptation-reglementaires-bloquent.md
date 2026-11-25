---
id: req-001
type: requirement
title: Les quatre scénarios d'acceptation réglementaires bloquent la branche par défaut
status: retired
template_version: 1
kind: functional
provenance: null
slice: null
opportunities:
  - opp-010
features: []
replaces: null
adrs:
  - adr-007
---

# req-001 · Les quatre scénarios d'acceptation réglementaires bloquent la branche par défaut

## Requirement

Quand le pipeline d'une merge request vers la branche par défaut du repository, ou celui de cette branche, s'exécute, le système doit exécuter les quatre scénarios d'acceptation réglementaires sur un runner de la CI et faire échouer le pipeline si l'un d'eux échoue ou n'est pas exécuté.

## Critères d'acceptation

### ac1 · Les quatre scénarios réussissent

```gherkin
Étant donné un runner de la CI qui héberge la base de données, le service de signature et l'annuaire de test
Quand le pipeline de la branche par défaut s'exécute
Alors le job des scénarios d'acceptation réglementaires se termine en succès
Et le rapport de tests du job liste quatre scénarios exécutés et réussis : refus de l'auto-approbation, journal exploitable après suppression du dépôt, export vérifiable hors du système, traçabilité des demandes de modification
Et le rapport ne liste aucun scénario ignoré
```

### ac2 · Un scénario échoue

```gherkin
Étant donné une modification qui fait échouer le scénario de refus de l'auto-approbation
Quand le pipeline de la merge request vers la branche par défaut s'exécute
Alors le job des scénarios d'acceptation réglementaires se termine en échec
Et le pipeline est en échec
Et la merge request n'est pas fusionnable
```

### ac3 · Un scénario est ignoré

```gherkin
Étant donné un runner dont la base de données du banc de test est injoignable
Quand le pipeline de la branche par défaut s'exécute
Alors le job des scénarios d'acceptation réglementaires se termine en échec
Et le rapport de tests nomme chaque scénario ignoré
```

## Hors périmètre

- La vérification de l'export avec OpenSSL sur un runner qui ne l'embarque pas est couverte par `req-002`.
- Le seuil d'accessibilité mesuré par le même job relève des requirements d'accessibilité de `cap-nfr`.

## Décisions

- **d1** · 2026-10-20 · Passage au statut retired confirmé : Soit elle est remplacée par un requirement `active` (qui la nomme dans `replaces`), soit chaque feature de `features` est `dropped`, soit le comportement a été supprimé par une feature `done`. ; Le fichier est conservé, jamais supprimé.
  - Raison : confirmé par coordinateur
  - Décidé par : coordinateur
