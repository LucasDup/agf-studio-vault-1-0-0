---
id: sty-038
type: story
title: "Un espace qui ne s'ouvre pas est nommé dans le message de l'application"
status: draft
template_version: 3
requirements: [req-028]
depends_on: [sty-037]
role: builder
repositories: [agf-studio-front]
---

# sty-038 · Un espace qui ne s'ouvre pas est nommé dans le message de l'application

## Description

Un product owner ou un business analyst lit quel espace ne s'ouvre pas et pourquoi, sans voir d'artefact d'un autre espace (`req-028`).

## Critères d'acceptation

- `req-028#ac3`
- `req-028#ac4`
- `req-028#ac5`

## Limites

- À ne pas modifier : l'aperçu de l'espace qui s'ouvre (`req-028#ac2`).

## Références

- adr-043 — le vault de l'URL est validé contre la configuration avant tout appel ; un espace introuvable répond `404`, un dossier qui n'est pas un vault `422`, une lecture en échec ou trop lente `503`
- contrat vaults (`vaults.yaml`) — erreurs de lecture d'un vault
- `sc-001#st3`, `sc-001#st4`

## Questions ouvertes

- **q1** · 2026-10-22 · open · Le délai de 10 secondes de la lecture de la liste des artefacts est une hypothèse de req-028 que le product owner doit confirmer (ftr-005, Hypothèses). [hypothèse] : 10 secondes.
  - Posée par : exécution headless
  - Responsable : product owner
  - Bloquante : non
