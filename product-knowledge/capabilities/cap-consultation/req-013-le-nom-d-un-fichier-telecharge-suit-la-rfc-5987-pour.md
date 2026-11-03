---
id: req-013
type: requirement
title: Le nom d'un fichier téléchargé suit la RFC 5987 pour les caractères non ASCII
status: retired
template_version: 4
kind: functional
provenance: null
slice: null
opportunities:
  - opp-003
features: []
replaces: null
adrs: []
---

# req-013 · Le nom d'un fichier téléchargé suit la RFC 5987 pour les caractères non ASCII

## Requirement

Quand la réponse d'un téléchargement porte un nom de fichier encodé selon la RFC 5987 (paramètre `filename*` de l'en-tête `Content-Disposition`), le système doit proposer à l'utilisateur le nom décodé de ce paramètre, de préférence au paramètre `filename`.

## Critères d'acceptation

### ac1 · Nom non ASCII

```gherkin
Étant donné une réponse de téléchargement dont l'en-tête Content-Disposition est « attachment; filename*=UTF-8''rapport%20d%C3%A9finitif.zip »
Quand le navigateur de l'utilisateur propose d'enregistrer le fichier
Alors le nom proposé est « rapport définitif.zip »
```

### ac2 · Les deux paramètres sont présents

```gherkin
Étant donné une réponse de téléchargement dont l'en-tête Content-Disposition est « attachment; filename="rapport-definitif.zip"; filename*=UTF-8''rapport%20d%C3%A9finitif.zip »
Quand le navigateur de l'utilisateur propose d'enregistrer le fichier
Alors le nom proposé est « rapport définitif.zip »
```

### ac3 · Nom ASCII seul

```gherkin
Étant donné une réponse de téléchargement dont l'en-tête Content-Disposition est « attachment; filename="rapport.zip" »
Quand le navigateur de l'utilisateur propose d'enregistrer le fichier
Alors le nom proposé est « rapport.zip »
```

### ac4 · Encodage invalide

```gherkin
Étant donné une réponse de téléchargement dont l'en-tête Content-Disposition est « attachment; filename*=UTF-8''rapport%ZZ.zip » et dont le nom par défaut du composant est « forensic-export-p1.zip »
Quand le navigateur de l'utilisateur propose d'enregistrer le fichier
Alors le nom proposé est « forensic-export-p1.zip »
```

## Hors périmètre

- Le nom du fichier est choisi par le back end ; ce requirement ne modifie pas les noms qu'il produit.

## Décisions

- **d1** · 2026-10-20 · Passage au statut retired confirmé : Soit elle est remplacée par un requirement `active` (qui la nomme dans `replaces`), soit chaque feature de `features` est `dropped`, soit le comportement a été supprimé par une feature `done`. ; Le fichier est conservé, jamais supprimé.
  - Raison : confirmé par coordinateur
  - Décidé par : coordinateur
