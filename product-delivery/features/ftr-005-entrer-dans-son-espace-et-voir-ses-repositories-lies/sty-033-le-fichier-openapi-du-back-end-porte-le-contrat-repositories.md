---
id: sty-033
type: story
title: "Le fichier OpenAPI du back end porte le contrat repositories"
status: done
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

- adr-004 — le contrat d'une feature s'écrit d'abord dans son dossier
- contrat repositories (`repositories.yaml`) — liste des repositories liés d'un vault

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
_2 décisions remplacées, voir l'historique._

- **d8** · 2026-10-22 · Verdict global : excellent. Revue de conception ftr-005#d24 : story inchangée depuis sty-033#d7 ; c1 vérifie que la description du champ role suit le champ kind et vaut null sans artefact ou sans kind. Le retard de la description du champ remote du contrat sur ftr-005#d20 relève de agf-architecture (ftr-005#d24), pas de la story, qui recopie le contrat.
  - Raison : Revue de conception de la factory avant l'Accept, cinquième passe.
  - Remplace : sty-033#d7
  - Décidé par : reviewer
- **d9** · 2026-10-22 · Passage au statut ready confirmé pour les stories de ftr-005 : Le titre dit ce qui existe ou fonctionne une fois la story terminée, et la description tient en une phrase. ; Le champ `requirements` n'est pas vide, ou la description dit pourquoi la story ne concerne que la livraison (migration, drapeau, mise en place). ; Les critères d'acceptation sont cités sous la forme `req-<nnn>#acN` (ils se résolvent dans les requirements liés, aucun n'est copié) ou sont des vérifications propres à la story écrites en Gherkin français ; l'un des deux au moins existe. ; La story est une tranche qu'une seule session peut planifier et terminer, et chaque critère est vérifiable sans avoir écrit le code. ; Chaque hypothèse est tranchée avec l'utilisateur ou gardée comme une décision étiquetée `[hypothèse]`. ; La checklist est validée.
  - Raison : confirmé par reviewer
  - Décidé par : reviewer
- **d10** · 2026-10-22 · La cause de l'échec du stage contract est le fichier de contrat repositories.yaml de ftr-005, qui était un document OpenAPI complet pour une évolution compatible ; il est maintenant un fichier partiel (ftr-005#d27). Le code du builder était juste : on relance le build de la story sans le modifier.
  - Raison : Les deux échecs de la CI avaient la même empreinte contract (« le contrat généré diffère du contrat agréé »), parce que le script ci/contract prenait le fichier complet pour un nouveau contrat et remplaçait la base du back end. Le routes déjà décrites sont inchangées et la route repositories du back end est égale au fichier. Décision prise par le coordinateur par délégation du product owner.
  - Décidé par : coordinateur
- **d11** · 2026-10-22 · Revue du code : passed au tour 1 (run code-reviewer-13600244) : Validé, sans aucun retour. La route GET /api/v1/vaults/{vault}/repositories et le schéma LinkedRepository ajoutés au fichier OpenAPI 3.1 reprennent exactement le fichier de contrat de ftr-005, dont le schéma Problem partagé, et les routes déjà décrites restent inchangées. Les tests sty-033#c1 et c2 couvrent le paramètre, les réponses, le rôle nullable et la validité du fichier ; l'ancien test sty-007#c2 n'impose plus la liste exacte des routes, et c'est le nouveau test sty-033#c2 qui le fait maintenant.
  - Raison : Every cited criterion and every story-only check has been verified, or an accepted exception is recorded as a decision. | The story is never reshaped to a newer template once `done`.
  - Décidé par : reviewer
- **d12** · 2026-10-22 · Passage au statut done confirmé : Chaque critère cité et chaque vérification propre à la story a été vérifié, ou une exception acceptée est enregistrée dans une décision. ; La story n'est jamais remise au goût d'un template plus récent une fois `done`.
  - Raison : confirmé par reviewer
  - Décidé par : reviewer

## Questions ouvertes

## Trace

- 2026-10-22 · sandbox-product-20261022t210953z-ftr-005-build-sty-033/build-4 · agf-studio-back@984ae6018d0ea4d7c4cd1b6c2a70b0a2a794de61 · build passed, unit passed, contract failed, accessibility skipped, acceptance skipped
