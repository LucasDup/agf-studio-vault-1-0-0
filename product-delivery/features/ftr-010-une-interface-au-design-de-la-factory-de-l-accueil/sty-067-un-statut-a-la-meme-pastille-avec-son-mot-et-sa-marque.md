---
id: sty-067
type: story
title: "Un statut a la même pastille, avec son mot et sa marque, dans tous les écrans"
status: done
template_version: 1
requirements: [req-070]
depends_on: [sty-065]
role: builder
repositories: [agf-studio-front]
---

# sty-067 · Un statut a la même pastille, avec son mot et sa marque, dans tous les écrans

## Description

Le product owner lit un statut sous la même pastille, avec son mot et la marque de sa famille, dans la liste, les liens et la comparaison de deux versions ; la pastille est un composant unique que les autres stories de la feature reprennent, l'aperçu avec sty-069.

## Critères d'acceptation

- `req-070#ac2` « La marque de chaque famille »
- `req-070#ac3` « Un statut qui n'est dans aucune famille »

## À préserver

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
_3 décisions remplacées, voir l'historique._

- **d5** · 2026-10-23 · Passage au statut ready confirmé pour les stories de ftr-010 : Le titre dit ce qui existe ou fonctionne une fois la story terminée, et la description tient en une phrase. ; Le champ `requirements` n'est pas vide, ou la description dit pourquoi la story ne concerne que la livraison (migration, drapeau, mise en place). ; Les critères d'acceptation sont cités sous la forme `req-<nnn>#acN` (ils se résolvent dans les requirements liés, aucun n'est copié) ou sont des vérifications propres à la story écrites en Gherkin français ; l'un des deux au moins existe. ; La story est une tranche qu'une seule session peut planifier et terminer, et chaque critère est vérifiable sans avoir écrit le code. ; Chaque hypothèse est tranchée avec l'utilisateur ou gardée comme une décision étiquetée `[hypothèse]`. ; La checklist est validée.
  - Raison : confirmé par coordinateur
  - Décidé par : coordinateur
- **d6** · 2026-10-23 · Verdict global : bon. Troisième revue de spécification, story inchangée depuis sty-067#d4 : req-070#ac2 et req-070#ac3 cités, décidables et vérifiables à sa fin. Constat moyen toujours ouvert, accepté avec risque par ftr-010#d10 : le statut absent ou illisible, reporté par ftr-010#d3, n'a aucune vérification. Constat faible : la description promet la pastille dans la liste, les liens et la comparaison, vérifiée par req-070#ac1 de sty-069.
  - Raison : Aucun constat élevé ni critique ; une lacune de cas moyenne.
  - Remplace : sty-067#d4
  - Décidé par : reviewer
- **d7** · 2026-10-23 · Revue du code : passed au tour 1 (run code-reviewer-b98c83d8) : Validé : aucun retour. La liste reprend le composant unique app-status-badge, dont les règles suivent les familles de pastilles de design#cp1 (req-070#ac2 et #ac3 couverts par le nouveau test), et les cinq captures draft, done, blocked, retired et accepted sont conformes au design.
  - Raison : Every cited criterion and every story-only check has been verified, or an accepted exception is recorded as a decision. | The story is never reshaped to a newer template once `done`.
  - Décidé par : reviewer
- **d8** · 2026-10-23 · Passage au statut done confirmé : Chaque critère cité et chaque vérification propre à la story a été vérifié, ou une exception acceptée est enregistrée dans une décision. ; La story n'est jamais remise au goût d'un template plus récent une fois `done`.
  - Raison : confirmé par reviewer
  - Décidé par : reviewer

## Trace

- 2026-10-23 · sandbox-product-20261023t005900z-ftr-010-build-sty-067/build-6 · agf-studio-acceptance@220c935a29810d3a99c5bb1bf5a8e60dae3bb236, agf-studio-front@7642877114d4f9ec494a2da8e2f9c472604af644 · build passed, unit passed, contract skipped, accessibility passed, acceptance passed
