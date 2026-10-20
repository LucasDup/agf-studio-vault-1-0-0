---
id: req-024
type: requirement
title: Lister les modifications d'un artefact avec leur date et leur auteur
status: proposed
template_version: 3
kind: functional
provenance: null
opportunities:
  - opp-016
features: []
replaces: null
adrs: []
---

# req-024 · Lister les modifications d'un artefact avec leur date et leur auteur

## Requirement

Quand l'utilisateur ouvre l'historique d'un artefact, le système doit lister les modifications du fichier de cet artefact enregistrées dans l'historique git du vault, de la plus récente à la plus ancienne, avec la date et l'auteur de chacune.

## Critères d'acceptation

### ac1 · Les modifications de l'artefact

```gherkin
Étant donné un artefact modifié par trois commits, datés du 2026-10-01, du 2026-10-08 et du 2026-10-15, d'auteurs différents
Quand l'utilisateur ouvre l'historique de cet artefact
Alors la liste contient trois lignes, dans l'ordre 2026-10-15, 2026-10-08, 2026-10-01
Et chaque ligne montre la date et l'auteur du commit correspondant
```

### ac2 · Une modification d'un autre fichier n'apparaît pas

```gherkin
Étant donné un commit qui modifie un autre artefact du vault mais pas celui-ci
Quand l'utilisateur ouvre l'historique de cet artefact
Alors ce commit n'apparaît pas dans la liste
```

### ac3 · Un artefact sans modification enregistrée

```gherkin
Étant donné un artefact créé dans le vault mais jamais enregistré dans git
Quand l'utilisateur ouvre son historique
Alors le système dit qu'aucune modification n'est enregistrée pour cet artefact
```

## Hors périmètre

- Le diff de chaque modification (voir le requirement du diff en ligne de `cap-historique`).
- La façon de désigner l'auteur, nom du commit ou rôle (voir `cap-historique#q2`).
- Source du comportement : `vault_git.py --help` ne liste que `status`, `save` et `init` `[observé]` ; aucune commande ne lit l'historique d'un fichier, voir `cap-historique#q1`.
