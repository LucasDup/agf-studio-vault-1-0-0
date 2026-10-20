---
id: sty-010
type: story
title: "La liste des artefacts du vault ouvert se lit par type puis par titre et ouvre la page de chaque artefact"
status: draft
template_version: 3
requirements: [req-015, req-016, req-019]
depends_on: [sty-007, sty-009]
role: builder
repositories: [bmad-ihm]
---

# sty-010 · La liste des artefacts du vault ouvert se lit par type puis par titre et ouvre la page de chaque artefact

## Description

Le product owner voit, dans le vault qu'il a ouvert, la liste de ses artefacts classés par type puis par titre, documents vivants compris, et ouvre la page de l'un d'eux d'un geste, vers `req-015`, `req-016` et `req-019`.

## Critères d'acceptation

- `req-015#ac1`
- `req-015#ac2`
- `req-015#ac3`
- `req-015#ac4`
- `req-019#ac1`
- `req-016#ac1`
- `req-016#ac3`

1. **Seuls les artefacts du vault sont listés** (`sty-010#c1`)
   **Étant donné** un vault dont les dossiers `inbox/` et `product-delivery/history/` contiennent des fichiers markdown qui ne sont pas des artefacts
   **Quand** l'utilisateur ouvre ce vault
   **Alors** la liste ne montre aucun de ces fichiers
   **Et** elle montre chaque artefact de `product-knowledge/` et de `product-delivery/`

## Limites

- À ne pas modifier : le contenu de la page d'un artefact ; cette story ne fait qu'y mener depuis la liste.
- À ne pas faire : garder la liste entre deux ouvertures du vault ; elle se relit à chaque ouverture (`adr-027`).

## Références

- experience#sc3, experience#st5 — la liste des artefacts et le vault sans artefact
- design#cp3, design#cp16 — ligne d'artefact et chemin du fichier source
- contrat `artifact-list` (`artifact-list.yaml`) — liste des artefacts d'un vault
- adr-018 — la liste de tous les artefacts n'a pas de script : le back end la lit lui-même, à titre provisoire, et la nomme ainsi dans le code
- adr-035 — le type de chaque ligne, son statut et sa famille viennent de la méthode
- adr-027 — chaque ouverture revérifie le vault

## Questions ouvertes

- **q1** · 2026-10-20 · open · Que montre la ligne d'un artefact dont le frontmatter est illisible, et comment le product owner distingue-t-il deux artefacts de même titre ? req-015 et req-016#ac2 ne le disent pas, et la revue de ftr-005 l'a relevé sans le traiter (ftr-005#d1) `[hypothèse]`.
  - Posée par : exécution headless
  - Responsable : business analyst
  - Bloquante : non
- **q2** · 2026-10-20 · open · Dans quel ordre se rangent les types au-delà de « une feature avant un requirement » (req-015#ac1) ? Le contrat artifact-list laisse cet ordre « à préciser » (ftr-005#d1) `[hypothèse]`.
  - Posée par : exécution headless
  - Responsable : UX Designer
  - Bloquante : non
