---
id: sty-030
type: story
title: "Les journaux d'agf-method d'une session sont conservés tels quels à la fin de la conversation"
status: draft
template_version: 3
requirements: [req-055]
depends_on: [sty-020, sty-024]
role: builder
repositories: [agf-studio-back]
---

# sty-030 · Les journaux d'agf-method d'une session sont conservés tels quels à la fin de la conversation

## Description

Les responsables de la méthode retrouvent les journaux qu'agf-method a écrits dans une session, après la destruction du conteneur, sans qu'ils entrent dans le vault, vers les trois critères de `req-055`.

## Critères d'acceptation

- `req-055#ac1`
- `req-055#ac2`
- `req-055#ac3` — la fusion de « OK » (sty-024) ne reprend aucun fichier de `agf-method/logs/`

1. **Les journaux sont copiés avant la destruction du conteneur** (`sty-030#c1`)
   **Étant donné** une conversation qui se termine avec des journaux dans son worktree
   **Quand** la fin de conversation détruit le conteneur de session
   **Alors** la copie des journaux est faite avant la destruction
   **Et** une copie en échec est signalée aux responsables sans empêcher la fin de la conversation

## Références

- adr-054 — les journaux sont copiés tels quels dans MongoDB
- adr-046 — le conteneur est détruit à la fin de la conversation
- ftr-002#q3 — ce qu'est la fin d'une conversation
