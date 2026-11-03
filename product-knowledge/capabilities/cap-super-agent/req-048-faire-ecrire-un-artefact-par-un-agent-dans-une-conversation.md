---
id: req-048
type: requirement
title: Faire écrire un artefact par un agent dans une conversation
status: active
template_version: 4
kind: functional
provenance: null
slice: null
opportunities: []
features:
  - ftr-002
replaces: null
adrs:
  - adr-024
  - adr-007
---

# req-048 · Faire écrire un artefact par un agent dans une conversation

## Requirement

Quand un utilisateur demande dans une conversation de son espace qu'un artefact soit écrit, le système doit faire écrire cet artefact par l'agent de la méthode concerné, avec le skill d'agf-method qui couvre ce type d'artefact, la conversation étant affichée en panneau à côté de l'artefact ou en page entière.

## Critères d'acceptation

### ac1 · Un agent écrit l'artefact demandé

```gherkin
Étant donné un utilisateur dans une conversation de l'espace « ABC »
Quand il demande au super agent d'écrire un requirement « Exporter la liste » dans cap-consultation
Alors un agent de la méthode propose ce requirement, écrit par le skill agf-capability
Et le requirement proposé passe le contrôle de cohérence d'agf-method
```

### ac2 · Conversation à côté de l'artefact

```gherkin
Étant donné un utilisateur qui lit la page du requirement « Export » dans l'espace « ABC »
Quand il ouvre une conversation depuis cette page
Alors la conversation s'affiche en panneau à côté du requirement « Export »
Et l'agent prend « Export » comme l'artefact sur lequel agir
```

### ac3 · Conversation en page entière

```gherkin
Étant donné un utilisateur dans une conversation affichée en panneau dans l'espace « ABC »
Quand il passe la conversation en page entière
Alors la conversation occupe la page avec tous ses messages
```

## Hors périmètre

- La validation et la fusion des changements proposés (voir req-049).

## Décisions

- **d1** · 2026-11-01 · Passage au statut active confirmé : Si `replaces` est renseigné, le requirement remplacé devient `retired` dans le même changement. ; Si `provenance.verified` est false, le requirement reste signalé comme non vérifiée jusqu'à confirmation.
  - Raison : confirmé par analyst (mandat du product owner)
  - Décidé par : analyst (mandat du product owner)
