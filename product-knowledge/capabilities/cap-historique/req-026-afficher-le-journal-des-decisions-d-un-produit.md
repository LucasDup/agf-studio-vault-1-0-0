---
id: req-026
type: requirement
title: Afficher le journal des décisions d'un produit
status: active
template_version: 1
kind: functional
provenance: null
slice: null
opportunities:
  - opp-017
features:
  - ftr-006
replaces: null
adrs: []
---

# req-026 · Afficher le journal des décisions d'un produit

## Requirement

Quand l'utilisateur ouvre le journal des décisions d'un vault, le système doit lister les décisions et les questions encore dans les artefacts et celles de `product-delivery/history/`, de la plus récente à la plus ancienne, avec pour chacune l'artefact dont elle vient, sa date, son texte, le rôle qui l'a écrite, son état de question ou sa raison d'historique, et la décision qu'elle remplace quand il y en a une.
Si le vault n'a aucune entrée, alors le système doit dire que le journal est vide.
Si la lecture du journal échoue, alors le système doit dire que le journal est indisponible, jamais qu'il est vide.

## Critères d'acceptation

### ac1 · Une décision remplacée

```gherkin
Étant donné un fichier d'historique de l'artefact « prd » qui contient la décision d2, datée du 2026-10-12, décidée par le rôle Architect, qui remplace d1, avec la raison replaced
Quand l'utilisateur ouvre le journal des décisions
Alors une ligne montre l'artefact « prd », la date 12/10/2026, le texte de d2, le rôle Architect et la raison replaced
Et cette ligne indique que d2 remplace d1
```

### ac2 · Du plus récent au plus ancien

```gherkin
Étant donné deux entrées, l'une datée du 2026-10-12 et l'autre du 2026-10-18
Quand l'utilisateur ouvre le journal des décisions
Alors l'entrée datée 18/10/2026 est affichée avant celle datée 12/10/2026
```

### ac3 · Une question qui a reçu une réponse

```gherkin
Étant donné un fichier d'historique qui contient une question q1 à l'état answered, posée par le rôle PM le 2026-10-10
Quand l'utilisateur ouvre le journal des décisions
Alors une ligne montre la date 10/10/2026, le texte de q1, le rôle PM et l'état answered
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
Alors une ligne montre l'artefact « exemple », la date 14/10/2026, le texte de d1 et le rôle PM
```

### ac6 · Une question abandonnée ou déplacée

```gherkin
Étant donné un fichier d'historique qui contient une question q2 à l'état dropped et une question q3 à l'état moved
Quand l'utilisateur ouvre le journal des décisions
Alors la ligne de q2 montre l'état dropped
Et la ligne de q3 montre l'état moved
```

### ac7 · Aller à l'artefact d'origine

```gherkin
Étant donné une entrée du journal qui vient de l'artefact « prd »
Quand l'utilisateur choisit l'artefact d'origine de cette entrée
Alors la page de l'artefact « prd » s'affiche
```

### ac8 · Un journal indisponible

```gherkin
Étant donné un vault dont la lecture du journal échoue ou dépasse le délai
Quand l'utilisateur ouvre le journal des décisions
Alors le système dit que le journal est indisponible
Mais il ne dit pas que le journal est vide
```

### ac9 · Une question déplacée montre sa destination

```gherkin
Étant donné une question q3 de l'artefact « prd » déplacée vers ftr-004, où elle est devenue q2
Quand l'utilisateur ouvre le journal des décisions
Alors la ligne de prd q3 montre l'état moved et l'artefact de destination ftr-004
Et la question q2 de ftr-004 a sa propre ligne
```

### ac10 · Une entrée sans date ou sans rôle

```gherkin
Étant donné une entrée dont la date ou le rôle manque ou ne se lit pas
Quand l'utilisateur ouvre le journal des décisions
Alors l'entrée s'affiche avec le rôle « inconnu » quand son rôle manque ou ne se lit pas, et la date « inconnue » quand sa date manque ou ne se lit pas, après toutes les entrées datées
Et les autres entrées s'affichent normalement
```

### ac11 · Une entrée dont l'artefact d'origine n'existe plus

```gherkin
Étant donné une entrée d'historique dont l'artefact d'origine « ftr-901 » n'existe plus dans le vault
Quand l'utilisateur ouvre le journal des décisions
Alors la ligne montre la clé « ftr-901 » marquée introuvable
Mais elle ne mène à aucune page
```

### ac12 · Deux entrées de même ID dans un même artefact

```gherkin
Étant donné la décision d17 de l'artefact « prd », corrigée puis remplacée, avec une ligne d'historique « corrected » et une ligne « replaced »
Quand l'utilisateur ouvre le journal des décisions
Alors chaque ligne de prd d17 montre sa raison d'historique
```

## Hors périmètre

- La chaîne de preuve et l'export forensique de BMAD-IHM : ils ne font plus partie du produit.
- Si la façon dont la méthode construit son historique se prête mal à cet affichage, un gap est ouvert dans l'inbox de l'umbrella, sans contournement dans le produit `[déclaré]` (cadrage d'agf-studio, décision 3).
- Les états et les raisons sont ceux de la méthode : une question est `open`, `answered`, `dropped` ou `moved`, et une entrée d'historique a pour raison `replaced`, `corrected` ou `kept` `[document]` (`agf-method/glossary.md`, Statuts).
- Source du comportement : l'historique partagé est un fichier `product-delivery/history/<nom>.md` par travail, écrit par les scripts, qui garde les décisions remplacées et les questions closes avec leur ligne d'origine `[document]` (`agf-method/conventions.md`, section « The shared history ») ; `links.py resolve <id>#<entrée>` donne le chemin, le type, le titre et le statut d'un artefact et la ligne d'une entrée, y compris pour une entrée qui a quitté l'artefact `[observé]` (`links.py --help`).

## Décisions

- **d1** · 2026-10-23 · Revue du code : passed au tour 2 (run code-reviewer-d6c57a6c) : Réussite, tour 2. F1 est corrigé : sur les captures, les liens du journal et de la navigation du vault sont maintenant en navy. F2 n'est pas corrigé et reste minor (repli inutile dans state()). Le delta n'apporte aucun nouveau retour.
  - Raison : If `replaces` is set, the replaced requirement becomes `retired` in the same change. | If `provenance.verified` is false, the requirement stays flagged as unverified until confirmed.
  - Décidé par : reviewer
- **d2** · 2026-10-23 · Passage au statut active confirmé : Si `replaces` est renseigné, le requirement remplacé devient `retired` dans le même changement. ; Si `provenance.verified` est false, le requirement reste signalé comme non vérifiée jusqu'à confirmation.
  - Raison : confirmé par reviewer
  - Décidé par : reviewer
