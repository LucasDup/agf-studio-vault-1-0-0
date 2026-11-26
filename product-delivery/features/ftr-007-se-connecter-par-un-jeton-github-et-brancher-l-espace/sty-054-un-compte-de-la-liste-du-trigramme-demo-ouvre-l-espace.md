---
id: sty-054
type: story
title: "Un compte de la liste du trigramme démo ouvre l'espace démo, les autres comptes en sont refusés"
status: done
template_version: 1
requirements: [req-042]
depends_on: [sty-047, sty-048, sty-051]
role: builder
repositories: [agf-studio-back, agf-studio-front]
---

# sty-054 · Un compte de la liste du trigramme démo ouvre l'espace démo, les autres comptes en sont refusés

## Description

Un membre connecté voit et ouvre l'espace démo si son login est dans la liste de la configuration du poste, et lit qu'il faut demander l'accès sinon (`req-042`).

## Critères d'acceptation

- `req-042#ac1` « Seuls les espaces habilités sont visibles »
- `req-042#ac2` « L'accès direct à un espace non habilité est refusé »
- `req-042#ac3` « Aucune habilitation »
- `req-042#ac4` « Le login se compare sans tenir compte de la casse »
- `req-042#ac5` « Une habilitation retirée prend effet à la requête suivante »
- `req-042#ac6` « Un vault sans espace est fermé »

1. **Seul le trigramme démo a une liste de comptes** (`sty-054#c1`)
   **Étant donné** un poste dont la configuration allume la connexion et déclare une liste de comptes pour un trigramme autre que « démo »
   **Quand** le back end démarre
   **Alors** il refuse de démarrer
   **Et** le message nomme le trigramme refusé

## À préserver

- À ne pas modifier : l'ouverture directe de l'espace déclaré, connexion éteinte (ftr-005).
- À ne pas modifier : la connexion et la fermeture de la session (sty-051 à sty-053).

## Références

- adr-005 — la liste de logins de la configuration tient lieu d'appartenance à l'organisation sur le poste
- adr-025 — la configuration du poste fait foi pour les espaces, relue à chaque contrôle d'accès (la version locale suit encore la règle remplacée telle qu'écrite : ARCHITECTURE.md, Écarts)
- contrat spaces (`spaces.yaml`) — liste des espaces du compte connecté
- contrat session (`session.yaml`) — codes 401 et 403 sous `/api/v1/vaults` et `/api/v1/spaces`
- `sc-011`, `sc-011#st5`
- prd#d41 — le trigramme démo est le seul espace du poste

## Décisions

- **d2** · 2026-11-01 · Verdict global : bon — Liste démo et interdictions d'accès direct cohérentes avec adr-005 et req-042 ; liste relue, vault sans espace fermé et refus de configuration autre que demo vérifiables.
  - Raison : Revue indépendante de la préparation existante, checklist et références lues. Corrections bornées de cette séance explicitement déclarées dans ftr-007#d17 et acceptées par l'orchestrateur ; aucune preuve d'implémentation prétendue.
  - Remplace : sty-054#d1
  - Décidé par : reviewer
_1 décision remplacée, voir l'historique._

- **d3** · 2026-11-01 · Passage au statut ready confirmé pour les stories de ftr-007 : Le titre dit ce qui existe ou fonctionne une fois la story terminée, et la description tient en une phrase. ; Le champ `requirements` n'est pas vide, ou la description dit pourquoi la story ne concerne que la livraison (migration, drapeau, mise en place). ; Les critères d'acceptation sont cités sous la forme `req-<nnn>#acN` (ils se résolvent dans les requirements liés, aucun n'est copié) ou sont des vérifications propres à la story écrites en Gherkin français ; l'un des deux au moins existe. ; La story est une tranche qu'une seule session peut planifier et terminer, et chaque critère est vérifiable sans avoir écrit le code. ; Chaque hypothèse est tranchée avec l'utilisateur ou gardée comme une décision étiquetée `[hypothèse]`. ; La checklist est validée.
  - Raison : confirmé par reviewer
  - Décidé par : reviewer
- **d4** · 2026-11-02 · Verdict global : excellent — req-042#ac1–ac6 vérifiés dans la tranche locale de cette story et c1 vérifié : seule la liaison démo exacte est visible, accès direct et vault sans espace refusés, absence d'accès expliquée, login insensible à la casse, retrait à la requête suivante avant 304, trigramme non pris en charge refusé au démarrage. [mesure] /private/tmp/agf-login-final-review/evidence.json et /private/tmp/agf-login-refresh-release-browser/evidence.json prouvent révocation, bindings inconnus ou ambigus refusés et rétablissement. Cela ne livre pas l'annuaire partagé ni les droits viewer. [mesure] Révision intégrée agf-studio-back@859eec2 et agf-studio-front@fdbc8fd : 378 tests backend et 532 tests front combinés, builds réussis ; revue finale indépendante de 31 tests, sans échec ni skip. Preuves : /tmp/agf-refresh-login-review-handoff.json et /tmp/agf-login-refresh-release-verification/summary.json.
  - Raison : [observé] Revue indépendante, preuves relues et contrôles propres exécutés ; intégration locale acceptée par le coordinateur, sans push ni approbation humaine inventée.
  - Décidé par : reviewer
- **d5** · 2026-11-02 · Passage au statut done confirmé : Chaque critère cité et chaque vérification propre à la story a été vérifié, ou une exception acceptée est enregistrée dans une décision. ; La story n'est jamais remise au goût d'un template plus récent une fois `done`.
  - Raison : confirmé par reviewer
  - Décidé par : reviewer
