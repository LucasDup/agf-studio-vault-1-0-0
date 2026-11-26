---
id: sty-052
type: story
title: "Un jeton refusé, classique ou vide, et GitHub injoignable, refusent la connexion chacun avec son message"
status: done
template_version: 1
requirements: [req-058]
depends_on: [sty-047, sty-051]
role: builder
repositories: [agf-studio-back, agf-studio-front]
---

# sty-052 · Un jeton refusé, classique ou vide, et GitHub injoignable, refusent la connexion chacun avec son message

## Description

Un membre de l'équipe qui colle un mauvais jeton lit pourquoi la connexion est refusée, sans qu'aucun espace s'affiche (`req-058`).

## Critères d'acceptation

- `req-058#ac2` « Un jeton refusé par GitHub »
- `req-058#ac3` « Un jeton classique est refusé »
- `req-058#ac4` « GitHub injoignable, en erreur ou à sa limite de requêtes »
- `req-058#ac9` « Un jeton vide ou entouré d'espaces »

## À préserver

- À ne pas modifier : la connexion par un jeton valide (sty-051).
- À ne pas modifier : le jeton collé n'est jamais renvoyé ni journalisé, même quand il est refusé.

## Références

- adr-005 — le classement des réponses de GitHub
- contrat session (`session.yaml`) — création de la session : codes 400, 401 et 503
- `sc-011`, `sc-011#st2`, `sc-011#st3`, `sc-011#st4`, `sc-011#st9`

## Décisions

- **d2** · 2026-11-01 · Verdict global : bon — Refus distincts vide/classique/GitHub refusé/indisponible et absence de contenu testables sans token réel ; classement identique à adr-005.
  - Raison : Revue indépendante de la préparation existante, checklist et références lues. Corrections bornées de cette séance explicitement déclarées dans ftr-007#d17 et acceptées par l'orchestrateur ; aucune preuve d'implémentation prétendue.
  - Remplace : sty-052#d1
  - Décidé par : reviewer
_1 décision remplacée, voir l'historique._

- **d3** · 2026-11-01 · Passage au statut ready confirmé pour les stories de ftr-007 : Le titre dit ce qui existe ou fonctionne une fois la story terminée, et la description tient en une phrase. ; Le champ `requirements` n'est pas vide, ou la description dit pourquoi la story ne concerne que la livraison (migration, drapeau, mise en place). ; Les critères d'acceptation sont cités sous la forme `req-<nnn>#acN` (ils se résolvent dans les requirements liés, aucun n'est copié) ou sont des vérifications propres à la story écrites en Gherkin français ; l'un des deux au moins existe. ; La story est une tranche qu'une seule session peut planifier et terminer, et chaque critère est vérifiable sans avoir écrit le code. ; Chaque hypothèse est tranchée avec l'utilisateur ou gardée comme une décision étiquetée `[hypothèse]`. ; La checklist est validée.
  - Raison : confirmé par reviewer
  - Décidé par : reviewer
- **d4** · 2026-11-02 · Verdict global : excellent — req-058#ac2/ac3/ac4/ac9 vérifiés : refus GitHub distinct du token classique et du champ vide sans appel fournisseur ; espaces retirés ; timeout, erreur et limite fournisseur donnent l'indisponibilité sans faux refus du token, sans contenu protégé ni fuite. [mesure] Scénarios HTTP/navigateur de /private/tmp/agf-login-final-review/evidence.json et tests de provider/classification sur la révision intégrée. [mesure] Révision intégrée agf-studio-back@859eec2 et agf-studio-front@fdbc8fd : 378 tests backend et 532 tests front combinés, builds réussis ; revue finale indépendante de 31 tests, sans échec ni skip. Preuves : /tmp/agf-refresh-login-review-handoff.json et /tmp/agf-login-refresh-release-verification/summary.json.
  - Raison : [observé] Revue indépendante, preuves relues et contrôles propres exécutés ; intégration locale acceptée par le coordinateur, sans push ni approbation humaine inventée.
  - Décidé par : reviewer
- **d5** · 2026-11-02 · Passage au statut done confirmé : Chaque critère cité et chaque vérification propre à la story a été vérifié, ou une exception acceptée est enregistrée dans une décision. ; La story n'est jamais remise au goût d'un template plus récent une fois `done`.
  - Raison : confirmé par reviewer
  - Décidé par : reviewer
