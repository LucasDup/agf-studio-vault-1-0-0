---
id: sty-069
type: story
title: "L'aperçu ouvre sur trois tuiles pleine largeur et le statut se choisit par sa pastille"
status: done
template_version: 1
requirements: [req-070, req-072]
depends_on: [sty-065, sty-066, sty-067, sty-068]
role: builder
repositories: [agf-studio-front]
---

# sty-069 · L'aperçu ouvre sur trois tuiles pleine largeur et le statut se choisit par sa pastille

## Description

Le product owner ouvre l'aperçu d'un espace sur trois tuiles de chiffres, lit le décompte par type en pastilles et filtre la liste en cliquant la pastille d'un statut.

## Critères d'acceptation

- `req-072#ac1` « Les trois tuiles ouvrent l'écran »
- `req-072#ac2` « Le décompte par type, en pastilles »
- `req-072#ac3` « Le statut se choisit par sa pastille »
- `req-072#ac4` « Lever le choix »
- `req-072#ac5` « Un espace sans artefact »
- `req-070#ac1` « La même pastille partout »
- `req-070#ac4` « Un seul composant »

## À préserver

- À ne pas modifier : les groupes « en cours », « prévu » et « en vigueur » et leur compte (`req-030`) ; les identifiants de test des écrans déjà livrés (`sc-003`).

## Références

- ftr-010 — « Terminé quand » 5
- design#cp15, design#d9
- experience#d11 — « Aperçu du vault »

## Décisions

- **d2** · 2026-10-23 · [déclaré] sty-069 cite aussi req-070#ac1 et req-070#ac4 (la même pastille dans l'aperçu, la liste, les liens et la comparaison ; un seul composant) et ajoute req-070 à ses requirements : elle est la dernière story à mettre la pastille dans un écran, après sty-067 dont elle dépend.
  - Raison : Correction du constat élevé de la revue de spécification sur sty-067 (sty-067#d1, ftr-010#d7) : ces deux critères ne peuvent passer qu'une fois le décompte de l'aperçu écrit en pastilles, ce que fait req-072#ac2 ici.
  - Décidé par : business analyst
_2 décisions remplacées, voir l'historique._

- **d4** · 2026-10-23 · Passage au statut ready confirmé pour les stories de ftr-010 : Le titre dit ce qui existe ou fonctionne une fois la story terminée, et la description tient en une phrase. ; Le champ `requirements` n'est pas vide, ou la description dit pourquoi la story ne concerne que la livraison (migration, drapeau, mise en place). ; Les critères d'acceptation sont cités sous la forme `req-<nnn>#acN` (ils se résolvent dans les requirements liés, aucun n'est copié) ou sont des vérifications propres à la story écrites en Gherkin français ; l'un des deux au moins existe. ; La story est une tranche qu'une seule session peut planifier et terminer, et chaque critère est vérifiable sans avoir écrit le code. ; Chaque hypothèse est tranchée avec l'utilisateur ou gardée comme une décision étiquetée `[hypothèse]`. ; La checklist est validée.
  - Raison : confirmé par coordinateur
  - Décidé par : coordinateur
- **d5** · 2026-10-23 · Verdict global : bon. Troisième revue de spécification, story inchangée depuis sty-069#d3 : req-072#ac1 à ac5, req-070#ac1 et req-070#ac4 cités et décidables, vérifiables à sa fin grâce à la dépendance à sty-067. Constats moyens toujours ouverts : le clavier des pastilles de statut et la conservation du choix, reportés par ftr-010#d3, n'ont aucune vérification (acceptés avec risque par ftr-010#d10) ; le scénario de req-070#ac1 lit une ligne de la liste à plat que sty-070 replie, et ftr-010#d1 ne couvre pas req-070 : dire dans les limites que ce scénario ouvre le groupe du type une fois sty-070 livrée.
  - Raison : Aucun constat élevé ni critique ; deux constats moyens.
  - Remplace : sty-069#d3
  - Décidé par : reviewer
- **d6** · 2026-10-23 · Verdict global : bon (revue du code, tour 1, run code-reviewer-e65a5301) : Réussi : 0 blocker, 0 major, 2 minors (tuiles en trois colonnes fixes sans repli à 320 px ; le nom de groupe « Lister les artefacts d'un statut » a disparu avec l'ancienne rangée de boutons). Les captures de l'aperçu montrent ce que demandent req-072#ac1 à ac5 et req-070#ac1 : trois tuiles pleine largeur, des pastilles suivies de leur compte en mono, un contour ink d'un pixel sur la pastille pressée et aucune seconde rangée de boutons.
  - Raison : Every cited criterion and every story-only check has been verified, or an accepted exception is recorded as a decision. | The story is never reshaped to a newer template once `done`.
  - Décidé par : reviewer
- **d7** · 2026-10-23 · Passage au statut done confirmé : Chaque critère cité et chaque vérification propre à la story a été vérifié, ou une exception acceptée est enregistrée dans une décision. ; La story n'est jamais remise au goût d'un template plus récent une fois `done`.
  - Raison : confirmé par reviewer
  - Décidé par : reviewer

## Trace

- 2026-10-23 · sandbox-product-20261023t073215z-ftr-010-build-sty-069/build-5 · agf-studio-acceptance@f4b563d56caca2c279b18dc4daa03fc9b1d51005, agf-studio-front@3bba72d41653f2fde7934b687f4aa2d298270ebc · build passed, unit passed, contract skipped, accessibility passed, acceptance passed
