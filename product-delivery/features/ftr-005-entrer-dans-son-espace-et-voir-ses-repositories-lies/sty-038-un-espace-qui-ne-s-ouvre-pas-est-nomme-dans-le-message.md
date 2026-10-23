---
id: sty-038
type: story
title: "Un espace qui ne s'ouvre pas est nommé dans le message de l'application"
status: blocked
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

- **q2** · 2026-10-23 · open · the cap of 2 quick fixes is reached
  - Posée par : exécution headless
  - Responsable : pilote métier
  - Bloquante : oui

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
- **d5** · 2026-10-22 · Le délai de lecture de la liste des artefacts, au-delà duquel l'espace est dit ne pas s'ouvrir (req-028#ac5), est de 10 secondes, le chiffre de req-028 et d'adr-043 [hypothèse].
  - Raison : Le chiffre est une hypothèse de req-028#ac5, répétée par req-020#ac4, req-021#ac4 et adr-043 ; aucune source ne le confirme ni ne propose une autre valeur, et la question propose elle-même 10 secondes. Posée par délégation du coordinateur : le product owner ne l'a pas confirmée. Ce qui renverserait : une valeur du product owner, qui remplace cette décision et change req-028#ac5 par agf-capability.
  - À revoir le : 2026-11-20
  - Décidé par : coordinateur (délégation du product owner, 2026-10-22)
- **d7** · 2026-10-22 · Verdict global : excellent. Revue de conception ftr-005#d24 : story inchangée depuis sty-038#d6 ; req-028#ac3 à ac5 sont cités une fois avec les réponses 404, 422 et 503 d'adr-043 et l'état sc-001#st3, le délai de 10 secondes reste en [hypothèse] (sty-038#d5). Faible : la référence sc-001#st4 renvoie à un état « non décrit » qui ne porte sur aucun des trois critères (correction : la retirer).
  - Raison : Revue de conception de la factory avant l'Accept, cinquième passe.
  - Remplace : sty-038#d6
  - Décidé par : reviewer
_1 décision remplacée, voir l'historique._

- **d8** · 2026-10-22 · Passage au statut ready confirmé pour les stories de ftr-005 : Le titre dit ce qui existe ou fonctionne une fois la story terminée, et la description tient en une phrase. ; Le champ `requirements` n'est pas vide, ou la description dit pourquoi la story ne concerne que la livraison (migration, drapeau, mise en place). ; Les critères d'acceptation sont cités sous la forme `req-<nnn>#acN` (ils se résolvent dans les requirements liés, aucun n'est copié) ou sont des vérifications propres à la story écrites en Gherkin français ; l'un des deux au moins existe. ; La story est une tranche qu'une seule session peut planifier et terminer, et chaque critère est vérifiable sans avoir écrit le code. ; Chaque hypothèse est tranchée avec l'utilisateur ou gardée comme une décision étiquetée `[hypothèse]`. ; La checklist est validée.
  - Raison : confirmé par reviewer
  - Décidé par : reviewer

## Trace

- 2026-10-23 · sandbox-product-20261023t064336z-ftr-005-build-sty-038/build-10 · agf-studio-acceptance@7d94c850fbcedcb810430e4b0c70d044efd79442, agf-studio-front@d3ccd0e2c227405a46f9cc6ce12611550dfadcfb · build passed, unit passed, contract skipped, accessibility passed, acceptance failed
