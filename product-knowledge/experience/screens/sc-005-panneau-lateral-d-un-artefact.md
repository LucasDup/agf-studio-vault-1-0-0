---
id: sc-005
type: screen
title: "Panneau latéral d'un artefact"
status: draft
template_version: 1
journeys: [jrn-007, jrn-008]
prototype: null
---

# sc-005 · Panneau latéral d'un artefact

## Rôle

Voir les liens sortants et entrants et le graphe local

## Accès depuis

À côté de la page d'un artefact (sc-004)

## États

| ID | État | Traitement |
|---|---|---|
| st1 | Aucun lien sortant | La phrase « Cet artefact n'a aucun lien sortant. » (`req-020#ac2`) |
| st2 | Aucun lien entrant | La phrase « Aucun artefact ne pointe vers celui-ci. » (`req-021#ac3`) |
| st3 | Lien vers un ID absent du vault | L'ID s'affiche marqué « introuvable », à côté des liens qui se résolvent (`req-020#ac3`), et le graphe local montre un point « introuvable » relié à l'artefact (`req-022#ac4`) `[hypothèse]` |
| st4 | Artefact sans lien | Le graphe local montre un seul point, l'artefact lui-même (`req-022#ac3`) |
| st5 | Liens indisponibles | Quand la lecture des liens échoue ou dépasse le délai, le graphe local dit « Les liens de cet artefact sont indisponibles pour le moment. » `[hypothèse]` pour la phrase, sans montrer un graphe réduit au seul point de l'artefact ; le corps de la page de l'artefact reste affiché (`req-022#ac6`) |
| st6 | Point introuvable choisi | La page de l'artefact reste affichée, et un message dit « L'artefact <ID> est introuvable dans le vault. », avec l'ID du point choisi `[hypothèse]` pour la phrase (`req-022#ac10`) |

## Éléments et identifiants de test

| Élément | data-testid |
|---|---|
| Panneau des liens, à côté de la colonne de lecture | `artifact-links-panel` |
| Liste des liens sortants | `artifact-links-outgoing` |
| Liste des liens entrants | `artifact-links-incoming` |
| Une ligne de lien | `artifact-links-item` |
| ID d'une ligne de lien | `artifact-links-item-id` |
| Titre d'une ligne de lien | `artifact-links-item-title` |
| Statut d'une ligne de lien | `artifact-links-item-status` |
| Lien marqué introuvable | `artifact-links-missing-link` |
| Message d'absence de lien sortant | `artifact-links-outgoing-empty-message` |
| Message d'absence de lien entrant | `artifact-links-incoming-empty-message` |
| Graphe local | `artifact-local-graph` |
| Nœud du graphe local | `artifact-local-graph-node` |
| Trait du graphe local, porteur de son sens : `data-source` donne l'ID de l'artefact qui cite, `data-target` l'ID de l'artefact cité | `artifact-local-graph-edge` |
| Message de liens indisponibles du graphe local | `artifact-local-graph-unavailable-message` |
| Message d'un point introuvable choisi | `artifact-local-graph-missing-message` |

## Décisions

- **d1** · 2026-10-23 · Le trait du graphe local a un identifiant de test, `artifact-local-graph-edge`, un par trait. Le sens du lien se lit sur le trait par deux attributs : `data-source` porte l'ID de l'artefact qui cite et `data-target` l'ID de l'artefact cité. Pour req-022#ac1, un trait relie A à B quand `data-source` vaut l'ID de A et `data-target` celui de B, et un trait relie C à A quand `data-source` vaut l'ID de C et `data-target` celui de A.
  - Raison : L'étape tester de sty-061 n'avait aucun repère pour asserter les traits de req-022#ac1 (« dans le sens du lien ») : le catalogue ne donnait que les nœuds (sty-061#q2). Un seul identifiant avec deux attributs évite un identifiant par sens. Unicité vérifiée sur tous les écrans par `links.py testids`.
  - Décidé par : UX designer
- **d2** · 2026-10-23 · Le panneau des liens, que la page d'un artefact place à côté de sa colonne de lecture, a un identifiant de test, `artifact-links-panel` ; il contient les listes de liens sortants et entrants et le graphe local, qui gardent les leurs.
  - Raison : Le juge de test de ftr-010 a marqué à clarifier req-074#ac3 et req-074#ac4, dont les scénarios mesurent le panneau entier (req-074#ac3). Les deux listes déclarées en sont des parties, pas le panneau.
  - Décidé par : UX designer
