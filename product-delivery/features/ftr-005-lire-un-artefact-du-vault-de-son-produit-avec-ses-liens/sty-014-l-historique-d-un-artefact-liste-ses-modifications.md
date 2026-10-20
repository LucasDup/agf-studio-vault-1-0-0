---
id: sty-014
type: story
title: "L'historique d'un artefact liste ses modifications avec leur date et leur auteur"
status: draft
template_version: 3
requirements: [req-024]
depends_on: [sty-007, sty-009]
role: builder
repositories: [bmad-ihm]
---

# sty-014 · L'historique d'un artefact liste ses modifications avec leur date et leur auteur

## Description

Le product owner ouvre depuis la page d'un artefact la liste de ses modifications, de la plus récente à la plus ancienne, tirée de l'historique git du vault, vers `req-024`.

## Critères d'acceptation

- `req-024#ac1`
- `req-024#ac2`
- `req-024#ac3`
- `req-024#ac4`
- `req-024#ac5`

1. **La lecture de l'historique ne change rien dans le vault** (`sty-014#c1`)
   **Étant donné** un vault qui est un repository git, dont l'état est relevé
   **Quand** l'utilisateur ouvre l'historique d'un artefact
   **Alors** l'état du vault est le même qu'avant : aucun fichier, commit ni référence n'est écrit

## Limites

- À ne pas modifier : la page de l'artefact, qui s'affiche avec ou sans historique.
- À ne pas faire : écrire dans git ; la lecture est en lecture seule (`adr-030`).
- À ne pas faire : montrer le diff de chaque modification ; il appartient à une autre feature.

## Références

- experience#sc6, experience#st12, experience#st23 — l'historique d'un artefact, l'artefact sans modification et le vault qui n'est pas un repository git
- design#cp7 — frise des modifications
- contrat `artifact-history` (`artifact-history.yaml`) — modifications d'un artefact
- adr-019 — l'historique se lit par JGit, sans écrire, en suivant les renommages ; l'auteur et la date sont ceux de git
- adr-018 — l'historique git n'a pas de script : le back end le lit lui-même, à titre provisoire, et le nomme ainsi dans le code
- adr-030 — le produit n'écrit jamais dans un repository

## Questions ouvertes

- **q1** · 2026-10-20 · open · JGit 6.10.0 suit-il le renommage d'un fichier pour req-024#ac5 ? adr-019 l'annonce sans l'avoir vérifié : FollowFilter est documenté jusqu'à JGit 6.0, pas pour 6.10 `[hypothèse]`. La story le vérifie en premier ; s'il échoue, le critère req-024#ac5 ne peut pas passer et la feature le reprend.
  - Posée par : exécution headless
  - Responsable : Architect
  - Bloquante : non
- **q2** · 2026-10-20 · open · Que montre l'historique d'un artefact dont le fichier a des changements non enregistrés, ou d'un vault cloné en profondeur limitée, et comment s'écrit le nom de l'auteur ? Les deux sont ouverts : ftr-005#q5 pour l'historique tronqué ou en retard, architecture#q15 pour l'auteur ; la story montre le nom que git enregistre `[hypothèse]`.
  - Posée par : exécution headless
  - Responsable : business analyst
  - Bloquante : non
- **q3** · 2026-10-20 · open · Comment se lit l'historique d'un artefact très long, ou qui contient un commit de fusion ? Le contrat artifact-history laisse la pagination « à préciser » et req-024 ne le dit pas ; la revue de ftr-005 l'a relevé sans le traiter (ftr-005#d1) `[hypothèse]`.
  - Posée par : exécution headless
  - Responsable : business analyst
  - Bloquante : non
