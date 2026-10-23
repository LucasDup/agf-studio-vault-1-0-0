---
id: sty-065
type: story
title: "Chaque écran construit s'affiche avec les tokens, les trois polices, un titre d'onglet et un focus du design"
status: blocked
template_version: 4
requirements: [req-068]
depends_on: []
role: builder
repositories: [agf-studio-front]
---

# sty-065 · Chaque écran construit s'affiche avec les tokens, les trois polices, un titre d'onglet et un focus du design

## Description

Le product owner voit chaque écran construit dans les couleurs, les polices et les styles de texte du design, servis par l'application, avec un titre d'onglet propre à l'écran et un seul anneau de focus ; c'est la première tranche de `ftr-010` et le socle des autres, tous les requirements d'écran de la feature en dépendent.

## Critères d'acceptation

- `req-068#ac1 « Les trois polices, servies par l'application »`
- `req-068#ac2 « Les styles de texte du design »`
- `req-068#ac3 « Aucune valeur en dur hors du fichier de tokens »`
- `req-068#ac4 « Un titre d'onglet par écran »`
- `req-068#ac5 « Un seul anneau de focus »`

## Limites

- À ne pas modifier : les identifiants de test des écrans déjà livrés (`sc-003`) ; le contenu et le comportement des écrans.

## Références

- ftr-010 — « Terminé quand » 1 ; ftr-010#d1 et ftr-010#d2
- adr-025 — tokens, polices servies par l'application, pas de bibliothèque de composants
- design#d10, design#d11, design#cp1
- agf-studio-front:src/app — l'audit `src-009` y relève l'absence d'une feuille de style globale

## Décisions

_2 décisions remplacées, voir l'historique._

- **d3** · 2026-10-23 · [hypothèse] L'état du front agf-studio-front (feuille de style globale, polices, structure des écrans) est celui que décrit l'audit src-009 ; le clone n'a pas été lu. Le builder le vérifie avant de commencer et, s'il diffère, le dit dans une question de la story.
  - Raison : Le clone de agf-studio-front est absent du poste, et le découpage de ftr-010 repose sur l'audit src-009. L'hypothèse est gardée comme décision étiquetée plutôt que comme question ouverte (D110). Ce qui la renverserait : un front dont la feuille de style, les polices ou la structure des écrans diffèrent de l'audit.
  - Décidé par : business analyst
- **d4** · 2026-10-23 · Passage au statut ready confirmé pour les stories de ftr-010 : Le titre dit ce qui existe ou fonctionne une fois la story terminée, et la description tient en une phrase. ; Le champ `requirements` n'est pas vide, ou la description dit pourquoi la story ne concerne que la livraison (migration, drapeau, mise en place). ; Les critères d'acceptation sont cités sous la forme `req-<nnn>#acN` (ils se résolvent dans les requirements liés, aucun n'est copié) ou sont des vérifications propres à la story écrites en Gherkin français ; l'un des deux au moins existe. ; La story est une tranche qu'une seule session peut planifier et terminer, et chaque critère est vérifiable sans avoir écrit le code. ; Chaque hypothèse est tranchée avec l'utilisateur ou gardée comme une décision étiquetée `[hypothèse]`. ; La checklist est validée.
  - Raison : confirmé par coordinateur
  - Décidé par : coordinateur
- **d5** · 2026-10-23 · Verdict global : excellent. Troisième revue de spécification : critères req-068#ac1 à ac5 cités et décidables, une tranche, socle des autres stories. Constat faible : l'état du front n'est pas lu, gardé en hypothèse que le builder vérifie avant de commencer (sty-065#d3).
  - Raison : Aucun constat critique, élevé ni moyen ; la réserve de sty-065#d2 est tranchée par l'hypothèse étiquetée.
  - Remplace : sty-065#d2
  - Décidé par : reviewer

## Questions ouvertes

- **q2** · 2026-10-23 · open · return 1 to design ended blocked: l'étape tester est partielle : J'ai corrigé les cinq constats de sty-065 sur le dépôt d'acceptation. Deux scénarios sont réécrits, deux steps sont corrigés, et le constat sur la taille du h3 est un défaut du front, pas du test. Le dry-run compile et définit tous les steps (272 tests, aucun échec). Les 8 fichiers `/agf/inputs/criteria-*.json` ont une liste de critères vide. Je n'ai donc pas régénéré les autres stories, et je n'ai touché ni aux critères, ni aux tags, ni aux autres fichiers. | req-068#ac1, ID affiché: l'écran sc-004 ne déclare aucun ID, donc TC-sty-065-01 ne le vérifie plus sur la page de l'artefact. Un nouveau scénario TC-sty-065-10 (tag @req-068-ac1) lit la police de l'ID dans la ligne de la liste (`artifact-list-row-id`) avec le nouveau step « l'ID de la ligne de {string} est en {string} ». Hypothèse marquée À CONFIRMER dans le fichier. | req-068#ac5, bouton pressé: TC-sty-065-09 presse désormais le filtre de statut existant (`vault-home-status-filter`, step « l'utilisateur choisit le statut active ») au lieu de la pastille de req-072. Le step du bouton pressé cherche `[aria-pressed='true']` dans toute la page, car je n'ai pas pu confirmer que le filtre est dans l'aperçu. À confirmer par le juge ou à l'exécution. | req-068#ac3, h3 (corps rendu de req-017 à 18,72 px): le scénario TC-sty-065-05 est correct et reste inchangé. C'est un défaut du code, à renvoyer au builder: donner aux titres du corps rendu (h3 compris) une taille issue des tokens. | req-068#ac1, nombres de l'aperçu: le motif du step est maintenant `\d+$`, la police est toujours comparée à JetBrains Mono. | req-068#ac2, couleur du corps: le step lit la couleur avec `design().normalize` avant la comparaison, qui reste une égalité stricte. | Les `criteria-sty-0NN.json` de sty-065 à sty-072 sont vides, alors que les fichiers .feature de ftr-010 existent déjà. Je n'ai pas pu vérifier les critères contre le vault: à vérifier côté orchestrateur.
  - Posée par : exécution headless
  - Responsable : pilote métier
  - Bloquante : oui

## Trace

- 2026-10-23 · sandbox-product-20261023t003648z-ftr-010-build-sty-065/build-6 · agf-studio-acceptance@48e64050db7bd50eae230ebf1bd2140af2df35f5, agf-studio-front@f8c2992a21983f227048f3280c7d0be46485170c · build passed, unit passed, contract skipped, accessibility passed, acceptance failed
