---
id: sty-053
type: story
title: "La session se ferme à la déconnexion, à l'arrêt du back end, après 8 heures ou à un jeton révoqué"
status: in-progress
template_version: 4
requirements: [req-058]
depends_on: [sty-047, sty-051]
role: builder
repositories: [agf-studio-back, agf-studio-front]
---

# sty-053 · La session se ferme à la déconnexion, à l'arrêt du back end, après 8 heures ou à un jeton révoqué

## Description

Un membre connecté voit sa session se fermer et revient à l'écran de connexion dès que le jeton ne vaut plus, ou qu'il choisit de partir (`req-058`).

## Critères d'acceptation

- `req-058#ac5` « La déconnexion oublie le jeton »
- `req-058#ac6` « L'arrêt du back end oublie le jeton »
- `req-058#ac7` « Une session a une durée maximale »
- `req-058#ac8` « Un jeton révoqué pendant la session »
- `req-058#ac10` « Une nouvelle connexion remplace la précédente »
- `req-058#ac11` « Une session perdue ramène à la connexion »
- `req-058#ac13` « GitHub injoignable à une revérification »

## Limites

- À ne pas modifier : la connexion par un jeton valide (sty-051) et les refus à la connexion (sty-052).
- À ne pas modifier : les routes de lecture ouvertes connexion éteinte, qui ne vérifient aucune session.

## Références

- adr-005 — la durée de session et la revérification du jeton
- contrat session (`session.yaml`) — suppression de la session, codes `session-required` et `session-expired`
- `sc-011`, `sc-011#st7`, `sc-011#st8`, `sc-011#st11`
- ftr-007, section Hypothèses, et adr-005 — le délai de revérification de 15 minutes et la durée maximale absolue de 8 heures ; une indisponibilité GitHub conserve la session et refuse seulement l'action.

## Décisions

- **d2** · 2026-11-01 · Verdict global : bon — Sept critères de fermeture/revérification sont couverts : durée absolue, remplacement du seul cookie reçu, panne GitHub conservant la session et refusant l'action ; référence d'hypothèse corrigée.
  - Raison : Revue indépendante de la préparation existante, checklist et références lues. Corrections bornées de cette séance explicitement déclarées dans ftr-007#d17 et acceptées par l'orchestrateur ; aucune preuve d'implémentation prétendue.
  - Remplace : sty-053#d1
  - Décidé par : reviewer
_1 décision remplacée, voir l'historique._

- **d3** · 2026-11-01 · Passage au statut ready confirmé pour les stories de ftr-007 : Le titre dit ce qui existe ou fonctionne une fois la story terminée, et la description tient en une phrase. ; Le champ `requirements` n'est pas vide, ou la description dit pourquoi la story ne concerne que la livraison (migration, drapeau, mise en place). ; Les critères d'acceptation sont cités sous la forme `req-<nnn>#acN` (ils se résolvent dans les requirements liés, aucun n'est copié) ou sont des vérifications propres à la story écrites en Gherkin français ; l'un des deux au moins existe. ; La story est une tranche qu'une seule session peut planifier et terminer, et chaque critère est vérifiable sans avoir écrit le code. ; Chaque hypothèse est tranchée avec l'utilisateur ou gardée comme une décision étiquetée `[hypothèse]`. ; La checklist est validée.
  - Raison : confirmé par reviewer
  - Décidé par : reviewer
