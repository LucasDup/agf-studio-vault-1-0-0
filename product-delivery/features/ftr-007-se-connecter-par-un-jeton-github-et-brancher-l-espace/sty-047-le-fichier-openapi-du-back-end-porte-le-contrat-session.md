---
id: sty-047
type: story
title: "Le fichier OpenAPI du back end porte le contrat session"
status: draft
template_version: 4
requirements: []
depends_on: []
role: builder
repositories: [agf-studio-back]
---

# sty-047 · Le fichier OpenAPI du back end porte le contrat session

## Description

Story de livraison sans requirement propre : elle ajoute au fichier OpenAPI du back end les routes de la connexion par jeton GitHub, à partir du fichier de contrat de la feature, que les stories de connexion lisent `[hypothèse]`.

## Critères d'acceptation

1. **Le fichier OpenAPI décrit les routes de la session** (`sty-047#c1`)
   **Étant donné** le fichier de contrat `session` du dossier `contracts/` de la feature, évolution compatible
   **Quand** le fichier OpenAPI du back end est ouvert
   **Alors** il décrit la création, la lecture et la suppression de la session, avec les corps, les codes de réponse et la forme de l'erreur du fichier de contrat
   **Et** les routes déjà décrites sont inchangées
2. **Le fichier OpenAPI est valide** (`sty-047#c2`)
   **Étant donné** le fichier OpenAPI du back end
   **Quand** un outil de validation OpenAPI le lit
   **Alors** il le déclare valide

## Limites

- À ne pas modifier : le fichier de contrat de la feature, qui reste la source de la forme du contrat.
- À ne pas modifier : les routes de lecture des artefacts décrites par ftr-003.

## Références

- adr-058 — le contrat d'une feature s'écrit d'abord dans son dossier
- adr-064 — la connexion par un jeton GitHub collé
- contrat session (`session.yaml`) — création, lecture et suppression de la session
- `agf-studio-back:contracts/openapi.yaml` — le fichier à compléter

## Décisions

- **d1** · 2026-10-22 · Verdict global : bon — story de contrat claire, critères vérifiables (OpenAPI conforme à session.yaml, valide, routes existantes inchangées) ; la question sty-047#q1 (clone absent) reste ouverte, non bloquante.
  - Raison : Revue de conception du reviewer de ftr-007, contrat session relu.
  - Décidé par : reviewer

## Questions ouvertes

- **q1** · 2026-10-22 · open · Le clone local de agf-studio-back est absent du vault : son état et le contenu actuel de contracts/openapi.yaml sont-ils bien ceux que décrit l'architecture ? [hypothèse] : oui, la story ajoute les routes au fichier existant.
  - Posée par : exécution headless
  - Responsable : business analyst
  - Bloquante : non
