---
id: sty-146
type: story
title: "Finitions front de la vague 2"
status: in-progress
template_version: 4
requirements: [req-046]
depends_on: []
role: builder
repositories: [agf-studio-front]
---

# sty-146 · Finitions front de la vague 2

## Description

Le front reprend les écarts restés après la vague 2 : la relecture du guide respecte 304 et `Retry-After`, les onglets des connaissances reliées sont reliés à leur panneau et le focus n'est plus volé (req-046).

## Critères d'acceptation

- `req-046#ac1` « L'utilisateur de l'espace voit et fait chaque étape »
- `req-046#ac3` « Chaque membre peut sauter son guide »

1. **304 sur la relecture du guide** (`sty-146#c1`)
   **Étant donné** un guide relu avec `If-None-Match`
   **Alors** un 304 garde le guide connu, prouvé par un test
2. **`Retry-After` respecté** (`sty-146#c2`)
   **Étant donné** un 503 avec `Retry-After` sur la lecture du guide
   **Alors** aucune relecture ne part avant la durée donnée, prouvé par un test
3. **Onglets reliés à leur panneau** (`sty-146#c3`)
   **Étant donné** les onglets de « Connaissances reliées »
   **Alors** chaque onglet est relié à son panneau (`aria-controls`, `role="tabpanel"`, `aria-labelledby`)
4. **Focus après une navigation refusée** (`sty-146#c4`)
   **Étant donné** une navigation d'onglet au clavier refusée par le routeur
   **Alors** le drapeau de focus à l'arrivée est effacé et le prochain onglet affiché ne vole pas le focus

## Limites

- À ne pas modifier : tout nouveau comportement ; les routes.

## Références

- sty-138#d2, sty-139#d2

## Décisions

- **d1** · 2026-11-06 · Passage au statut ready confirmé : Le titre dit ce qui existe ou fonctionne une fois la story terminée, et la description tient en une phrase. ; Le champ `requirements` n'est pas vide, ou la description dit pourquoi la story ne concerne que la livraison (migration, drapeau, mise en place). ; Les critères d'acceptation sont cités sous la forme `req-<nnn>#acN` (ils se résolvent dans les requirements liés, aucun n'est copié) ou sont des vérifications propres à la story écrites en Gherkin français ; l'un des deux au moins existe. ; La story est une tranche qu'une seule session peut planifier et terminer, et chaque critère est vérifiable sans avoir écrit le code. ; Chaque hypothèse est tranchée avec l'utilisateur ou gardée comme une décision étiquetée `[hypothèse]`. ; La checklist est validée.
  - Raison : confirmé par analyst (délégation du product owner, 2026-11-06)
  - Décidé par : analyst (délégation du product owner, 2026-11-06)
