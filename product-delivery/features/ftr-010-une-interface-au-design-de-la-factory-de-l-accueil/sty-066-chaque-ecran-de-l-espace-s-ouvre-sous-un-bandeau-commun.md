---
id: sty-066
type: story
title: "Chaque écran de l'espace s'ouvre sous un bandeau commun, dans un contenu centré et borné"
status: done
template_version: 4
requirements: [req-069]
depends_on: [sty-065]
role: builder
repositories: [agf-studio-front]
---

# sty-066 · Chaque écran de l'espace s'ouvre sous un bandeau commun, dans un contenu centré et borné

## Description

Le product owner voit, sur chaque écran construit de l'espace, le même bandeau qui nomme l'application, l'espace et ses écrans, au-dessus d'un contenu centré, et passe d'un écran à l'autre sans rechargement.

## Critères d'acceptation

- `req-069#ac1` « Le bandeau »
- `req-069#ac2` « L'écran courant est marqué »
- `req-069#ac3` « Un contenu centré et borné »
- `req-069#ac4` « Le bandeau reste en place d'un écran à l'autre »

## Limites

- À ne pas modifier : les identifiants de test des écrans déjà livrés (`sc-003`) ; le contenu des écrans.

## Références

- ftr-010 — « Terminé quand » 2
- design#d13, design#cp12
- experience — « Navigation de l'espace » et règle « Pas de rechargement dans un espace »

## Décisions

_2 décisions remplacées, voir l'historique._

- **d3** · 2026-10-23 · Passage au statut ready confirmé pour les stories de ftr-010 : Le titre dit ce qui existe ou fonctionne une fois la story terminée, et la description tient en une phrase. ; Le champ `requirements` n'est pas vide, ou la description dit pourquoi la story ne concerne que la livraison (migration, drapeau, mise en place). ; Les critères d'acceptation sont cités sous la forme `req-<nnn>#acN` (ils se résolvent dans les requirements liés, aucun n'est copié) ou sont des vérifications propres à la story écrites en Gherkin français ; l'un des deux au moins existe. ; La story est une tranche qu'une seule session peut planifier et terminer, et chaque critère est vérifiable sans avoir écrit le code. ; Chaque hypothèse est tranchée avec l'utilisateur ou gardée comme une décision étiquetée `[hypothèse]`. ; La checklist est validée.
  - Raison : confirmé par coordinateur
  - Décidé par : coordinateur
- **d4** · 2026-10-23 · Verdict global : excellent. Troisième revue de spécification, story inchangée : critères req-069#ac1 à ac4 cités et décidables, dépendance à sty-065 juste, une tranche ; aucun constat.
  - Raison : Toutes les dimensions tiennent, aucun constat.
  - Remplace : sty-066#d2
  - Décidé par : reviewer
- **d5** · 2026-10-23 · Le front de sty-066 satisfait req-069#ac1 à ac4 : TC-sty-066-02 à -05 sont verts au dernier CI et le photon paraît sur la capture du triager. Le plafond de 2 corrections rapides vient des étapes de TC-sty-066-01, écrites sans exécution réelle, dans agf-studio-acceptance, `DesignSteps.java`. (a) `DesignSteps.bannerLogo` : la vérification du photon cherche un `background-color` ou un `svg/img` dans `shell-banner-logo`, alors que le front dessine le photon en `svg.photon`, frère qui suit le logotype, coloré par `fill` ; l'étape doit lire l'élément qui suit le logotype et comparer son `fill` calculé (ou son fond) au token `photon` normalisé, sans affaiblir la comparaison de couleur. (b) `DesignSteps.bannerLinksShown` exige `decision-log-nav-link` dans le bandeau, identifiant que `sc-007` donne à l'entrée de navigation de la page du vault et non au bandeau (`sc-017` ne déclare que `shell-banner`, `shell-banner-logo`, `shell-banner-space`) ; l'étape doit trouver le lien du journal du bandeau par son `href` (qui se termine par `/decisions`), sans identifiant nouveau ni dupliqué. Le front n'est pas modifié pour ces deux points ; le prochain triage corrige les étapes (route test-fix).
  - Raison : Le plafond de corrections rapides a été atteint à cause de deux étapes de test fausses, pas du front : le diagnostic est écrit ici pour que le triager de la relance le lise.
  - Décidé par : coordinateur
- **d6** · 2026-10-23 · La branche de sty-066 n'a pas été fusionnée parce que le commit 22e139cf8459 de agf-studio-acceptance, la correction à la main des deux étapes de TC-sty-066-01 (sty-066#d5), n'avait pas le trailer `AGF-Story: sty-066`. Le CI et la revue de code de sty-066 étaient passés. Le coordinateur a remplacé ce commit sur la branche par `3a1a8f2`, au contenu identique (même arbre), avec les trailers `AGF-Story: sty-066` et `AGF-Feature: ftr-010`, et l'a poussé. Le front et les étapes ne changent pas ; la relance peut fusionner la branche.
  - Raison : Le commit fait à la main n'avait pas les trailers que la fusion exige ; il est remplacé par un commit de même contenu qui les porte.
  - Décidé par : coordinateur
- **d7** · 2026-10-23 · Verdict global : bon (revue du code, tour 1, run code-reviewer-fdd21477) : Réussi : aucun blocker ni major, 1 minor (startWith redondant avec initialValue dans le signal de l'espace). Le bandeau de cp12 (logotype et photon, espace en label, liens navy, lien courant en ink souligné, filet line, contenu de 1200 px centré) se retrouve sur les cinq captures, et aucune faille de sécurité n'a été relevée.
  - Raison : Every cited criterion and every story-only check has been verified, or an accepted exception is recorded as a decision. | The story is never reshaped to a newer template once `done`.
  - Décidé par : reviewer
- **d8** · 2026-10-23 · Passage au statut done confirmé : Chaque critère cité et chaque vérification propre à la story a été vérifié, ou une exception acceptée est enregistrée dans une décision. ; La story n'est jamais remise au goût d'un template plus récent une fois `done`.
  - Raison : confirmé par reviewer
  - Décidé par : reviewer

## Questions ouvertes

## Trace

- 2026-10-23 · sandbox-product-20261023t005900z-ftr-010-build-sty-066/build-6 · agf-studio-acceptance@9e2745f1ac5f2b10ec5352a799fe7a009c6530e5, agf-studio-front@d545c39f465f9e80826153ce58efb7510950a104 · build passed, unit passed, contract skipped, accessibility passed, acceptance failed
- 2026-10-23 · sandbox-product-20261023t064336z-ftr-010-build-sty-066/build-6 · agf-studio-front@a6b458b73a5ec5254a40c74bfeb0de46290dce75 · build passed, unit passed, contract skipped, accessibility passed, acceptance passed
- 2026-10-23 · sandbox-product-20261023t073215z-ftr-010-build-sty-066/build-5 · agf-studio-acceptance@faa56c728e44d66556876f782149c83484a60403 · build passed, unit passed, contract skipped, accessibility passed, acceptance passed
