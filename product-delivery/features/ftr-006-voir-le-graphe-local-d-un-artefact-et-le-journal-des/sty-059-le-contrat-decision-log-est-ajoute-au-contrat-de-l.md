---
id: sty-059
type: story
title: "Le contrat decision-log est ajouté au contrat de l'API"
status: done
template_version: 4
requirements: []
depends_on: []
role: builder
repositories: [agf-studio-back]
---

# sty-059 · Le contrat decision-log est ajouté au contrat de l'API

## Description

Story de livraison seule : elle applique l'évolution compatible du contrat `decision-log` de `ftr-006` dans le contrat de l'API du back end, pour que le back end et le front l'implémentent à partir du même texte ; aucun critère de requirement n'est cité, le comportement vient des stories qui en dépendent.

## Critères d'acceptation

1. **La route du journal est décrite** (`sty-059#c1`)
   **Étant donné** le contrat de l'API du back end sans la route du journal des décisions d'un vault
   **Quand** l'évolution du contrat `decision-log` est appliquée
   **Alors** le contrat décrit la route de lecture des décisions d'un vault et l'erreur du schéma Problem
   **Et** le contrat reste valide et les routes existantes ne changent pas
2. **Une ligne du journal porte tous ses champs** (`sty-059#c2`)
   **Étant donné** le contrat appliqué
   **Quand** on lit la description d'une ligne du journal
   **Alors** la ligne porte l'artefact d'origine, la date, le texte, le rôle, l'état de question ou la raison d'historique, la décision remplacée, la destination d'une question déplacée et l'indication d'une origine introuvable
   **Et** la date et le rôle peuvent manquer

## Limites

- À ne pas modifier : les routes `artifact-history` et `artifact-diff` et leur comportement.

## Références

- contrat `decision-log` (`decision-log.yaml`) — route de lecture du journal des décisions d'un vault
- `adr-016` — lecture du journal
- `adr-004` — schéma Problem pour les erreurs
- `agf-studio-back:contracts/openapi.yaml` — le contrat de l'API à compléter

## Décisions

- **d1** · 2026-10-22 · Verdict global : bon. Story de livraison seule justifiée ; c1 et c2 sont vérifiables et la ligne du contrat porte tous les champs de req-026 (date et rôle nullables, movedTo, originMissing). Moyenne : decision-log.yaml cite adr-015 pour la validation et le délai d'avant le regroupement.
  - Raison : Revue de conception de ftr-006 (ftr-006#d7).
  - Décidé par : reviewer
- **d2** · 2026-10-22 · Passage au statut ready confirmé pour les stories de ftr-006 : Le titre dit ce qui existe ou fonctionne une fois la story terminée, et la description tient en une phrase. ; Le champ `requirements` n'est pas vide, ou la description dit pourquoi la story ne concerne que la livraison (migration, drapeau, mise en place). ; Les critères d'acceptation sont cités sous la forme `req-<nnn>#acN` (ils se résolvent dans les requirements liés, aucun n'est copié) ou sont des vérifications propres à la story écrites en Gherkin français ; l'un des deux au moins existe. ; La story est une tranche qu'une seule session peut planifier et terminer, et chaque critère est vérifiable sans avoir écrit le code. ; Chaque hypothèse est tranchée avec l'utilisateur ou gardée comme une décision étiquetée `[hypothèse]`. ; La checklist est validée.
  - Raison : confirmé par coordinateur
  - Décidé par : coordinateur
- **d3** · 2026-10-23 · La cause de l'échec du stage contract est le fichier de contrat decision-log.yaml de ftr-006, qui était un document OpenAPI complet pour une évolution compatible ; il est maintenant un fichier partiel (ftr-006#d14). Le code du builder était juste : on relance le build de la story sans le modifier.
  - Raison : Les deux échecs de la CI avaient la même empreinte contract : le script ci/contract prenait le fichier complet pour un nouveau contrat et remplaçait la base du back end (même cause que sty-033#d10). Décision prise par le coordinateur par délégation du product owner.
  - Décidé par : coordinateur
- **d4** · 2026-10-23 · Revue du code : passed au tour 1 (run code-reviewer-676002ce) : Validé : le contrat decision-log est appliqué tel quel dans openapi.yaml et couvert par les tests c1 et c2 ; 1 minor (Retry-After du 503 non vérifié par le test c1).
  - Raison : Every cited criterion and every story-only check has been verified, or an accepted exception is recorded as a decision. | The story is never reshaped to a newer template once `done`.
  - Décidé par : reviewer
- **d5** · 2026-10-23 · Passage au statut done confirmé : Chaque critère cité et chaque vérification propre à la story a été vérifié, ou une exception acceptée est enregistrée dans une décision. ; La story n'est jamais remise au goût d'un template plus récent une fois `done`.
  - Raison : confirmé par reviewer
  - Décidé par : reviewer

## Questions ouvertes

## Trace

- 2026-10-22 · sandbox-product-20261022t223424z-ftr-006-build-sty-059/build-4 · agf-studio-back@329bef01ed9440e7a8c8f2d573357c694928c3c4 · build passed, unit passed, contract failed, accessibility skipped, acceptance skipped
- 2026-10-22 · sandbox-product-20261022t230028z-ftr-006-build-sty-059/build-3 · agf-studio-back@ca1c0d76dea5b387735a9a336d787a6fdaba70de · build passed, unit passed, contract passed, accessibility skipped, acceptance passed
