---
id: sty-065
type: story
title: "Chaque écran construit s'affiche avec les tokens, les trois polices, un titre d'onglet et un focus du design"
status: done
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

- `req-068#ac1` « Les trois polices, servies par l'application »
- `req-068#ac2` « Les styles de texte du design »
- `req-068#ac3` « Aucune valeur en dur hors du fichier de tokens »
- `req-068#ac4` « Un titre d'onglet par écran »
- `req-068#ac5` « Un seul anneau de focus »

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
- **d6** · 2026-10-23 · Les corrections de scénarios du testeur sont gardées : TC-sty-065-01 remplacé par TC-sty-065-10 (l'ID lu dans la ligne de la liste, `artifact-list-row-id`), TC-sty-065-09 sur `vault-home-status-filter`, le motif `\d+$` des nombres de l'aperçu et la couleur du corps lue avec normalisation. TC-sty-065-05 (req-068#ac3) reste rouge et c'est un défaut du front, pour le builder : les titres du corps rendu, h3 compris, prennent leur taille des tokens (le h3 s'affiche à 18,72 px). Les deux hypothèses marquées « À CONFIRMER » dans le fichier de scénarios sont acceptées telles que le testeur les a écrites : l'ID de req-068#ac1 se lit dans la ligne de la liste, et le bouton pressé de req-068#ac5 se cherche par `[aria-pressed='true']` dans toute la page [hypothèse]. Le build reprend.
  - Raison : Le retour à la conception du testeur a fini partiel (sty-065#q2). Les scénarios corrigés tiennent ; la taille du h3 est un défaut du code et non du test. Les fichiers criteria-*.json vides de sty-065 à sty-072 sont une affaire de la factory, à signaler au mainteneur, et non une décision du vault. Ce qui renverserait les deux hypothèses : un écran qui déclare l'ID de la page d'un artefact, ou un bouton pressé hors de l'aperçu que la recherche dans la page ne désigne pas. Décision prise par le coordinateur par délégation du product owner.
  - Décidé par : coordinateur
- **d7** · 2026-10-23 · Revue du code : passed au tour 1 (run code-reviewer-3a0a51aa) : Réussi : aucun blocker ni major. Le diff applique req-068#ac1 à ac5 : les tokens, les trois polices servies en local, les titres d'onglet et l'anneau de focus unique sont conformes au design sur les 10 captures. Restent 4 minors : le libellé de tuile n'a pas le style label, le jeton on-ink n'est pas utilisé, un jeton timeline-pad est inventé, et le test de focus est faible.
  - Raison : Every cited criterion and every story-only check has been verified, or an accepted exception is recorded as a decision. | The story is never reshaped to a newer template once `done`.
  - Décidé par : reviewer
- **d8** · 2026-10-23 · Passage au statut done confirmé : Chaque critère cité et chaque vérification propre à la story a été vérifié, ou une exception acceptée est enregistrée dans une décision. ; La story n'est jamais remise au goût d'un template plus récent une fois `done`.
  - Raison : confirmé par reviewer
  - Décidé par : reviewer

## Questions ouvertes

## Trace

- 2026-10-23 · sandbox-product-20261023t003648z-ftr-010-build-sty-065/build-6 · agf-studio-acceptance@48e64050db7bd50eae230ebf1bd2140af2df35f5, agf-studio-front@f8c2992a21983f227048f3280c7d0be46485170c · build passed, unit passed, contract skipped, accessibility passed, acceptance failed
- 2026-10-23 · sandbox-product-20261023t005900z-ftr-010-build-sty-065/build-6 · agf-studio-acceptance@4e7f55ae4e3527ef6e24939bf531954285480d3d, agf-studio-front@b62d4bd6d0e378b1ed40649f2f66d7be675f3b6d · build passed, unit passed, contract skipped, accessibility passed, acceptance passed
