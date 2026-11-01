---
id: sty-047
type: story
title: "Le fichier OpenAPI du back end porte le contrat session"
status: done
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

- adr-004 — le contrat d'une feature s'écrit d'abord dans son dossier
- adr-005 — la connexion par un jeton GitHub collé
- contrat session (`session.yaml`) — création, lecture et suppression de la session
- `agf-studio-back:contracts/openapi.yaml` — le fichier à compléter

## Décisions

- **d2** · 2026-11-01 · [observé] Le clone backend existe et son main contient contracts/openapi.yaml, déjà utilisé pour les lectures, conversations et launch gate ; les routes session, liste spaces et gitlab-tokens restent absentes. La story ajoute uniquement le fragment session au contrat existant.
  - Raison : Lecture du clone agf-studio-back et de agf-studio-back:contracts/openapi.yaml au main 3c4dbde ; la question du clone absent date d'avant les livraisons.
  - Décidé par : analyst
- **d3** · 2026-11-01 · Verdict global : bon — Contrat session : clone et contrat canonique lus, ajout compatible, validation OpenAPI et conservation des routes existantes vérifiables ; ancienne question de clone répondue.
  - Raison : Revue indépendante de la préparation existante, checklist et références lues. Corrections bornées de cette séance explicitement déclarées dans ftr-007#d17 et acceptées par l'orchestrateur ; aucune preuve d'implémentation prétendue.
  - Remplace : sty-047#d1
  - Décidé par : reviewer
_1 décision remplacée, voir l'historique._

- **d4** · 2026-11-01 · Passage au statut ready confirmé pour les stories de ftr-007 : Le titre dit ce qui existe ou fonctionne une fois la story terminée, et la description tient en une phrase. ; Le champ `requirements` n'est pas vide, ou la description dit pourquoi la story ne concerne que la livraison (migration, drapeau, mise en place). ; Les critères d'acceptation sont cités sous la forme `req-<nnn>#acN` (ils se résolvent dans les requirements liés, aucun n'est copié) ou sont des vérifications propres à la story écrites en Gherkin français ; l'un des deux au moins existe. ; La story est une tranche qu'une seule session peut planifier et terminer, et chaque critère est vérifiable sans avoir écrit le code. ; Chaque hypothèse est tranchée avec l'utilisateur ou gardée comme une décision étiquetée `[hypothèse]`. ; La checklist est validée.
  - Raison : confirmé par reviewer
  - Décidé par : reviewer
- **d5** · 2026-11-02 · Verdict global : excellent — c1 et c2 vérifiés : création, lecture et suppression de session sont appliquées au contrat canonique sans altérer les routes voisines. [observé] Comparaison structurelle indépendante exacte des trois fragments et de huit occurrences de schémas : /tmp/agf-login-refresh-release-verification/contract-equality.log ; validation OpenAPI et tests de contrat réussis. [mesure] Révision intégrée agf-studio-back@859eec2 et agf-studio-front@fdbc8fd : 378 tests backend et 532 tests front combinés, builds réussis ; revue finale indépendante de 31 tests, sans échec ni skip. Preuves : /tmp/agf-refresh-login-review-handoff.json et /tmp/agf-login-refresh-release-verification/summary.json.
  - Raison : [observé] Revue indépendante, preuves relues et contrôles propres exécutés ; intégration locale acceptée par le coordinateur, sans push ni approbation humaine inventée.
  - Décidé par : reviewer
- **d6** · 2026-11-02 · Passage au statut done confirmé : Chaque critère cité et chaque vérification propre à la story a été vérifié, ou une exception acceptée est enregistrée dans une décision. ; La story n'est jamais remise au goût d'un template plus récent une fois `done`.
  - Raison : confirmé par reviewer
  - Décidé par : reviewer

## Questions ouvertes
