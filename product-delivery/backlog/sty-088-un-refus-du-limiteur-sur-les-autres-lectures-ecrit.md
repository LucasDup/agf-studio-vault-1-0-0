---
id: sty-088
type: story
title: "Un refus du limiteur sur les autres lectures écrit une ligne de journal sans pile"
status: draft
template_version: 4
requirements: []
depends_on: []
role: builder
repositories:
  - agf-studio-back
---

# sty-088 · Un refus du limiteur sur les autres lectures écrit une ligne de journal sans pile

## Description

Suite de sty-087 : les lectures de l'historique, des repositories, du journal des décisions, de la vue d'ensemble, de la liste, de l'artefact et du diff passent par le même limiteur et écrivent encore une pile d'erreur à chaque refus ; la story ne concerne que la robustesse de la livraison sous charge, aucun requirement ne décrit ce comportement.

## Critères d'acceptation

1. **Un refus du limiteur écrit au plus une ligne par cause et par seconde, sans pile, sur chacune de ces lectures** (`sty-088#c1`)
   **Étant donné** le limiteur de lectures de la méthode saturé, et cent lectures refusées en une seconde pour la même cause sur l'une des routes historique, repositories, journal des décisions, vue d'ensemble, liste, artefact ou diff
   **Quand** le back end refuse ces lectures par un 503
   **Alors** le journal reçoit au plus une ligne pour cette cause pendant cette seconde, qui nomme la cause
   **Et** cette ligne ne contient aucune pile d'erreur ni aucun jeton

2. **La réponse 503 de chaque route est inchangée** (`sty-088#c2`)
   **Étant donné** une lecture refusée par le limiteur sur l'une de ces routes
   **Quand** le client reçoit la réponse
   **Alors** le statut, l'en-tête `Retry-After`, le code et le corps sont ceux d'avant cette story

3. **Un échec réel de lecture garde sa pile** (`sty-088#c3`)
   **Étant donné** une lecture de l'une de ces routes qui échoue pour une raison qui n'est pas un refus du limiteur
   **Quand** le back end répond 503
   **Alors** le journal garde l'avertissement avec sa pile

## Limites

- À ne pas modifier : les valeurs du limiteur, les échéances et la règle « complet ou indisponible ».
- À ne pas modifier : le mécanisme de journal limité de sty-087, réutilisé tel quel.

## Références

- sty-087 — le mécanisme de journal limité par cause et par seconde, et sa décision de périmètre (sty-087#d3)
- adr-015 — le limiteur unique de lectures de la méthode et ses refus
