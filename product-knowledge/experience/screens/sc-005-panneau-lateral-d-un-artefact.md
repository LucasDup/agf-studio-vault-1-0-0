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

## Éléments et identifiants de test

| Élément | data-testid |
|---|---|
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
