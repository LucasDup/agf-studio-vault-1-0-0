---
id: sty-071
type: story
title: "La page d'un artefact montre son titre une fois, son corps en colonne et son panneau de liens à côté"
status: done
template_version: 1
requirements: [req-074]
depends_on: [sty-065, sty-066, sty-067]
role: builder
repositories: [agf-studio-front]
---

# sty-071 · La page d'un artefact montre son titre une fois, son corps en colonne et son panneau de liens à côté

## Description

Le product owner lit la page d'un artefact avec son titre une seule fois, une ligne de repères, un corps en colonne de lecture et le panneau de ses liens qui reste en vue.

## Critères d'acceptation

- `req-074#ac1` « Le titre n'apparaît qu'une fois »
- `req-074#ac2` « La ligne de repères »
- `req-074#ac3` « La colonne de lecture et le panneau forment un groupe »
- `req-074#ac4` « Le panneau reste en vue »
- `req-074#ac5` « Les blocs de code se lisent en entier »
- `req-074#ac6` « La hiérarchie des titres du corps »

## À préserver

- À ne pas modifier : le contenu de la page, les liens sortants et entrants (`req-017` à `req-021`) ; les identifiants de test de `sc-003`.
- Une ligne de lien ne s'ouvre pas (`experience#d10`).

## Références

- ftr-010 — « Terminé quand » 6
- design#cp2, design#cp4, design#cp9, design#cp13, design#cp16, design#d8

## Décisions

_2 décisions remplacées, voir l'historique._

- **d3** · 2026-10-23 · Passage au statut ready confirmé pour les stories de ftr-010 : Le titre dit ce qui existe ou fonctionne une fois la story terminée, et la description tient en une phrase. ; Le champ `requirements` n'est pas vide, ou la description dit pourquoi la story ne concerne que la livraison (migration, drapeau, mise en place). ; Les critères d'acceptation sont cités sous la forme `req-<nnn>#acN` (ils se résolvent dans les requirements liés, aucun n'est copié) ou sont des vérifications propres à la story écrites en Gherkin français ; l'un des deux au moins existe. ; La story est une tranche qu'une seule session peut planifier et terminer, et chaque critère est vérifiable sans avoir écrit le code. ; Chaque hypothèse est tranchée avec l'utilisateur ou gardée comme une décision étiquetée `[hypothèse]`. ; La checklist est validée.
  - Raison : confirmé par coordinateur
  - Décidé par : coordinateur
- **d4** · 2026-10-23 · Verdict global : bon. Troisième revue de spécification, story inchangée : critères req-074#ac1 à ac6 cités et décidables, dépendances justes. Constat moyen toujours ouvert, accepté avec risque par ftr-010#d10 : le corps sans titre ou l'artefact sans ID (req-074#ac1, ac2) et le panneau de liens plus haut que la fenêtre (req-074#ac4), reportés par ftr-010#d3, n'ont aucune vérification.
  - Raison : Aucun constat élevé ; une lacune de cas moyenne.
  - Remplace : sty-071#d2
  - Décidé par : reviewer
- **d5** · 2026-10-23 · Verdict global : bon (revue du code, tour 2, run code-reviewer-cfe1f4e4) : Réussi. Retours du tour 1 : F1 corrigé (la ligne `# …` n'est retirée que si elle répète le titre ou l'ID ; « # Besoin » reste en h2, et le test req-017#ac6 est revenu à `# Besoin`), F2 corrigé (libellé « Fichier source : » rétabli, visible sur la capture), F3 non corrigé (minor). Il reste 2 minors : les jetons h3 hors du tableau de DESIGN.md, et un libellé en `<small>` qui n'utilise pas le jeton `--small-size`.
  - Raison : Every cited criterion and every story-only check has been verified, or an accepted exception is recorded as a decision. | The story is never reshaped to a newer template once `done`.
  - Décidé par : reviewer
- **d6** · 2026-10-23 · Passage au statut done confirmé : Chaque critère cité et chaque vérification propre à la story a été vérifié, ou une exception acceptée est enregistrée dans une décision. ; La story n'est jamais remise au goût d'un template plus récent une fois `done`.
  - Raison : confirmé par reviewer
  - Décidé par : reviewer

## Trace

- 2026-10-23 · sandbox-product-20261023t073215z-ftr-010-build-sty-071/build-9 · agf-studio-front@29ba1bb2104d087c4256eddbd0cf850cdd20ed32 · build passed, unit passed, contract skipped, accessibility passed, acceptance passed
