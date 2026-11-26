---
id: sty-051
type: story
title: "Un jeton GitHub fine-grained valide connecte son compte, et sans connexion allumée l'espace s'ouvre comme avant"
status: done
template_version: 1
requirements: [req-058]
depends_on: [sty-047, sty-091]
role: builder
repositories: [agf-studio-back, agf-studio-front]
---

# sty-051 · Un jeton GitHub fine-grained valide connecte son compte, et sans connexion allumée l'espace s'ouvre comme avant

## Description

Un membre de l'équipe colle son jeton GitHub sur l'écran de connexion du poste et entre sous son identité ; c'est la première tranche, qui traverse le réglage de la connexion, la route de session du back end et l'écran de connexion du front (`req-058`).

## Critères d'acceptation

- `req-058#ac1` « Un jeton valide connecte l'utilisateur »
- `req-058#ac12` « La connexion désactivée »

1. **La connexion est éteinte par défaut** (`sty-051#c1`)
   **Étant donné** un poste dont la configuration ne mentionne pas la connexion
   **Quand** le back end démarre
   **Alors** la connexion est éteinte
   **Et** les routes de la session répondent « connexion désactivée »
2. **Une connexion allumée exige les deux clés** (`sty-051#c2`)
   **Étant donné** un poste dont la configuration allume la connexion
   **Quand** le back end démarre sans la clé de chiffrement ou sans la clé du pseudonyme
   **Alors** le back end refuse de démarrer
   **Et** le message nomme la clé absente
3. **Le jeton ne ressort jamais** (`sty-051#c3`)
   **Étant donné** un utilisateur connecté par un jeton
   **Quand** les réponses du back end et ses journaux sont lus
   **Alors** la valeur du jeton n'y figure nulle part

## À préserver

- À ne pas modifier : les routes de lecture des artefacts et des repositories liés, qui restent ouvertes connexion éteinte.
- À ne pas modifier : le comportement des conversations connexion éteinte (ftr-002).

## Références

- adr-005 — la connexion par un jeton GitHub collé, gardé en mémoire de session
- adr-025 — le réglage de la connexion et la configuration du poste (la version locale suit encore la règle remplacée telle qu'écrite : ARCHITECTURE.md, Écarts)
- contrat session (`session.yaml`) — création et lecture de la session, connexion désactivée
- `sc-011`, `sc-011#st6`, `sc-011#st10`
- `agf-studio-back:src/main/resources/application-local.yaml` — le profil local, à compléter du réglage de la connexion
- ftr-007#d2 — la connexion ne s'active que par la configuration du poste
- ftr-010, sty-065 — tokens et polices déjà livrés ; réutilisation du socle existant, sans nouvelle fondation.
- sty-091 — chargement explicite des clés de chiffrement, sans activation implicite ; le profil complet attend ftr-015.

## Décisions

- **d2** · 2026-11-01 · Verdict global : bon — Tranche verticale connexion : identité et champ effacé, flag éteint par défaut, clés exigées à activation, aucune fuite de jeton ; sty-091 livré et socle ftr-010 existant remplacent les prérequis manquants. Activation complète reste liée à ftr-015.
  - Raison : Revue indépendante de la préparation existante, checklist et références lues. Corrections bornées de cette séance explicitement déclarées dans ftr-007#d17 et acceptées par l'orchestrateur ; aucune preuve d'implémentation prétendue.
  - Remplace : sty-051#d1
  - Décidé par : reviewer
_1 décision remplacée, voir l'historique._

- **d3** · 2026-11-01 · Passage au statut ready confirmé pour les stories de ftr-007 : Le titre dit ce qui existe ou fonctionne une fois la story terminée, et la description tient en une phrase. ; Le champ `requirements` n'est pas vide, ou la description dit pourquoi la story ne concerne que la livraison (migration, drapeau, mise en place). ; Les critères d'acceptation sont cités sous la forme `req-<nnn>#acN` (ils se résolvent dans les requirements liés, aucun n'est copié) ou sont des vérifications propres à la story écrites en Gherkin français ; l'un des deux au moins existe. ; La story est une tranche qu'une seule session peut planifier et terminer, et chaque critère est vérifiable sans avoir écrit le code. ; Chaque hypothèse est tranchée avec l'utilisateur ou gardée comme une décision étiquetée `[hypothèse]`. ; La checklist est validée.
  - Raison : confirmé par reviewer
  - Décidé par : reviewer
- **d4** · 2026-11-02 · Verdict global : excellent — req-058#ac1/ac12 et c1–c3 vérifiés : connexion valide et identité, champ masqué puis vidé, fonctionnement inchangé connexion désactivée, défaut éteint, refus de démarrage sans chaque clé, absence du canari de token dans les réponses et journaux. [mesure] Navigateur de production et vrai backend avec fournisseur HTTP contrôlé : /private/tmp/agf-login-final-review/evidence.json ; tests de configuration et de secret sur la révision intégrée. Aucun fournisseur authentifié de conversation ni profil complet n'est prétendu livré. [mesure] Révision intégrée agf-studio-back@859eec2 et agf-studio-front@fdbc8fd : 378 tests backend et 532 tests front combinés, builds réussis ; revue finale indépendante de 31 tests, sans échec ni skip. Preuves : /tmp/agf-refresh-login-review-handoff.json et /tmp/agf-login-refresh-release-verification/summary.json.
  - Raison : [observé] Revue indépendante, preuves relues et contrôles propres exécutés ; intégration locale acceptée par le coordinateur, sans push ni approbation humaine inventée.
  - Décidé par : reviewer
- **d5** · 2026-11-02 · Passage au statut done confirmé : Chaque critère cité et chaque vérification propre à la story a été vérifié, ou une exception acceptée est enregistrée dans une décision. ; La story n'est jamais remise au goût d'un template plus récent une fois `done`.
  - Raison : confirmé par reviewer
  - Décidé par : reviewer
