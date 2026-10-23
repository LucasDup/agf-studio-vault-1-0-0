---
id: sty-069
type: story
title: "L'aperçu ouvre sur trois tuiles pleine largeur et le statut se choisit par sa pastille"
status: ready
template_version: 4
requirements: [req-070, req-072]
depends_on: [sty-065, sty-066, sty-067, sty-068]
role: builder
repositories: [agf-studio-front]
---

# sty-069 · L'aperçu ouvre sur trois tuiles pleine largeur et le statut se choisit par sa pastille

## Description

Le product owner ouvre l'aperçu d'un espace sur trois tuiles de chiffres, lit le décompte par type en pastilles et filtre la liste en cliquant la pastille d'un statut.

## Critères d'acceptation

- `req-072#ac1 « Les trois tuiles ouvrent l'écran »`
- `req-072#ac2 « Le décompte par type, en pastilles »`
- `req-072#ac3 « Le statut se choisit par sa pastille »`
- `req-072#ac4 « Lever le choix »`
- `req-072#ac5 « Un espace sans artefact »`
- `req-070#ac1 « La même pastille partout »`
- `req-070#ac4 « Un seul composant »`

## Limites

- À ne pas modifier : les groupes « en cours », « prévu » et « en vigueur » et leur compte (`req-030`) ; les identifiants de test des écrans déjà livrés (`sc-003`).

## Références

- ftr-010 — « Terminé quand » 5
- design#cp15, design#d9
- experience#d11 — « Aperçu du vault »

## Décisions

- **d2** · 2026-10-23 · [déclaré] sty-069 cite aussi req-070#ac1 et req-070#ac4 (la même pastille dans l'aperçu, la liste, les liens et la comparaison ; un seul composant) et ajoute req-070 à ses requirements : elle est la dernière story à mettre la pastille dans un écran, après sty-067 dont elle dépend.
  - Raison : Correction du constat élevé de la revue de spécification sur sty-067 (sty-067#d1, ftr-010#d7) : ces deux critères ne peuvent passer qu'une fois le décompte de l'aperçu écrit en pastilles, ce que fait req-072#ac2 ici.
  - Décidé par : business analyst
- **d3** · 2026-10-22 · Verdict global : bon. Seconde revue de spécification après sty-069#d2 : req-072#ac1 à ac5, req-070#ac1 et req-070#ac4 cités et décidables ; la dépendance à sty-067 rend req-070#ac1 et ac4 vérifiables à la fin de la story, les quatre écrans portant alors la pastille. Constats moyens : le clavier des pastilles de statut et la conservation du choix, reportés au découpage par ftr-010#d3, n'ont toujours aucune vérification propre à la story ; le scénario de req-070#ac1 lit une ligne de la liste à plat, que sty-070 replie ensuite, et ftr-010#d1 ne couvre pas req-070 : dire dans les limites que ce scénario ouvre le groupe du type une fois sty-070 livrée.
  - Raison : Aucun constat élevé ni critique ; deux constats moyens.
  - Remplace : sty-069#d1
  - Décidé par : reviewer
_1 décision remplacée, voir l'historique._

- **d4** · 2026-10-23 · Passage au statut ready confirmé pour les stories de ftr-010 : Le titre dit ce qui existe ou fonctionne une fois la story terminée, et la description tient en une phrase. ; Le champ `requirements` n'est pas vide, ou la description dit pourquoi la story ne concerne que la livraison (migration, drapeau, mise en place). ; Les critères d'acceptation sont cités sous la forme `req-<nnn>#acN` (ils se résolvent dans les requirements liés, aucun n'est copié) ou sont des vérifications propres à la story écrites en Gherkin français ; l'un des deux au moins existe. ; La story est une tranche qu'une seule session peut planifier et terminer, et chaque critère est vérifiable sans avoir écrit le code. ; Chaque hypothèse est tranchée avec l'utilisateur ou gardée comme une décision étiquetée `[hypothèse]`. ; La checklist est validée.
  - Raison : confirmé par coordinateur
  - Décidé par : coordinateur
