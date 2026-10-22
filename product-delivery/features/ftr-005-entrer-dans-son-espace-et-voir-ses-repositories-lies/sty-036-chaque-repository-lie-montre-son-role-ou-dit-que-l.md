---
id: sty-036
type: story
title: "Chaque repository lié montre son rôle ou dit que l'architecture ne le décrit pas"
status: draft
template_version: 3
requirements: [req-027]
depends_on: [sty-034]
role: builder
repositories: [agf-studio-back, agf-studio-front]
---

# sty-036 · Chaque repository lié montre son rôle ou dit que l'architecture ne le décrit pas

## Description

Un product owner ou un business analyst lit le rôle de chaque repository lié, tel que la section « Repositories » de l'architecture du vault le donne, ou lit que l'architecture ne le décrit pas (`req-027`).

## Critères d'acceptation

- `req-027#ac5`
- `req-027#ac6`

1. **Une architecture sans section « Repositories » ne casse pas la liste** (`sty-036#c1`)
   **Étant donné** un vault dont l'architecture n'a pas de section `## Repositories`, ou dont elle ne se lit pas
   **Quand** l'utilisateur ouvre l'affichage des repositories
   **Alors** chaque repository déclaré est listé sans rôle
   **Et** chaque ligne dit que l'architecture ne décrit pas ce repository

## Limites

- À ne pas modifier : le nom, le remote et la branche de chaque ligne.

## Références

- `ftr-005#d3` — la lecture du rôle dans la table « Repositories » de l'architecture est provisoire au sens d'`adr-018` (aucun script d'agf-method ne la renvoie) : elle est nommée telle dans le code et la lacune est remontée à agf-method
- `ftr-005#d4` — section absente ou illisible : `role` à `null`, aucun champ en plus
- adr-018 — le vault se lit par les scripts d'agf-method
- contrat repositories (`repositories.yaml`) — champ `role`, `null` quand l'architecture ne décrit pas le repository
- `sc-009`

## Questions ouvertes

- **q1** · 2026-10-22 · open · L écran sc-009 n a pas d état pour un repository que l architecture ne décrit pas (ni rôle, ni mention) : le builder devra choisir la mise en page et la phrase. [hypothèse] : une mention sur la ligne, à la place du rôle, dans l élément du rôle.
  - Posée par : exécution headless
  - Responsable : UX designer
  - Bloquante : non
