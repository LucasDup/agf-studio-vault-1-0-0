---
id: sty-012
type: story
title: "La page d'un artefact liste les artefacts qu'il cite et ceux qui le citent"
status: draft
template_version: 3
requirements: [req-020, req-021]
depends_on: [sty-007, sty-009]
role: builder
repositories: [bmad-ihm]
---

# sty-012 · La page d'un artefact liste les artefacts qu'il cite et ceux qui le citent

## Description

Le product owner lit sur la page d'un artefact ses liens sortants et entrants, chacun avec son ID, son titre et son statut, et sait quand une des deux listes est indisponible, vers `req-020` et `req-021`.

## Critères d'acceptation

- `req-020#ac1`
- `req-020#ac2`
- `req-020#ac3`
- `req-020#ac4`
- `req-021#ac1`
- `req-021#ac2`
- `req-021#ac3`
- `req-021#ac4`

## Limites

- À ne pas faire : traiter une citation `id#dN` du corps comme un lien ; seuls les champs de lien du frontmatter en sont (`adr-031`).
- À ne pas faire : écrire un lien entrant dans l'artefact visé ; les liens inverses ne sont jamais stockés.
- À ne pas modifier : le corps de la page, qui s'affiche même quand une liste de liens est indisponible.

## Références

- experience#sc5, experience#st8, experience#st9, experience#st10 — le panneau latéral, l'absence de lien sortant ou entrant et le lien vers un ID absent
- design#cp4, design#cp13 — panneau latéral et ligne de lien
- contrat `artifact-links` (`artifact-links.yaml`) — liens sortants et entrants d'un artefact
- adr-031 — les liens sont les champs de lien typés ; les liens entrants viennent de `links.py incoming`
- adr-018 — la lecture des liens sortants n'a pas de script : le back end la fait lui-même, à titre provisoire, et la nomme ainsi dans le code
- adr-033 — limite de 10 secondes `[hypothèse]` et processus bornés pour chaque appel de script

## Questions ouvertes

- **q1** · 2026-10-20 · open · Une ligne de la liste des liens sortants ou entrants ouvre-t-elle la page de l'artefact visé ? req-020 et req-021 listent l'ID, le titre et le statut sans dire que la ligne s'ouvre ; cette story les affiche sans les ouvrir `[hypothèse]` (ftr-005#q1, experience#q26).
  - Posée par : exécution headless
  - Responsable : UX Designer
  - Bloquante : non
