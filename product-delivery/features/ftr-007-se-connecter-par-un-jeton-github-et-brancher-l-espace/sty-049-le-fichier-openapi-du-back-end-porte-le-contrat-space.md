---
id: sty-049
type: story
title: "Le fichier OpenAPI du back end porte le contrat space-gitlab-tokens"
status: done
template_version: 1
requirements: []
depends_on: [sty-048]
role: builder
repositories: [agf-studio-back]
---

# sty-049 · Le fichier OpenAPI du back end porte le contrat space-gitlab-tokens

## Description

Story de livraison sans requirement propre : elle ajoute au fichier OpenAPI du back end la lecture et la saisie des deux jetons GitLab d'un espace, à partir du fichier de contrat de la feature, après le contrat spaces qui modifie le même fichier `[hypothèse]`.

## Critères d'acceptation

1. **Le fichier OpenAPI décrit la lecture et la saisie des jetons GitLab** (`sty-049#c1`)
   **Étant donné** le fichier de contrat `space-gitlab-tokens` du dossier `contracts/` de la feature, évolution compatible
   **Quand** le fichier OpenAPI du back end est ouvert
   **Alors** il décrit la lecture de l'état des jetons et leur saisie, avec l'en-tête `ETag`, l'en-tête `If-Match`, les codes de réponse et la forme de l'erreur du fichier de contrat
   **Et** les routes déjà décrites sont inchangées
2. **Le fichier OpenAPI est valide** (`sty-049#c2`)
   **Étant donné** le fichier OpenAPI du back end
   **Quand** un outil de validation OpenAPI le lit
   **Alors** il le déclare valide

## À préserver

- À ne pas modifier : le fichier de contrat de la feature, qui reste la source de la forme du contrat.
- À ne pas modifier : les routes déjà décrites, dont celles des contrats session et spaces.

## Références

- adr-004 — le contrat d'une feature s'écrit d'abord dans son dossier
- adr-019 — les jetons GitLab sont chiffrés au repos
- contrat space-gitlab-tokens (`space-gitlab-tokens.yaml`) — état et saisie des jetons GitLab d'un espace
- `agf-studio-back:contracts/openapi.yaml` — le fichier à compléter

## Décisions

- **d2** · 2026-11-01 · Verdict global : bon — Contrat credentials : lecture, remplacement partiel atomique, ETag fort, If-Match absent 428, malformé 400, périmé 412 et pannes 503 explicites ; fondations externes identifiées.
  - Raison : Revue indépendante de la préparation existante, checklist et références lues. Corrections bornées de cette séance explicitement déclarées dans ftr-007#d17 et acceptées par l'orchestrateur ; aucune preuve d'implémentation prétendue.
  - Remplace : sty-049#d1
  - Décidé par : reviewer
_1 décision remplacée, voir l'historique._

- **d3** · 2026-11-01 · Passage au statut ready confirmé pour les stories de ftr-007 : Le titre dit ce qui existe ou fonctionne une fois la story terminée, et la description tient en une phrase. ; Le champ `requirements` n'est pas vide, ou la description dit pourquoi la story ne concerne que la livraison (migration, drapeau, mise en place). ; Les critères d'acceptation sont cités sous la forme `req-<nnn>#acN` (ils se résolvent dans les requirements liés, aucun n'est copié) ou sont des vérifications propres à la story écrites en Gherkin français ; l'un des deux au moins existe. ; La story est une tranche qu'une seule session peut planifier et terminer, et chaque critère est vérifiable sans avoir écrit le code. ; Chaque hypothèse est tranchée avec l'utilisateur ou gardée comme une décision étiquetée `[hypothèse]`. ; La checklist est validée.
  - Raison : confirmé par reviewer
  - Décidé par : reviewer
- **d4** · 2026-11-02 · Verdict global : excellent — c1 et c2 vérifiés : le contrat canonique applique exactement lecture et saisie des jetons, ETag, If-Match et erreurs du fragment accepté ; validation OpenAPI réussie. [observé] Égalité structurelle dans /tmp/agf-login-refresh-release-verification/contract-equality.log. Cette clôture porte uniquement le contrat ; elle ne déclare pas implémentées les fonctionnalités GitLab de sty-055–057. [mesure] Révision intégrée agf-studio-back@859eec2 et agf-studio-front@fdbc8fd : 378 tests backend et 532 tests front combinés, builds réussis ; revue finale indépendante de 31 tests, sans échec ni skip. Preuves : /tmp/agf-refresh-login-review-handoff.json et /tmp/agf-login-refresh-release-verification/summary.json.
  - Raison : [observé] Revue indépendante, preuves relues et contrôles propres exécutés ; intégration locale acceptée par le coordinateur, sans push ni approbation humaine inventée.
  - Décidé par : reviewer
- **d5** · 2026-11-02 · Passage au statut done confirmé : Chaque critère cité et chaque vérification propre à la story a été vérifié, ou une exception acceptée est enregistrée dans une décision. ; La story n'est jamais remise au goût d'un template plus récent une fois `done`.
  - Raison : confirmé par reviewer
  - Décidé par : reviewer
