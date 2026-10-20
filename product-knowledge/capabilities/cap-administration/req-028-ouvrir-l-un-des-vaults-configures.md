---
id: req-028
type: requirement
title: Ouvrir l'un des vaults configurés
status: proposed
template_version: 3
kind: functional
provenance: null
opportunities:
  - opp-020
features:
  - ftr-005
replaces: null
adrs: []
---

# req-028 · Ouvrir l'un des vaults configurés

## Requirement

Quand l'utilisateur ouvre l'application, le système doit proposer les vaults configurés par leur nom, puis ouvrir celui que l'utilisateur choisit.
Si le vault choisi n'est pas lisible, alors le système doit dire quel vault ne s'ouvre pas, sans afficher les artefacts d'un autre vault.
Si la lecture de la liste des artefacts du vault choisi échoue ou dépasse 10 secondes `[hypothèse]`, alors le système doit dire que la liste est indisponible pour ce vault, sans afficher les artefacts d'un autre vault.

## Critères d'acceptation

### ac1 · Les vaults configurés sont proposés

```gherkin
Étant donné deux vaults configurés, nommés « vault-a » et « vault-b »
Quand l'utilisateur ouvre l'application
Alors « vault-a » et « vault-b » sont proposés par leur nom
```

### ac2 · Le vault choisi s'ouvre

```gherkin
Étant donné « vault-a » qui contient un artefact « Relances » et « vault-b » qui contient un artefact « Export »
Quand l'utilisateur choisit « vault-b »
Alors la liste des artefacts montre « Export »
Et elle ne montre pas « Relances »
```

### ac3 · Un vault configuré introuvable

```gherkin
Étant donné un vault configuré « vault-c » qui est introuvable
Quand l'utilisateur choisit « vault-c »
Alors le système dit que « vault-c » ne s'ouvre pas
Et aucun artefact d'un autre vault n'est affiché
```

### ac4 · Un dossier qui n'est pas un vault

```gherkin
Étant donné un vault configuré « vault-d » dont le dossier existe mais ne contient pas de dossier `agf-method/`
Quand l'utilisateur choisit « vault-d »
Alors le système dit que « vault-d » n'est pas un vault
Et aucun artefact d'un autre vault n'est affiché
```

### ac5 · La lecture de la liste échoue ou dépasse le délai

```gherkin
Étant donné « vault-a », un vault lisible dont la lecture de la liste des artefacts échoue, ou dépasse 10 secondes `[hypothèse]`
Quand l'utilisateur choisit « vault-a »
Alors le système dit que la liste des artefacts de « vault-a » est indisponible
Et aucun artefact d'un autre vault n'est affiché
Et la page n'est pas vide
```

Le délai de 10 secondes est une `[hypothèse]` que le product owner confirme ; le comportement vaut pour tout écran construit par un script d'agf-method, et les requirements `req-020` et `req-021` le répètent pour les liens d'une page.

## Hors périmètre

- Configurer la liste des vaults, et la façon de désigner un vault : voir `cap-administration#q4`.
- Lister les artefacts du vault ouvert (voir `cap-consultation`).
- Se connecter à l'application : voir `cap-acces#q4`.
