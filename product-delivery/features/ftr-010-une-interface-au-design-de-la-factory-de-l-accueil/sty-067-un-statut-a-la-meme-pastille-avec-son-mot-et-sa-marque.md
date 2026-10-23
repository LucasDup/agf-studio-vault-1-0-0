---
id: sty-067
type: story
title: "Un statut a la même pastille, avec son mot et sa marque, dans tous les écrans"
status: ready
template_version: 4
requirements: [req-070]
depends_on: [sty-065]
role: builder
repositories: [agf-studio-front]
---

# sty-067 · Un statut a la même pastille, avec son mot et sa marque, dans tous les écrans

## Description

Le product owner lit un statut sous la même pastille, avec son mot et la marque de sa famille, dans la liste, les liens et la comparaison de deux versions ; la pastille est un composant unique que les autres stories de la feature reprennent, l'aperçu avec sty-069.

## Critères d'acceptation

- `req-070#ac2 « La marque de chaque famille »`
- `req-070#ac3 « Un statut qui n'est dans aucune famille »`

## Limites

- À ne pas modifier : le code couleur par statut de `req-017` ; les identifiants de test des écrans déjà livrés (`sc-003`) ; le décompte par type de l'aperçu, que sty-069 écrit en pastilles (`req-070#ac1` et `req-070#ac4` sont vérifiés par sty-069, quand les quatre écrans portent la pastille).

## Références

- ftr-010 — « Terminé quand » 3
- design#cp1 — « Familles de pastilles »
- agf-studio-front:src/app/artifacts — la pastille y existe en deux versions (audit `src-009`)

## Décisions

- **d3** · 2026-10-23 · [déclaré] La pastille du décompte par type de l'aperçu n'est plus portée par sty-067 : elle l'est par sty-069 (req-072#ac2). sty-067 ne cite plus req-070#ac1 ni req-070#ac4, qui demandent la même pastille dans l'aperçu, la liste, les liens et la comparaison ; elles sont citées par sty-069, qui dépend de sty-067 et finit quand les quatre écrans portent la pastille. sty-067 garde req-070#ac2 et req-070#ac3.
  - Raison : Le constat élevé de la revue de spécification (sty-067#d1, ftr-010#d7) restait ouvert : la décision d2 faisait écrire la pastille du décompte par sty-067, alors que req-072#ac2 de sty-069 la demande aussi et que le décompte reste en texte brut (src-009) jusqu'à sty-069. Le constat se corrige sur les stories et non dans req-070. La méthode cite les critères d'un requirement en entier (agf-ticket, references/ticket.md) : il n'y a pas de livraison partielle d'un critère, donc les deux critères changent de story.
  - Remplace : sty-067#d2
  - Décidé par : business analyst
_2 décisions remplacées, voir l'historique._

- **d4** · 2026-10-22 · Verdict global : bon. Seconde revue de spécification après sty-067#d3 : le constat élevé de sty-067#d1 est corrigé, la story ne cite plus que req-070#ac2 et req-070#ac3, qui ne nomment aucun écran et se vérifient à sa fin ; une tranche finissable seule. Constat moyen toujours ouvert : le statut absent ou illisible, reporté au découpage par ftr-010#d3, n'a aucune vérification dans la story. Constat faible : la description promet la pastille dans la liste, les liens et la comparaison sans critère de la story qui le vérifie ; c'est req-070#ac1 de sty-069 qui le vérifie.
  - Raison : Aucun constat élevé ni critique ; une lacune de cas moyenne.
  - Remplace : sty-067#d1
  - Décidé par : reviewer
- **d5** · 2026-10-23 · Passage au statut ready confirmé pour les stories de ftr-010 : Le titre dit ce qui existe ou fonctionne une fois la story terminée, et la description tient en une phrase. ; Le champ `requirements` n'est pas vide, ou la description dit pourquoi la story ne concerne que la livraison (migration, drapeau, mise en place). ; Les critères d'acceptation sont cités sous la forme `req-<nnn>#acN` (ils se résolvent dans les requirements liés, aucun n'est copié) ou sont des vérifications propres à la story écrites en Gherkin français ; l'un des deux au moins existe. ; La story est une tranche qu'une seule session peut planifier et terminer, et chaque critère est vérifiable sans avoir écrit le code. ; Chaque hypothèse est tranchée avec l'utilisateur ou gardée comme une décision étiquetée `[hypothèse]`. ; La checklist est validée.
  - Raison : confirmé par coordinateur
  - Décidé par : coordinateur
