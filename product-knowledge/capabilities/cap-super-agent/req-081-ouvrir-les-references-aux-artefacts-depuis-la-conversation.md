---
id: req-081
type: requirement
title: Ouvrir les références aux artefacts depuis la conversation
status: active
template_version: 1
kind: functional
provenance: null
slice: null
opportunities: []
features: [ftr-011]
replaces: null
adrs: []
---

# req-081 · Ouvrir les références aux artefacts depuis la conversation

## Requirement

Quand un agent fournit une référence à un artefact du vault dans un message, le système doit la présenter comme un lien ouvrant l'artefact et, le cas échéant, sa section cible dans le panneau central.

## Critères d'acceptation

### ac1 · Suivre une référence

```gherkin
Étant donné un message de l'agent contenant une référence à une capability du vault
Quand l'utilisateur active cette référence
Alors la capability s'ouvre dans le panneau central
```

### ac2 · Suivre une référence à une question

```gherkin
Étant donné un message de l'agent contenant une référence à la question q1 d'une capability
Quand l'utilisateur active cette référence
Alors la capability s'ouvre à la question q1
```

### ac3 · Référence qui ne se résout plus

```gherkin
Étant donné un message contenant une référence à un artefact supprimé depuis ce message
Quand l'utilisateur active cette référence
Alors le panneau central indique l'artefact introuvable
```

## Sources

- Choix du 2026-10-29 : `experience#d21` [document].

## Hors périmètre

- Le format de référence produit par l'agent et sa résolution sont à préciser par l'architecture ; une simple occurrence textuelle n'est pas nécessairement une référence.

## Décisions

- **d1** · 2026-10-29 · Revue indépendante de mission 30, lentille analyste : verdict global bon. Structure correcte, comportement testable, critères décidables, périmètre borné et provenance honnête. La checklist du requirement est satisfaite ; statut proposed conservé.
  - Raison : [document] Trois critères observables distinguent artefact, question réelle et référence devenue introuvable ; le format et la source sont portés par adr-021 et sty-079, sans transformer toute mention en lien. Cette revue de spécification ne vérifie pas l'exécution des critères.
  - Décidé par : reviewer
- **d2** · 2026-11-01 · Passage au statut active confirmé : Si `replaces` est renseigné, le requirement remplacé devient `retired` dans le même changement. ; Si `provenance.verified` est false, le requirement reste signalé comme non vérifiée jusqu'à confirmation.
  - Raison : confirmé par coordinateur (sous mandat du product owner ; req-081 ne remplace rien et n'a pas de provenance)
  - Décidé par : coordinateur (sous mandat du product owner ; req-081 ne remplace rien et n'a pas de provenance)
