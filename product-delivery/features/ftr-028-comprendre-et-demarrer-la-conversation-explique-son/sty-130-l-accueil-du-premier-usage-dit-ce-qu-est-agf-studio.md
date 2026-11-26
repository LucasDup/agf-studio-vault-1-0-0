---
id: sty-130
type: story
title: "L'accueil du premier usage dit ce qu'est agf-studio et propose les gestes pour commencer"
status: done
template_version: 1
requirements: [req-103]
depends_on: [sty-129]
role: builder
repositories: [agf-studio-front]
---

# sty-130 · L'accueil du premier usage dit ce qu'est agf-studio et propose les gestes pour commencer

## Description

Cette story ajoute en tête de l'accueil un bloc de bienvenue qui dit en quelques lignes ce qu'est agf-studio et ce que contient le vault, et propose les gestes dont la cible existe, le premier étant le prochain pas du vault, vers req-103 ; le masquage et le retour au bloc sont dans la story suivante.

## Critères d'acceptation

- `req-103#ac1` « Le bloc dit ce qu'est le produit et ce que contient le vault »
- `req-103#ac2` « Trois gestes, le premier calculé sur l'état du vault »
- `req-103#ac3` « Sans question ouverte, le premier geste suit le vault »
- `req-103#ac4` « Un vault vide »
- `req-103#ac5` « Un viewer n'a pas le geste de conversation »
- `req-103#ac7` « Afficher le bloc ne bloque rien et n'envoie rien »
- `req-103#ac8` « Un geste sans cible est omis »

## À préserver

- À ne pas modifier : la reprise du travail et son calcul (`req-082`), et la progression de l'espace (`req-047`).
- À ne pas modifier : le guide de mise en route en quatre étapes de `ftr-004`, que le bloc précède sans le refaire.
- Le front choisit les gestes d'après l'état que le vault donne (question à reprendre, PRD présent, rôle de la personne) ; il n'en invente aucun.

## Références

- sc-002#st6 — premier usage ; sc-002#st7 — sans question à reprendre ; sc-002#st8 — vault vide ; sc-002#st9 — viewer
- sc-002 — identifiants `vault-home-welcome`, `vault-home-welcome-intro`, `vault-home-welcome-step`
- ftr-028#d3 — l'accueil du premier usage précède le guide de `ftr-004`
- ftr-028#d6 — les trois gestes concilient « trois premiers gestes » et « un prochain pas »
- `agf-studio-front:src/app/artifacts/vault-overview.component.html` — accueil, qui commence aujourd'hui par la reprise du travail
- `agf-studio-front:src/app/artifacts/resumption.service.ts` — invitation de reprise qui fournit le premier geste
- `agf-studio-front:src/app/artifacts/vault-overview.service.ts` — compte du vault pour le texte du bloc

## Décisions

- **d1** · 2026-11-05 · Passage au statut ready confirmé pour les stories de ftr-028 : Le titre dit ce qui existe ou fonctionne une fois la story terminée, et la description tient en une phrase. ; Le champ `requirements` n'est pas vide, ou la description dit pourquoi la story ne concerne que la livraison (migration, drapeau, mise en place). ; Les critères d'acceptation sont cités sous la forme `req-<nnn>#acN` (ils se résolvent dans les requirements liés, aucun n'est copié) ou sont des vérifications propres à la story écrites en Gherkin français ; l'un des deux au moins existe. ; La story est une tranche qu'une seule session peut planifier et terminer, et chaque critère est vérifiable sans avoir écrit le code. ; Chaque hypothèse est tranchée avec l'utilisateur ou gardée comme une décision étiquetée `[hypothèse]`. ; La checklist est validée.
  - Raison : confirmé par analyst (délégation du product owner, 2026-11-05)
  - Décidé par : analyst (délégation du product owner, 2026-11-05)
- **d2** · 2026-11-06 · Preuves et exceptions pour le passage à done. [observé] Front (agf-studio-front, commits 857716a et bd0b8ed, fusionnés en 24b241d) : req-103#ac1, #ac2, #ac3, #ac4, #ac5, #ac7 et #ac8 prouvés dans vault-welcome.component.spec.ts, avec un test d'intégration dans vault-page.component.spec.ts (le bloc est placé au-dessus de vault-home-resume-section, sans requête supplémentaire). Portes sur main après la fusion : profil compact 1481 tests, profil large 13, ci/lint 0, ci/build 0 (bundle initial 1,01 Mo). Revue indépendante R9 : fusionner, aucun P0 ni P1. Conception : nouveau composant app-vault-welcome ; jeton WELCOME_ROLE (src/app/welcome-role.ts, app.config.ts) parce que artifacts/ ne peut pas importer session/ ; l'étape « Commencer une conversation » donne le focus à #home-message ou émet l'évènement open-conversation existant (l'unique « Ouvrir la conversation » de bug-005 est gardé) ; les textes produit (titre « Bienvenue dans agf-studio », introduction, étapes) sont dans le rapport 12-sty-130.md, pour le designer UX. Exceptions acceptées [déclaré] : (R9 P2) quand aucun rôle n'est connu, l'étape de conversation reste (ouverture sûre pour ac5), sans test ; [hypothèse] la présence du PRD est un type `prd` d'effectif supérieur à zéro dans l'aperçu, non vérifiée contre un back-end qui tourne ; le bloc ne s'affiche qu'une fois la reprise réglée (P3).
  - Raison : Passage à done après fusion de front 24b241d sur main, après revue indépendante R9.
  - Décidé par : analyst (délégation du product owner, 2026-11-06)
- **d3** · 2026-11-06 · Passage au statut done confirmé : Chaque critère cité et chaque vérification propre à la story a été vérifié, ou une exception acceptée est enregistrée dans une décision. ; La story n'est jamais remise au goût d'un template plus récent une fois `done`.
  - Raison : confirmé par analyst (délégation du product owner, 2026-11-06)
  - Décidé par : analyst (délégation du product owner, 2026-11-06)
