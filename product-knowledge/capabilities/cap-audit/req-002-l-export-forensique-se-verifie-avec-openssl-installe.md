---
id: req-002
type: requirement
title: L'export forensique se vérifie avec OpenSSL installé par le pipeline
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
  - adr-013
---

# req-002 · L'export forensique se vérifie avec OpenSSL installé par le pipeline

## Requirement

Quand un Auditeur demande l'export forensique d'un Projet, le système doit produire une archive signée que la vérification par OpenSSL accepte, tel qu'installé par le job de la CI sur un runner qui ne l'embarque pas, et qu'elle rejette dès qu'un octet de l'archive est modifié.

## Critères d'acceptation

### ac1 · Archive acceptée sur un runner sans OpenSSL préinstallé

```gherkin
Étant donné un runner de la CI dont l'image ne fournit pas OpenSSL
Et un job qui installe OpenSSL avant le scénario d'export vérifiable hors du système
Quand le scénario exporte l'archive d'un Projet puis la vérifie avec OpenSSL et la clé publique contenue dans l'archive, sans appeler le produit
Alors la sortie d'OpenSSL contient « Verification successful »
Et le log du job indique la version d'OpenSSL utilisée
```

### ac2 · Archive altérée

```gherkin
Étant donné une archive d'export forensique que la vérification par OpenSSL accepte
Quand un octet du journal d'approbations contenu dans l'archive est modifié
Alors la vérification par OpenSSL rejette l'archive
Et la commande de vérification se termine avec un code de sortie non nul
```

### ac3 · Outil de vérification absent

```gherkin
Étant donné un runner sur lequel OpenSSL n'est pas installé
Quand le scénario d'export vérifiable hors du système s'exécute
Alors le scénario échoue en nommant OpenSSL comme outil manquant
Et le scénario n'est ni réussi ni ignoré
```

## Hors périmètre

- L'exécution des quatre scénarios comme porte bloquante de la branche par défaut est couverte par `req-001`.

## Décisions

- **d1** · 2026-10-20 · Passage au statut retired confirmé : Soit elle est remplacée par un requirement `active` (qui la nomme dans `replaces`), soit chaque feature de `features` est `dropped`, soit le comportement a été supprimé par une feature `done`. ; Le fichier est conservé, jamais supprimé.
  - Raison : confirmé par coordinateur
  - Décidé par : coordinateur
