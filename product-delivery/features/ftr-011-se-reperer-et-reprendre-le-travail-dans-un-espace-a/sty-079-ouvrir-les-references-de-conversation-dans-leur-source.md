---
id: sty-079
type: story
title: "Ouvrir les références de conversation dans leur source"
status: draft
template_version: 4
requirements: [req-081]
depends_on: [sty-078]
role: builder
repositories: [agf-studio-back, agf-studio-front]
---

# sty-079 · Ouvrir les références de conversation dans leur source

## Description

Ouvrir dans la lecture commune les références validées, y compris un artefact créé dans le worktree de conversation.

## Critères d'acceptation

- `req-081#ac1` — Suivre une référence.
- `req-081#ac2` — Suivre une référence à une question.
- `req-081#ac3` — Référence qui ne se résout plus.

### c1 · Source visible

```gherkin
Étant donné un artefact créé dans la conversation absent de main
Quand son lien est ouvert
Alors la lecture réussit depuis le worktree et indique sa source sans changer le contexte
```

### c2 · Question réelle

```gherkin
Étant donné une question q1 portée par une entrée de liste et un lien vers elle
Quand le lien est ouvert
Alors la question est visible sans dépendre des seuls titres Markdown
```

## Limites

Les critères des requirements restent entiers. Cette story ne vaut ni acceptation de la feature ni preuve de ses autres tranches. Les décisions de navigation et de reprise déjà acceptées restent applicables.

## Références

- sc-010
- sc-017
- adr-077
- ftr-011 — conversations.yaml
