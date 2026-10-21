---
id: sty-027
type: story
title: "La conversation s'affiche à côté de l'artefact ou en page entière, avec l'artefact comme contexte de l'agent"
status: draft
template_version: 3
requirements: [req-029, req-048]
depends_on: [sty-020]
role: builder
repositories: [agf-studio-back, agf-studio-front]
---

# sty-027 · La conversation s'affiche à côté de l'artefact ou en page entière, avec l'artefact comme contexte de l'agent

## Description

Depuis la page d'un artefact, l'utilisateur ouvre la conversation en panneau à côté de l'artefact, la passe en page entière sans perdre ses messages, et l'agent prend l'artefact lu comme celui sur lequel agir, vers `req-029#ac1`, `req-048#ac2` et `req-048#ac3`.

## Critères d'acceptation

- `req-029#ac1`
- `req-048#ac2`
- `req-048#ac3`

1. **Le panneau ne masque pas l'artefact** (`sty-027#c1`)
   **Étant donné** la conversation ouverte en panneau à côté de la page d'un artefact
   **Quand** l'utilisateur lit l'artefact et écrit dans la conversation
   **Alors** la page de l'artefact reste lisible à côté du panneau

## Références

- `experience#sc10`
- `experience#sc4`
- adr-056 — le message affiche la voix prise par le super agent
- contrat conversations (`conversations.yaml`) — la conversation porte l'artefact de départ

## Questions ouvertes

- **q1** · 2026-10-21 · open · La page d'un artefact (sc4) est livrée par ftr-003 : cette story suppose qu'elle existe pour y poser le panneau. [hypothèse] : la page est livrée avant ; sinon le panneau s'ouvre en page entière seulement.
  - Posée par : exécution headless
  - Responsable : product owner d'agf-studio
  - Bloquante : non
