---
id: req-024
type: requirement
title: Lister les modifications d'un artefact avec leur date et leur auteur
status: active
template_version: 1
kind: functional
provenance: null
slice: null
opportunities:
  - opp-016
features:
  - ftr-003
replaces: null
adrs: []
---

# req-024 · Lister les modifications d'un artefact avec leur date et leur auteur

## Requirement

Quand l'utilisateur ouvre l'historique d'un artefact, le système doit lister les modifications du fichier de cet artefact enregistrées dans l'historique git du vault, de la plus récente à la plus ancienne, avec la date et l'auteur de la modification.
Si le vault n'est pas un repository git, alors le système doit dire qu'aucun historique n'est disponible et afficher quand même l'artefact.

## Critères d'acceptation

### ac1 · Les modifications de l'artefact

```gherkin
Étant donné un artefact modifié trois fois, les 2026-10-01, 2026-10-08 et 2026-10-15, par les auteurs « auteur-a », « auteur-b » et « auteur-c »
Quand l'utilisateur ouvre l'historique de cet artefact
Alors la liste contient trois lignes, dans l'ordre 2026-10-15, 2026-10-08, 2026-10-01
Et chaque ligne montre la date de la modification et son auteur, dans l'ordre « auteur-c », « auteur-b », « auteur-a »
```

### ac2 · Une modification d'un autre fichier n'apparaît pas

```gherkin
Étant donné une modification qui touche un autre artefact du vault mais pas celui-ci
Quand l'utilisateur ouvre l'historique de cet artefact
Alors cette modification n'apparaît pas dans la liste
```

### ac3 · Un artefact sans modification enregistrée

```gherkin
Étant donné un artefact créé dans le vault mais jamais enregistré dans git
Quand l'utilisateur ouvre son historique
Alors le système dit qu'aucune modification n'est enregistrée pour cet artefact
```

### ac4 · Un vault qui n'est pas un repository git

```gherkin
Étant donné un vault qui n'est pas un repository git
Quand l'utilisateur ouvre l'historique d'un artefact
Alors le système dit qu'aucun historique n'est disponible
Et la page de l'artefact reste affichée
```

### ac5 · Un artefact dont le fichier a été renommé

```gherkin
Étant donné un artefact modifié le 2026-10-01 sous le nom de fichier « exemple-a.md », puis renommé « exemple-b.md » et modifié le 2026-10-08
Quand l'utilisateur ouvre l'historique de cet artefact
Alors la liste contient deux lignes, celle du 2026-10-08 et celle du 2026-10-01
```

## Hors périmètre

- Le diff de chaque modification (voir le requirement du diff en ligne de `cap-historique`).
- La façon de désigner l'auteur de la modification, nom enregistré par git ou rôle : voir `cap-historique#q2`.
- Source du comportement : `vault_git.py --help` ne liste que `status`, `save` et `init` `[observé]` ; aucune commande ne lit l'historique d'un fichier, voir `cap-historique#q1`.
- Le suivi d'un fichier renommé (ac5) suppose que la lecture de l'historique suive les renommages `[hypothèse]`.

## Décisions

- **d1** · 2026-10-21 · Passage au statut active confirmé : Si `replaces` est renseigné, le requirement remplacé devient `retired` dans le même changement. ; Si `provenance.verified` est false, le requirement reste signalé comme non vérifiée jusqu'à confirmation.
  - Raison : confirmé par coordinateur (délégation du product owner, 2026-10-21)
  - Décidé par : coordinateur (délégation du product owner, 2026-10-21)
