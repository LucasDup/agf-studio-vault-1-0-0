---
id: sty-059
type: story
title: "Le contrat decision-log est ajouté au contrat de l'API"
status: draft
template_version: 4
requirements: []
depends_on: []
role: builder
repositories: [agf-studio-back]
---

# sty-059 · Le contrat decision-log est ajouté au contrat de l'API

## Description

Story de livraison seule : elle applique l'évolution compatible du contrat `decision-log` de `ftr-006` dans le contrat de l'API du back end, pour que le back end et le front l'implémentent à partir du même texte ; aucun critère de requirement n'est cité, le comportement vient des stories qui en dépendent.

## Critères d'acceptation

1. **La route du journal est décrite** (`sty-059#c1`)
   **Étant donné** le contrat de l'API du back end sans la route du journal des décisions d'un vault
   **Quand** l'évolution du contrat `decision-log` est appliquée
   **Alors** le contrat décrit la route de lecture des décisions d'un vault et l'erreur du schéma Problem
   **Et** le contrat reste valide et les routes existantes ne changent pas
2. **Une ligne du journal porte tous ses champs** (`sty-059#c2`)
   **Étant donné** le contrat appliqué
   **Quand** on lit la description d'une ligne du journal
   **Alors** la ligne porte l'artefact d'origine, la date, le texte, le rôle, l'état de question ou la raison d'historique, la décision remplacée, la destination d'une question déplacée et l'indication d'une origine introuvable
   **Et** la date et le rôle peuvent manquer

## Limites

- À ne pas modifier : les routes `artifact-history` et `artifact-diff` et leur comportement.

## Références

- contrat `decision-log` (`decision-log.yaml`) — route de lecture du journal des décisions d'un vault
- `adr-034` — lecture du journal
- `adr-058` — schéma Problem pour les erreurs
- `agf-studio-back:contracts/openapi.yaml` — le contrat de l'API à compléter
