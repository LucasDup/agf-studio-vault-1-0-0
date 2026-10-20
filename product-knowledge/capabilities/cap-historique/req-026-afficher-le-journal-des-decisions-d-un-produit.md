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

Quand l'utilisateur ouvre le journal des décisions d'un vault, le système doit lister les décisions et les questions encore dans les artefacts et celles de `product-delivery/history/`, de la plus récente à la plus ancienne, avec pour chacune l'artefact dont elle vient, sa date, son texte, le rôle qui l'a écrite, son état de question ou sa raison d'historique, et la décision qu'elle remplace quand il y en a une.
Si le vault n'a aucune entrée, alors le système doit dire que le journal est vide.

## Critères d'acceptation

### ac1 · Une décision remplacée

```gherkin
Étant donné un fichier d'historique de l'artefact « prd » qui contient la décision d2, datée du 2026-10-12, décidée par le rôle Architect, qui remplace d1, avec la raison replaced
Quand l'utilisateur ouvre le journal des décisions
Alors une ligne montre l'artefact « prd », la date 2026-10-12, le texte de d2, le rôle Architect et la raison replaced
Et cette ligne indique que d2 remplace d1
```

### ac2 · Du plus récent au plus ancien

```gherkin
Étant donné deux entrées, l'une datée du 2026-10-12 et l'autre du 2026-10-18
Quand l'utilisateur ouvre le journal des décisions
Alors l'entrée du 2026-10-18 est avant celle du 2026-10-12
```

### ac3 · Une question qui a reçu une réponse

```gherkin
Étant donné un fichier d'historique qui contient une question q1 à l'état answered, posée par le rôle PM le 2026-10-10
Quand l'utilisateur ouvre le journal des décisions
Alors une ligne montre la date 2026-10-10, le texte de q1, le rôle PM et l'état answered
```

### ac4 · Un journal vide

```gherkin
Étant donné un vault sans aucune décision ni question, ni dans ses artefacts ni dans un fichier d'historique
Quand l'utilisateur ouvre le journal des décisions
Alors le système dit que le journal est vide
```

### ac5 · Une entrée encore dans son artefact

```gherkin
Étant donné un artefact « exemple » qui porte encore la décision d1, datée du 2026-10-14, décidée par le rôle PM
Quand l'utilisateur ouvre le journal des décisions
Alors une ligne montre l'artefact « exemple », la date 2026-10-14, le texte de d1 et le rôle PM
```

### ac6 · Une question abandonnée ou déplacée

```gherkin
Étant donné un fichier d'historique qui contient une question q2 à l'état dropped et une question q3 à l'état moved
Quand l'utilisateur ouvre le journal des décisions
Alors la ligne de q2 montre l'état dropped
Et la ligne de q3 montre l'état moved
```

## Hors périmètre

- La chaîne de preuve et l'export forensique de BMAD-IHM : ils ne font plus partie du produit.
- Si la façon dont la méthode construit son historique se prête mal à cet affichage, un gap est ouvert dans l'inbox de l'umbrella, sans contournement dans le produit `[déclaré]` (cadrage d'agf-studio, décision 3).
- Les états et les raisons sont ceux de la méthode : une question est `open`, `answered`, `dropped` ou `moved`, et une entrée d'historique a pour raison `replaced`, `corrected` ou `kept` `[document]` (`agf-method/glossary.md`, Statuts).
- Source du comportement : l'historique partagé est un fichier `product-delivery/history/<nom>.md` par travail, écrit par les scripts, qui garde les décisions remplacées et les questions closes avec leur ligne d'origine `[document]` (`agf-method/conventions.md`, section « The shared history ») ; `links.py resolve <id>#<entrée>` donne le chemin, le type, le titre et le statut d'un artefact et la ligne d'une entrée, y compris pour une entrée qui a quitté l'artefact `[observé]` (`links.py --help`).
