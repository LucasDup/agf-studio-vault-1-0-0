---
id: sty-033
type: story
title: "Le fichier OpenAPI du back end porte le contrat repositories"
status: draft
template_version: 3
requirements: []
depends_on: []
role: builder
repositories: [agf-studio-back]
---

# sty-033 · Le fichier OpenAPI du back end porte le contrat repositories

## Description

Story de livraison sans requirement propre : elle ajoute au fichier OpenAPI du back end la route des repositories liés d'un vault, à partir du fichier de contrat de la feature, que les autres stories de la feature lisent `[hypothèse]` (rôle `builder` : le travail est un fichier de contrat, pas une mise en place d'infrastructure).

## Critères d'acceptation

1. **Le fichier OpenAPI décrit la route des repositories liés** (`sty-033#c1`)
   **Étant donné** le fichier de contrat `repositories` du dossier `contracts/` de la feature, évolution compatible
   **Quand** le fichier OpenAPI du back end est ouvert
   **Alors** il décrit la route de liste des repositories liés d'un vault avec le paramètre, la forme de la réponse et la forme de l'erreur du fichier de contrat
   **Et** la description du champ `role` suit le champ `kind` de l'artefact du repository sous `product-knowledge/architecture/repositories/` et dit qu'il vaut `null` sans artefact ou sans `kind`
   **Et** les routes déjà décrites sont inchangées
2. **Le fichier OpenAPI est valide** (`sty-033#c2`)
   **Étant donné** le fichier OpenAPI du back end
   **Quand** un outil de validation OpenAPI le lit
   **Alors** il le déclare valide

## Limites

- À ne pas modifier : le fichier de contrat de la feature, qui reste la source de la forme du contrat.

## Références

- adr-058 — le contrat d'une feature s'écrit d'abord dans son dossier
- contrat repositories (`repositories.yaml`) — liste des repositories liés d'un vault

## Questions ouvertes

## Décisions

- **d1** · 2026-10-22 · The title says what exists or works when the story is done, and the description is one sentence.
  - Raison : Revue de conception ftr-005#d8 : ligne vérifiée sur la story.
  - Décidé par : reviewer
- **d2** · 2026-10-22 · `requirements` is not empty, or the description says why the story is delivery-only (migration, flag, set-up).
  - Raison : Revue de conception ftr-005#d8 : ligne vérifiée sur la story.
  - Décidé par : reviewer
- **d3** · 2026-10-22 · Acceptance criteria are cited as `req-<nnn>#acN` (they resolve in the linked requirements, none is copied) or are story-only checks written in French Gherkin; at least one of the two exists.
  - Raison : Revue de conception ftr-005#d8 : ligne vérifiée sur la story.
  - Décidé par : reviewer
- **d4** · 2026-10-22 · The story is one slice that a single working session can plan and finish, and each criterion is checkable without having written the code.
  - Raison : Revue de conception ftr-005#d8 : ligne vérifiée sur la story.
  - Décidé par : reviewer
- **d6** · 2026-10-22 · Le clone d'agf-studio-back est présent sous repositories/ du vault et son fichier agf-studio-back:contracts/openapi.yaml décrit déjà listVaults, listArtifacts, getArtifact, getArtifactLinks, getArtifactHistory, getArtifactDiff et getVaultOverview, comme le dit la section Contrats de l'architecture : la story y ajoute la route des repositories liés [observé].
  - Raison : Lecture du clone le 2026-10-22 (dernier commit « Merge sty-015 ») : les sept operationId du fichier sont ceux que l'architecture liste, aucune route repositories n'y figure encore. La validité du fichier (c2) reste à prouver par l'outil de validation, que la story demande.
  - Décidé par : business analyst
- **d7** · 2026-10-22 · Verdict global : excellent. Revue de conception ftr-005#d22 : les constats de sty-033#d5 sont corrigés ; c1 vérifie que la description du champ role suit le champ kind et vaut null sans artefact ou sans kind, la Description est une phrase, le chemin est product-knowledge/architecture/repositories/, et le contrat repositories.yaml recopié lit bien le kind (ftr-005#d17). Aucun constat.
  - Raison : Revue de conception de la factory avant l'Accept, quatrième passe.
  - Remplace : sty-033#d5
  - Décidé par : reviewer
_1 décision remplacée, voir l'historique._
