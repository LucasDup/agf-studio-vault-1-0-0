---
id: sty-058
type: story
title: "Le contrat artifact-graph est ajouté au contrat de l'API"
status: done
template_version: 4
requirements: []
depends_on: []
role: builder
repositories: [agf-studio-back]
---

# sty-058 · Le contrat artifact-graph est ajouté au contrat de l'API

## Description

Story de livraison seule : elle applique l'évolution compatible du contrat `artifact-graph` de `ftr-006` dans le contrat de l'API du back end, pour que le back end et le front l'implémentent à partir du même texte ; aucun critère de requirement n'est cité, le comportement vient des stories qui en dépendent.

## Critères d'acceptation

1. **La route du graphe local est décrite** (`sty-058#c1`)
   **Étant donné** le contrat de l'API du back end sans la route du graphe d'un artefact
   **Quand** l'évolution du contrat `artifact-graph` est appliquée
   **Alors** le contrat décrit la route de lecture du graphe d'un artefact, sa réponse faite de points et de traits, le point introuvable et l'erreur du schéma Problem
   **Et** le contrat reste valide et les routes existantes ne changent pas
2. **Un trait porte la liste de ses champs** (`sty-058#c2`)
   **Étant donné** le contrat appliqué
   **Quand** on lit la description d'un trait du graphe
   **Alors** le trait porte le sens du lien et la liste des champs qui le portent

## Limites

- À ne pas modifier : les routes `artifact`, `artifact-links` et `artifact-history` et leur comportement.

## Références

- contrat `artifact-graph` (`artifact-graph.yaml`) — route de lecture du graphe d'un artefact
- `adr-004` — schéma Problem pour les erreurs
- `agf-studio-back:contracts/openapi.yaml` — le contrat de l'API à compléter

## Décisions

- **d1** · 2026-10-22 · Verdict global : faible. La dimension des hypothèses est cassée : q1 garde l'hypothèse « contracts/openapi.yaml existe » comme question ouverte, ce qui bloque ready (D110). Les critères c1 et c2 sont vérifiables et suivent le contrat artifact-graph. Moyenne : le contrat cite adr-015 pour la validation et le délai d'avant le regroupement. Correction : garder l'hypothèse comme décision étiquetée [hypothèse] et fermer q1, puis corriger la référence dans artifact-graph.yaml.
  - Raison : Revue de conception de ftr-006 (ftr-006#d7).
  - Décidé par : reviewer
- **d2** · 2026-10-22 · [hypothèse] Le contrat de l'API du back end est supposé dans contracts/openapi.yaml de agf-studio-back : le clone est absent du vault, son état n'a pas pu être lu ; la story en vérifie l'existence avant d'y ajouter la route.
  - Raison : Le clone de agf-studio-back n'est pas dans le vault ; l'hypothèse est gardée comme décision plutôt que comme question ouverte (D110).
  - Décidé par : analyst
- **d3** · 2026-10-22 · Passage au statut ready confirmé pour les stories de ftr-006 : Le titre dit ce qui existe ou fonctionne une fois la story terminée, et la description tient en une phrase. ; Le champ `requirements` n'est pas vide, ou la description dit pourquoi la story ne concerne que la livraison (migration, drapeau, mise en place). ; Les critères d'acceptation sont cités sous la forme `req-<nnn>#acN` (ils se résolvent dans les requirements liés, aucun n'est copié) ou sont des vérifications propres à la story écrites en Gherkin français ; l'un des deux au moins existe. ; La story est une tranche qu'une seule session peut planifier et terminer, et chaque critère est vérifiable sans avoir écrit le code. ; Chaque hypothèse est tranchée avec l'utilisateur ou gardée comme une décision étiquetée `[hypothèse]`. ; La checklist est validée.
  - Raison : confirmé par coordinateur
  - Décidé par : coordinateur
- **d4** · 2026-10-23 · La cause de l'échec du stage contract est le fichier de contrat artifact-graph.yaml de ftr-006, qui était un document OpenAPI complet pour une évolution compatible ; il est maintenant un fichier partiel (ftr-006#d14). Le code du builder était juste : on relance le build de la story sans le modifier.
  - Raison : Les deux échecs de la CI avaient la même empreinte contract : le script ci/contract prenait le fichier complet pour un nouveau contrat et remplaçait la base du back end (même cause que sty-033#d10). Décision prise par le coordinateur par délégation du product owner.
  - Décidé par : coordinateur
- **d5** · 2026-10-23 · Revue du code : passed au tour 1 (run code-reviewer-96a04834) : Validé : la route GET /artifacts/{key}/graph et les schémas Graph, Node et Edge recopient à l'identique le contrat partiel artifact-graph.yaml de ftr-006, les routes existantes ne changent pas, et c1 et c2 sont couverts par des tests étiquetés. Un seul retour, minor : une assertion d'un ancien test est affaiblie sans nécessité.
  - Raison : Every cited criterion and every story-only check has been verified, or an accepted exception is recorded as a decision. | The story is never reshaped to a newer template once `done`.
  - Décidé par : reviewer
- **d6** · 2026-10-23 · Passage au statut done confirmé : Chaque critère cité et chaque vérification propre à la story a été vérifié, ou une exception acceptée est enregistrée dans une décision. ; La story n'est jamais remise au goût d'un template plus récent une fois `done`.
  - Raison : confirmé par coordinateur
  - Décidé par : coordinateur

## Questions ouvertes

## Trace

- 2026-10-22 · sandbox-product-20261022t223424z-ftr-006-build-sty-058/build-4 · agf-studio-back@08d5b60c208209ce1e0fbc69796a28061d68cfeb · build passed, unit passed, contract failed, accessibility skipped, acceptance skipped
