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

Le product owner lit un statut sous la même pastille dans l'aperçu, la liste, les liens et la comparaison de deux versions ; dans l'aperçu, la pastille remplace aussi le décompte par type, jusqu'ici écrit en texte brut ; la pastille est un composant unique que les autres stories de la feature reprennent.

## Critères d'acceptation

- `req-070#ac1 « La même pastille partout »`
- `req-070#ac2 « La marque de chaque famille »`
- `req-070#ac3 « Un statut qui n'est dans aucune famille »`
- `req-070#ac4 « Un seul composant »`

## Limites

- À ne pas modifier : le code couleur par statut de `req-017` ; les identifiants de test des écrans déjà livrés (`sc-003`).

## Références

- ftr-010 — « Terminé quand » 3
- design#cp1 — « Familles de pastilles »
- agf-studio-front:src/app/artifacts — la pastille y existe en deux versions (audit `src-009`)

## Décisions

- **d1** · 2026-10-22 · Verdict global : faible. Revue de spécification, constat élevé : req-070#ac1 et req-070#ac4 demandent la même pastille « dans l'aperçu », or l'aperçu écrit son décompte par type en texte brut (src-009) jusqu'à sty-069 (req-072#ac2), qui dépend de sty-067 ; les deux critères ne peuvent pas passer à la fin de sty-067, la story n'est pas une tranche finissable seule. Correction proposée : faire porter la pastille du décompte de l'aperçu par sty-067 (dire dans sa description qu'elle remplace le texte brut du décompte), ou citer req-070#ac1 et ac4 dans sty-069 et les retirer de sty-067. Constat moyen : le statut absent ou illisible, reporté au découpage par ftr-010#d3, n'a aucune vérification dans la story.
  - Raison : Dimension découpage cassée pour cette story : un critère cité ne peut pas être vérifié quand la story est faite.
  - Décidé par : reviewer
- **d2** · 2026-10-22 · [déclaré] Dans l'aperçu, la pastille du décompte par type est portée par sty-067 : elle remplace le texte brut de src-009 ; req-070#ac1 et req-070#ac4 restent cités dans sty-067 (constat de la revue de spécification d1).
  - Raison : Correction du constat élevé de la revue de spécification : req-070#ac1 et ac4 ne pouvaient pas passer à la fin de sty-067 tant que le décompte de l'aperçu restait en texte brut jusqu'à sty-069.
  - Décidé par : analyst
