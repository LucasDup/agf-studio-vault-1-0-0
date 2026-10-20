---
id: sty-011
type: story
title: "Un vault qui ne s'ouvre pas, une liste indisponible et un artefact retiré sont dits sans page vide"
status: draft
template_version: 3
requirements: [req-028, req-016]
depends_on: [sty-007, sty-010]
role: builder
repositories: [bmad-ihm]
---

# sty-011 · Un vault qui ne s'ouvre pas, une liste indisponible et un artefact retiré sont dits sans page vide

## Description

Le product owner sait quel vault ne s'ouvre pas, pourquoi sa liste est indisponible ou que l'artefact choisi n'existe plus, sans voir les artefacts d'un autre vault ni une page vide, vers `req-028` et `req-016`.

## Critères d'acceptation

- `req-028#ac2`
- `req-028#ac3`
- `req-028#ac4`
- `req-028#ac5`
- `req-016#ac2`

1. **Les autres vaults restent proposés quand l'un ne s'ouvre pas** (`sty-011#c1`)
   **Étant donné** trois vaults configurés dont l'un est introuvable
   **Quand** l'utilisateur choisit le vault introuvable
   **Alors** le message nomme ce vault
   **Et** les deux autres vaults restent proposés au choix

## Limites

- À ne pas modifier : la liste d'un vault lisible, telle que la story de la liste la livre.
- À ne pas faire : montrer un chemin du disque, un code d'erreur ou une trace dans un message ; il nomme le vault et dit ce qui se passe.

## Références

- experience#sc1, experience#sc3, experience#sc4 — le choix du vault, la liste et la page d'un artefact
- experience#st3, experience#st7 — le vault qui ne s'ouvre pas et l'artefact introuvable
- design#cp8, design#cp11 — message d'état et sélecteur de vault
- contrat `artifact-list` (`artifact-list.yaml`) — erreurs `vault-not-found`, `not-a-vault` et `artifact-list-unavailable`
- contrat `artifact` (`artifact.yaml`) — erreur `artifact-not-found`
- adr-033 — limite de 10 secondes `[hypothèse]` et processus bornés pour chaque appel de script

## Questions ouvertes

- **q1** · 2026-10-20 · open · Que montre le choix du vault quand aucun vault n'est configuré ? Aucun requirement ne décrit cet écran ; l'experience propose la phrase « Aucun vault n'est configuré. » `[hypothèse]` (experience#st2, experience#q15).
  - Posée par : exécution headless
  - Responsable : business analyst
  - Bloquante : non
