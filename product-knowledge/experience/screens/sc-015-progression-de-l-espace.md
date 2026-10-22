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

Voir la qualité du vault de l'espace : pour chacun des dix types de la connaissance produit, dans l'ordre de la méthode, un compte « faits / total » lu sur les statuts par les scripts d'agf-method, pour donner envie de tout passer au vert jusqu'à « Documentation complète » (`req-047`, `ftr-004#d18`, `jrn-012#d2`) ; elle se met à jour après chaque fusion dans l'espace et à la réouverture de la page, guide et ne bloque rien (`ftr-004#d14`, `ftr-004#d19`) ; ouvrir une conversation sur un type à faire

## Accès depuis

L'accueil de l'espace (sc-002) et la navigation, sur tous les écrans ; à la place du guide quand toutes ses étapes sont faites (sc-012#st12)

## États

| ID | État | Traitement |
|---|---|---|
| st1 | Documentation complète | Chaque type est au vert et « Documentation complète » s'affiche ; rien d'autre ne change, la progression ne bloque rien (`req-047#ac2`, `ftr-004#d14`) |
| st2 | Types faits et à faire | Remplacé par st5 : chaque type montre un compte « faits / total » (`ftr-004#d18`). Ancien traitement : les dix types dans l'ordre de la méthode, chacun marqué fait ou à faire ; « Documentation complète » n'est pas affiché (`req-047#ac1`) |
| st3 | Un seul type manquant | Le type sans artefact est marqué à faire ; « Documentation complète » n'est pas affiché (`req-047#ac3`) |
| st4 | Documentation incomplète | Une conversation avec le super agent s'ouvre et une feature se crée, quel que soit le compte d'un type (`req-047#ac4`, `ftr-004#d14`) ; le bouton d'un type à faire ouvre une conversation sur ce type (`jrn-014#s2`) |
| st5 | Compte par type | Les dix types dans l'ordre de `req-047#ac1` ; chaque ligne montre son compte « faits / total » (« 0/6 », « 30/50 »), ou « PRD complet » pour le PRD ; « Documentation complète » n'est pas affiché tant qu'un type n'est pas au vert (`req-047#ac1`, `ftr-004#d18`) |
| st6 | Artefacts qui ne comptent pas | Un artefact retired ou dropped n'entre ni dans les faits ni dans le total ; un document vivant créé vide est compté à faire (`req-047#ac5`, `ftr-004#d18`) |
| st7 | Progression indisponible | Quand la lecture du vault échoue ou dépasse le délai, message d'état « La progression est indisponible pour le moment. Réessayez dans quelques instants. » `[hypothèse]` pour la phrase ; aucun type n'est marqué à faire (`req-047#ac6`, `ftr-004#d19`) |
| st8 | Fusion faite par un collègue | Après la fusion, la ligne du type concerné compte le nouvel artefact dans la progression que le membre affiche ; la réouverture de la page relit aussi le vault (`req-047#ac7`, `ftr-004#d19`) |
| st9 | Type dont tous les artefacts sont exclus | Un type dont tous les artefacts sont retired ou dropped dit « à faire » ; « Documentation complète » n'est pas affiché (`req-047#ac8`) |
| st10 | Opportunity promoted | Remplacé par st11 : `promoted` est calculé, jamais un statut (`ftr-004#d25`). Ancien traitement : une opportunity promoted compte comme faite : une promoted et une new donnent « 1/2 » (`req-047#ac9`) |
| st11 | Opportunity citée par un requirement | Une opportunity est faite quand un requirement qui n'est pas retired la cite (`promoted_opportunities` de `links.py overview`) : une citée par un requirement proposed, une citée seulement par un requirement retired et une citée par aucun donnent « 1/3 » (`req-047#ac9`, `ftr-004#d25`) |
| st12 | Fusion faite sur un autre poste | Là où le remote du vault se lit, avec son jeton ou avec les credentials git du poste, l'artefact fusionné par un collègue sur un autre poste est compté dans les 60 s qui suivent la fusion, sans action du membre (`req-047#ac7`, `adr-071`) |

## Éléments et identifiants de test

| Élément | data-testid |
|---|---|
| Progression | `space-progress` |
| Un type d'artefact de la progression | `space-progress-type` |
| Mention Documentation complète | `space-progress-complete` |
| Marque fait ou à faire d'un type | `space-progress-type-state` |
| Bouton qui ouvre la conversation d'un type à faire | `space-progress-type-open-button` |
| Compte « faits / total » d'un type | `space-progress-type-count` |
| Message de progression indisponible | `space-progress-unavailable-message` |

## Questions ouvertes

## Décisions

- **d1** · 2026-10-22 · Quand le vault ne se lit pas, la progression dit qu'elle est indisponible et ne marque aucun type à faire (sc-015#st7) ; elle compte l'artefact qu'un collègue vient de fusionner après chaque fusion dans l'espace et à la réouverture de la page (sc-015#st8) ; une conversation et une feature restent possibles quel que soit le compte (sc-015#st4).
  - Raison : ftr-004#d19 et ftr-004#d14, réponses du product owner d'agf-studio du 2026-10-22 ; req-047#ac4, req-047#ac6 et req-047#ac7. La phrase du message reste une [hypothèse].
  - Décidé par : UX designer (agf-ux, séance du product owner d'agf-studio)
- **d2** · 2026-10-22 · La progression montre pour chaque type un compte « faits / total » (sc-015#st5, st6) ; sc-015#st2, cité par sty-039, reste à sa place, marqué « remplacé par st5 ».
  - Raison : ftr-004#d18 (product owner d'agf-studio, 2026-10-22) ; req-047#ac1 et req-047#ac5.
  - Décidé par : UX designer (agf-ux, séance du product owner d'agf-studio)
- **d3** · 2026-10-22 · Une opportunity est faite quand un requirement non retired la cite : sc-015#st10 reste à sa place, marqué « remplacé par st11 » ; st12 dit la fusion d'un autre poste comptée dans les 60 s.
  - Raison : ftr-004#d25 ; req-047#ac7 et req-047#ac9 ; adr-071.
  - Décidé par : UX designer (agf-ux, séance du product owner d'agf-studio)
