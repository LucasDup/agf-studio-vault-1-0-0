---
id: sc-015
type: screen
title: "Progression de l'espace"
status: draft
template_version: 1
journeys: [jrn-012, jrn-014]
prototype: null
---

# sc-015 · Progression de l'espace

## Rôle

Voir les types d'artefacts de la connaissance produit faits et à faire, dans l'ordre de la méthode, jusqu'à « documentation complète » (`jrn-012#d1`), et ouvrir le type suivant

## Accès depuis

L'accueil de l'espace (sc-002) et la navigation, sur tous les écrans

## États

| ID | État | Traitement |
|---|---|---|
| st1 | Documentation complète | « Documentation complète » ; rien d'autre ne change, la progression ne bloque rien (`cap-administration#d6`) |
| st2 | Types faits et à faire | Les dix types dans l'ordre de la méthode, chacun marqué fait ou à faire ; « Documentation complète » n'est pas affiché (`req-047#ac1`) |
| st3 | Un seul type manquant | Le type manquant est marqué à faire ; « Documentation complète » n'est pas affiché (`req-047#ac3`) |
| st4 | Documentation incomplète | Un type à faire ouvre une conversation avec le super agent ; une conversation et une feature restent possibles `[hypothèse]` (`req-047`, `ftr-004#q1`) |

## Éléments et identifiants de test

| Élément | data-testid |
|---|---|
| Progression | `space-progress` |
| Un type d'artefact de la progression | `space-progress-type` |
| Mention Documentation complète | `space-progress-complete` |
| Marque fait ou à faire d'un type | `space-progress-type-state` |
| Bouton qui ouvre la conversation d'un type à faire | `space-progress-type-open-button` |

## Questions ouvertes

- **q1** · 2026-10-22 · open · Que montre la progression (sc-015) quand le vault est illisible ou injoignable, et quand voit-on l artefact qu un collègue vient de fusionner ? Tout marquer à faire serait faux (ftr-004#q6) ; aucun état n est inventé ici. Le comportement est aussi à dire par un critère de req-047 pour la conversation et la feature quand un type manque (ftr-004#q1).
  - Posée par : exécution headless
  - Responsable : UX Designer
  - Bloquante : non
