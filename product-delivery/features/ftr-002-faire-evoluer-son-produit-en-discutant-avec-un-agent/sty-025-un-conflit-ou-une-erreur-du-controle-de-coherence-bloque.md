---
id: sty-025
type: story
title: "Un conflit ou une erreur du contrôle de cohérence bloque la fusion et la conversation dit pourquoi"
status: draft
template_version: 3
requirements: [req-050]
depends_on: [sty-024]
role: builder
repositories: [agf-studio-back, agf-studio-front]
---

# sty-025 · Un conflit ou une erreur du contrôle de cohérence bloque la fusion et la conversation dit pourquoi

## Description

Quand « OK » ne peut pas aboutir, le participant lit la cause dans la conversation et rien n'est fusionné, vers les trois critères de `req-050`.

## Critères d'acceptation

- `req-050#ac1`
- `req-050#ac2`
- `req-050#ac3`

1. **L'agent tente de résoudre le conflit avant de bloquer** (`sty-025#c1`)
   **Étant donné** une conversation en conflit avec la branche principale du vault
   **Quand** un participant clique « OK »
   **Alors** l'agent tente de résoudre le conflit dans le worktree de la conversation
   **Et** le blocage n'est dit qu'après cet essai
2. **Une conversation bloquée reste ouverte et corrigeable** (`sty-025#c2`)
   **Étant donné** une fusion bloquée par un identifiant en double
   **Quand** le participant demande à l'agent de corriger l'identifiant
   **Alors** les changements corrigés sont proposés de nouveau et un nouveau « OK » est possible

## Limites

- À ne pas modifier : la branche principale du vault, qui reste telle qu'elle était après un blocage.

## Références

- adr-049 — un identifiant en double ou une erreur du contrôle bloque la fusion
- adr-048 — la fusion se fait dans le clone de l'espace
- contrat conversation-review (`conversations.yaml`) — la réponse de « OK » dit ce qui bloque
- `experience#sc14`
- ftr-002#q1 — nouveau « OK » après une résolution de conflit par l'agent
- architecture#q27 — résolution d'un conflit sans casser le frontmatter
