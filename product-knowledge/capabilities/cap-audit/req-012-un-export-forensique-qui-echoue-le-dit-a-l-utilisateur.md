---
id: req-012
type: requirement
title: Un export forensique qui échoue le dit à l'utilisateur
status: retired
template_version: 1
kind: functional
provenance: null
slice: null
opportunities:
  - opp-003
features: []
replaces: null
adrs: []
---

# req-012 · Un export forensique qui échoue le dit à l'utilisateur

## Requirement

Si l'export forensique échoue à l'une de ses étapes (demande d'export, téléchargement de l'archive, remise du fichier par le navigateur), alors le système doit afficher à l'Auditeur un message d'erreur, ne pas afficher le message de réussite et rendre de nouveau disponible l'action d'export.

## Critères d'acceptation

### ac1 · La demande d'export échoue

```gherkin
Étant donné un Auditeur sur la liste d'un Projet
Et un back end qui répond par une erreur 500 à la demande d'export
Quand l'Auditeur clique sur « Exporter pour audit »
Alors le message « Échec de l'export forensique. » s'affiche
Et le message de réussite ne s'affiche pas
Et le bouton « Exporter pour audit » est de nouveau actif
```

### ac2 · Le téléchargement de l'archive échoue sur le réseau

```gherkin
Étant donné un Auditeur sur la liste d'un Projet
Et une demande d'export qui réussit
Et une connexion coupée pendant le téléchargement de l'archive
Quand l'Auditeur clique sur « Exporter pour audit »
Alors le message « Échec du téléchargement de l'archive forensique. » s'affiche
Et le message de réussite ne s'affiche pas
Et le bouton « Exporter pour audit » est de nouveau actif
```

### ac3 · La réponse de téléchargement est vide

```gherkin
Étant donné un Auditeur sur la liste d'un Projet
Et un téléchargement qui répond 200 sans contenu
Quand l'Auditeur clique sur « Exporter pour audit »
Alors le message « Échec du téléchargement de l'archive forensique. » s'affiche
Et le message de réussite ne s'affiche pas
Et aucun fichier n'est proposé au téléchargement
```

### ac4 · Le navigateur ne peut pas remettre le fichier

```gherkin
Étant donné un Auditeur sur la liste d'un Projet
Et un navigateur dont la création de l'adresse locale du fichier échoue
Quand l'Auditeur clique sur « Exporter pour audit »
Alors le message « Échec du téléchargement de l'archive forensique. » s'affiche
Et le bouton « Exporter pour audit » est de nouveau actif
```

## Hors périmètre

- Le message de limite d'export atteinte est déjà affiché et n'est pas modifié.
- Le téléchargement d'un artefact par le Lecteur ou le Validateur n'est pas couvert (voir `cap-consultation`).

## Décisions

- **d1** · 2026-10-20 · Passage au statut retired confirmé : Soit elle est remplacée par un requirement `active` (qui la nomme dans `replaces`), soit chaque feature de `features` est `dropped`, soit le comportement a été supprimé par une feature `done`. ; Le fichier est conservé, jamais supprimé.
  - Raison : confirmé par coordinateur
  - Décidé par : coordinateur
