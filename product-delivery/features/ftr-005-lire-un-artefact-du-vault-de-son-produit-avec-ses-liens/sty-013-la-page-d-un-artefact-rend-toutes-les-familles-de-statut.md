---
id: sty-013
type: story
title: "La page d'un artefact rend toutes les familles de statut, un frontmatter illisible, les tableaux et les blocs de code"
status: draft
template_version: 3
requirements: [req-017, req-018]
depends_on: [sty-007, sty-012]
role: builder
repositories: [bmad-ihm]
---

# sty-013 · La page d'un artefact rend toutes les familles de statut, un frontmatter illisible, les tableaux et les blocs de code

## Description

Le product owner lit une page dont la pastille suit la même couleur pour tous les types, dont les tableaux et les blocs de code sont mis en forme et dont le frontmatter illisible est dit sans cacher le corps, vers `req-017` et `req-018`.

## Critères d'acceptation

- `req-017#ac2` — les ID des champs de lien se lisent une seule fois, dans la liste des liens sortants
- `req-017#ac3`
- `req-017#ac4`
- `req-017#ac5`
- `req-017#ac6`
- `req-018#ac2`
- `req-018#ac3`

## Limites

- À ne pas modifier : le corps assaini et les titres, listes et textes en gras de la page, tels que la tranche la plus mince les livre.
- À ne pas faire : écrire les couleurs des statuts en dur dans le front ; le back end envoie la famille de chaque statut, ou aucune famille pour un statut inconnu (`adr-035`).
- À ne pas faire : porter un statut par la seule couleur ; le mot du statut s'écrit toujours dans la pastille.

## Références

- experience#sc4, experience#st21, experience#st22 — la page d'un artefact, les propriétés illisibles et le statut sans couleur
- design#cp1, design#cp2, design#cp9 — pastille de statut, tag de frontmatter et rendu du markdown
- contrat `artifact` (`artifact.yaml`) — famille de la pastille, état de lisibilité du frontmatter et corps en markdown
- adr-035 — la famille est calculée par le back end d'après la table du design, un statut hors de la table est envoyé sans famille
- adr-025 — les composants visibles suivent les classes du design system

## Questions ouvertes

- **q1** · 2026-10-20 · open · Quelles valeurs de famille de statut et quelles couleurs le front rend-il ? La table des six familles du design est une [hypothèse] qui s'écarte d'une règle du design system (design#q10), et le contrat artifact laisse les valeurs de famille « à préciser » `[hypothèse]`.
  - Posée par : exécution headless
  - Responsable : UX Designer
  - Bloquante : non
