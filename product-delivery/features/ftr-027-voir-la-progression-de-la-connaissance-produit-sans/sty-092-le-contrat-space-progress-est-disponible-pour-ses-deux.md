---
id: sty-092
type: story
title: "Le contrat space-progress est disponible pour ses deux consommateurs"
status: done
template_version: 1
requirements: []
depends_on: []
role: builder
repositories: [agf-studio-back]
---

# sty-092 · Le contrat space-progress est disponible pour ses deux consommateurs

## Description

Cette story de livraison applique l'évolution compatible de l'interface space-progress au contrat canonique pour que les constructeurs du back end et du front réalisent la même lecture sans dépendre d'un contrat provisoire.

## Critères d'acceptation

1. **La nouvelle lecture est décrite sans changer les opérations existantes** (`sty-092#c1`)
   **Étant donné** le contrat canonique avant la progression
   **Quand** un consommateur charge la nouvelle version du contrat
   **Alors** il trouve getSpaceProgress, ses paramètres, ses dix types et ses réponses 200, 304, 401, 403, 404 et 503
   **Et** listLocalSpaceBindings décrit une découverte de lecture indépendante du runtime, limitée aux couples trigramme et nom de vault déclarés
   **Et** les opérations existantes gardent leurs chemins, schémas et règles d'accès
2. **Les deux constructeurs partagent les cas limites** (`sty-092#c2`)
   **Étant donné** des exemples de progression complète, vide, partielle et indisponible
   **Quand** le contrat est vérifié avec ces exemples
   **Alors** les comptes entiers, l'ordre unique des dix lignes, la complétude et l'erreur sans compte sont vérifiables
   **Et** le contrat distingue les gardes d'accès, le 304 sans corps et l'échec 503 même avec un ancien ETag
   **Et** demo et les identifiants canoniques du contrat spaces sont valides, sans modifier la restriction du runtime local existant
   **Et** les exemples distinguent l'absence de liaison, une liaison sur le second vault du catalogue, et les refus de liaisons dupliquées ou inconnues
3. **La livraison du contrat ne prétend pas livrer la route** (`sty-092#c3`)
   **Étant donné** le back end existant
   **Quand** ses tests et sa construction sont exécutés après l'ajout du contrat
   **Alors** ils passent sans activation de MongoDB, du profil runtime complet ou d'une route factice renvoyant des comptes inventés

## À préserver

- Cette tranche ne prouve aucun critère de req-047 : la lecture réelle et son affichage appartiennent aux stories de comportement.
- Le contrat existant de vault-overview reste inchangé.

## Références

- ftr-027 — interface space-progress (`space-progress.yaml`), opération getSpaceProgress
- adr-004 — contrat canonique fourni par le back end
- `agf-studio-back:contracts/openapi.yaml` — contrat OpenAPI 3.1 existant à compléter
- `agf-studio-back:ci/unit` — tests Maven sans Docker dans le runner
- `agf-studio-back:ci/build` — vérification de construction existante

## Décisions

- **d1** · 2026-11-01 · Verdict global : bon — la tranche et ses critères sont vérifiables, ses références se résolvent, ses prérequis sont réels et le périmètre reste celui de req-047 ou de son interface. La readiness ne vaut pas preuve d'implémentation. Corrections de découverte locale autorisées par le coordinateur, contrôlées par leur auteur après revue ; aucune seconde revue indépendante revendiquée.
  - Raison : Revue indépendante du découpage ftr-027 et décision explicite du coordinateur d'accepter les corrections bornées ; titre, description, critères, taille, hypothèses et checklist relus. La preuve de fraîcheur distante reste sty-093 et n'est pas déclarée prête.
  - Décidé par : reviewer
- **d2** · 2026-11-01 · Passage au statut ready confirmé : Le titre dit ce qui existe ou fonctionne une fois la story terminée, et la description tient en une phrase. ; Le champ `requirements` n'est pas vide, ou la description dit pourquoi la story ne concerne que la livraison (migration, drapeau, mise en place). ; Les critères d'acceptation sont cités sous la forme `req-<nnn>#acN` (ils se résolvent dans les requirements liés, aucun n'est copié) ou sont des vérifications propres à la story écrites en Gherkin français ; l'un des deux au moins existe. ; La story est une tranche qu'une seule session peut planifier et terminer, et chaque critère est vérifiable sans avoir écrit le code. ; Chaque hypothèse est tranchée avec l'utilisateur ou gardée comme une décision étiquetée `[hypothèse]`. ; La checklist est validée.
  - Raison : confirmé par reviewer
  - Décidé par : reviewer
- **d3** · 2026-11-01 · Verdict global : excellent — c1 à c3 vérifiés : le contrat canonique décrit les deux opérations, les dix types, les réponses conditionnelles et les erreurs ; les schémas et accès existants restent compatibles. Les exemples et les tests de contrat valident comptes, ordre, complétude, identifiants canoniques et liaisons explicites. [observé] [mesure]
  - Raison : Revue finale indépendante puis intégration autorisée par le coordinateur : agf-studio-back e3e4a71 et agf-studio-front 3c3640a. Sur le back combiné avec les fondations, 195 tests de 15 classes passent sans échec ni skip, dont OpenApiContractTest et les tests de démarrage sans MongoDB ni runtime activé ; construction réussie. Preuves : /tmp/agf-progression-final-combined-tests/summary.json et /tmp/agf-progression-final-combined-build.log. Aucun contrat ne prétend fournir à lui seul les critères de req-047 ni l’autorisation partagée encore à construire.
  - Décidé par : reviewer
- **d4** · 2026-11-01 · Passage au statut done confirmé : Chaque critère cité et chaque vérification propre à la story a été vérifié, ou une exception acceptée est enregistrée dans une décision. ; La story n'est jamais remise au goût d'un template plus récent une fois `done`.
  - Raison : confirmé par reviewer
  - Décidé par : reviewer
