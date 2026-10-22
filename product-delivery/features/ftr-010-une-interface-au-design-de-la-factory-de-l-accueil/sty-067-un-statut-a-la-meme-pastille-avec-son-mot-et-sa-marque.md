---
id: sty-067
type: story
title: "Un statut a la même pastille, avec son mot et sa marque, dans tous les écrans"
status: draft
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

- **d1** · 2026-10-22 · Verdict global : faible. Revue de spécification, constat élevé : req-070#ac1 et req-070#ac4 demandent la même pastille « dans l'aperçu », or l'aperçu écrit son décompte par type en texte brut (src-009) jusqu'à sty-069 (req-072#ac2), qui dépend de sty-067 ; les deux critères ne peuvent pas passer à la fin de sty-067, la story n'est pas une tranche finissable seule. Correction proposée : faire porter la pastille du décompte de l'aperçu par sty-067 (dire dans sa description qu'elle remplace le texte brut du décompte), ou citer req-070#ac1 et ac4 dans sty-069 et les retirer de sty-067. Constat moyen : le statut absent ou illisible, reporté au découpage par ftr-010#d3, n'a aucune vérification dans la story.
  - Raison : Dimension découpage cassée pour cette story : un critère cité ne peut pas être vérifié quand la story est faite.
  - Décidé par : reviewer
- **d3** · 2026-10-23 · [déclaré] La pastille du décompte par type de l'aperçu n'est plus portée par sty-067 : elle l'est par sty-069 (req-072#ac2). sty-067 ne cite plus req-070#ac1 ni req-070#ac4, qui demandent la même pastille dans l'aperçu, la liste, les liens et la comparaison ; elles sont citées par sty-069, qui dépend de sty-067 et finit quand les quatre écrans portent la pastille. sty-067 garde req-070#ac2 et req-070#ac3.
  - Raison : Le constat élevé de la revue de spécification (sty-067#d1, ftr-010#d7) restait ouvert : la décision d2 faisait écrire la pastille du décompte par sty-067, alors que req-072#ac2 de sty-069 la demande aussi et que le décompte reste en texte brut (src-009) jusqu'à sty-069. Le constat se corrige sur les stories et non dans req-070. La méthode cite les critères d'un requirement en entier (agf-ticket, references/ticket.md) : il n'y a pas de livraison partielle d'un critère, donc les deux critères changent de story.
  - Remplace : sty-067#d2
  - Décidé par : business analyst
_1 décision remplacée, voir l'historique._
