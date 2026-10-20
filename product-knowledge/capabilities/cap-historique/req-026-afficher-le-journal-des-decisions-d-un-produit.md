---
id: req-026
type: requirement
title: Afficher le journal des décisions d'un produit
status: proposed
template_version: 3
kind: functional
provenance: null
opportunities:
  - opp-017
features: []
replaces: null
adrs: []
---

# req-026 · Afficher le journal des décisions d'un produit

## Requirement

Quand l'utilisateur ouvre le journal des décisions d'un vault, le système doit lister les entrées de `product-delivery/history/`, de la plus récente à la plus ancienne, avec pour chacune sa date, son texte, le rôle qui l'a écrite et la décision qu'elle remplace quand il y en a une.
Si le vault n'a aucune entrée d'historique, alors le système doit dire que le journal est vide.

## Critères d'acceptation

### ac1 · Une décision remplacée

```gherkin
Étant donné un fichier d'historique qui contient la décision d2, datée du 2026-10-12, décidée par le rôle Architect, qui remplace d1
Quand l'utilisateur ouvre le journal des décisions
Alors une ligne montre la date 2026-10-12, le texte de d2 et le rôle Architect
Et cette ligne indique que d2 remplace d1
```

### ac2 · Du plus récent au plus ancien

```gherkin
Étant donné deux entrées d'historique, l'une datée du 2026-10-12 et l'autre du 2026-10-18
Quand l'utilisateur ouvre le journal des décisions
Alors l'entrée du 2026-10-18 est avant celle du 2026-10-12
```

### ac3 · Une question close

```gherkin
Étant donné un fichier d'historique qui contient une question q1 close, posée par le rôle PM le 2026-10-10
Quand l'utilisateur ouvre le journal des décisions
Alors une ligne montre la date 2026-10-10, le texte de q1, le rôle PM et l'état close de la question
```

### ac4 · Un journal vide

```gherkin
Étant donné un vault sans aucun fichier d'historique
Quand l'utilisateur ouvre le journal des décisions
Alors le système dit que le journal est vide
```

## Hors périmètre

- La chaîne de preuve et l'export forensique de BMAD-IHM : ils ne font plus partie du produit.
- Si la façon dont la méthode construit son historique se prête mal à cet affichage, un gap est ouvert dans l'inbox de l'umbrella, sans contournement dans le produit `[déclaré]` (cadrage d'agf-studio, décision 3).
- Source du comportement : l'historique partagé est un fichier `product-delivery/history/<nom>.md` par travail, écrit par les scripts, qui garde les décisions remplacées et les questions closes avec leur ligne d'origine `[document]` (`agf-method/conventions.md`, section « The shared history »).
