---
id: sty-070
type: story
title: "La liste des artefacts montre un groupe replié par type, qui s'ouvre au clic ou au clavier"
status: done
template_version: 1
requirements: [req-073]
depends_on: [sty-065, sty-067, sty-069]
role: builder
repositories: [agf-studio-front]
---

# sty-070 · La liste des artefacts montre un groupe replié par type, qui s'ouvre au clic ou au clavier

## Description

Le product owner lit la liste d'un espace en groupes repliés par type, ouvre celui qui l'intéresse et retrouve pour chaque artefact son type, son titre, son ID, sa pastille et son fichier source.

## Critères d'acceptation

- `req-073#ac1` « Les groupes sont repliés à l'ouverture »
- `req-073#ac2` « Ouvrir et replier un groupe »
- `req-073#ac3` « Une ligne d'artefact »
- `req-073#ac4` « Survol et focus d'une ligne »
- `req-073#ac5` « Un statut choisi réduit la liste »

## À préserver

- À ne pas modifier : le tri, le contenu et l'ouverture d'un artefact depuis une ligne (`req-015`, `req-016`, `req-019`) ; les identifiants de test de `sc-003`.
- Les critères de `req-015`, `req-016` et `req-030` qui lisent une ligne s'entendent sur les lignes d'un groupe ouvert (`ftr-010#d1`).

## Références

- ftr-010 — « Terminé quand » 5 ; ftr-010#d1
- design#cp3, design#cp30, design#d12
- experience#d18 — « Ligne d'artefact »

## Décisions

_2 décisions remplacées, voir l'historique._

- **d3** · 2026-10-23 · Passage au statut ready confirmé pour les stories de ftr-010 : Le titre dit ce qui existe ou fonctionne une fois la story terminée, et la description tient en une phrase. ; Le champ `requirements` n'est pas vide, ou la description dit pourquoi la story ne concerne que la livraison (migration, drapeau, mise en place). ; Les critères d'acceptation sont cités sous la forme `req-<nnn>#acN` (ils se résolvent dans les requirements liés, aucun n'est copié) ou sont des vérifications propres à la story écrites en Gherkin français ; l'un des deux au moins existe. ; La story est une tranche qu'une seule session peut planifier et terminer, et chaque critère est vérifiable sans avoir écrit le code. ; Chaque hypothèse est tranchée avec l'utilisateur ou gardée comme une décision étiquetée `[hypothèse]`. ; La checklist est validée.
  - Raison : confirmé par coordinateur
  - Décidé par : coordinateur
- **d4** · 2026-10-23 · Verdict global : bon. Troisième revue de spécification, story inchangée : critères req-073#ac1 à ac5 cités et décidables, dépendance à sty-069 justifiée par req-073#ac5. Constat moyen toujours ouvert : les groupes repliés font échouer les scénarios existants de req-015#ac1, ac2, ac4, req-016#ac1, req-030#ac2 et celui de req-070#ac1 tant qu'ils n'ouvrent pas le groupe ; ftr-010#d10 les confie au testeur, mais les limites de la story ne nomment pas req-070#ac1.
  - Raison : Aucun constat élevé ; un risque de régression des tests existants, avec un responsable désormais nommé par ftr-010#d10.
  - Remplace : sty-070#d2
  - Décidé par : reviewer
- **d5** · 2026-10-23 · Verdict global : bon (revue du code, tour 1, run code-reviewer-87829fba) : Réussi : aucun blocker ni major ; 3 minors (choix d'ouverture gardés d'un statut à l'autre, aria-controls vers un id absent quand le groupe est replié, test « survol » qui ne vérifie ni survol ni fond). Les huit captures sont conformes à cp3 et à experience#d18 ; les écarts possibles à cp30 (chevron, graisse du type) ne fondent aucun retour car cp30 est une [hypothèse].
  - Raison : Every cited criterion and every story-only check has been verified, or an accepted exception is recorded as a decision. | The story is never reshaped to a newer template once `done`.
  - Décidé par : reviewer
- **d6** · 2026-10-23 · Passage au statut done confirmé : Chaque critère cité et chaque vérification propre à la story a été vérifié, ou une exception acceptée est enregistrée dans une décision. ; La story n'est jamais remise au goût d'un template plus récent une fois `done`.
  - Raison : confirmé par reviewer
  - Décidé par : reviewer

## Trace

- 2026-10-23 · sandbox-product-20261023t073215z-ftr-010-build-sty-070/build-5 · agf-studio-acceptance@9176dca699a82f9d912763c761bf682179e30204, agf-studio-front@bda6f40b90cca5cb54854048290f920016961526 · build passed, unit passed, contract skipped, accessibility passed, acceptance passed
