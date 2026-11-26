---
id: sty-129
type: story
title: "Chaque ID cité sur l'accueil est accompagné du titre de son artefact"
status: done
template_version: 1
requirements: [req-106]
depends_on: []
role: builder
repositories: [agf-studio-front]
---

# sty-129 · Chaque ID cité sur l'accueil est accompagné du titre de son artefact

## Description

Cette story écrit à côté de chaque ID cité dans une invitation de l'accueil le titre de son artefact, lu dans le catalogue du vault déjà servi par la liste des artefacts, et laisse seul l'ID inconnu ou au titre illisible, vers req-106.

## Critères d'acceptation

- `req-106#ac1` « Une invitation à reprendre nomme son artefact »
- `req-106#ac2` « Une question citée nomme l'artefact qu'elle bloque »
- `req-106#ac3` « Un ID inconnu reste un ID »
- `req-106#ac4` « Un ID connu au titre illisible reste un ID lié »

## À préserver

- À ne pas modifier : la sélection des invitations, leur ordre et leur ouverture (`req-082`).
- À ne pas modifier : les IDs cités dans le corps d'un artefact ou d'une conversation (`req-018`, `req-081`).
- Le titre est celui de l'artefact tel que le catalogue le donne, jamais réécrit ni complété.

## Références

- sc-002#st12 — ID cité, titre connu ou non ; identifiants `vault-home-ref-id`, `vault-home-ref-title`
- prd#d54 — le titre est celui de l'artefact, lu dans le catalogue de la méthode
- `agf-studio-front:src/app/artifacts/vault-overview.component.html` — invitation de reprise qui écrit aujourd'hui le titre de la question seul
- `agf-studio-front:src/app/artifacts/resumption.service.ts` — invitations lues, avec le texte de la question qui cite les IDs
- `agf-studio-front:src/app/artifacts/artifact-hyperlinks.ts` — reconnaissance existante d'un ID dans un texte
- `agf-studio-front:src/app/artifacts/artifact-list.service.ts` — catalogue des artefacts avec leur titre

## Décisions

- **d1** · 2026-11-05 · Passage au statut ready confirmé pour les stories de ftr-028 : Le titre dit ce qui existe ou fonctionne une fois la story terminée, et la description tient en une phrase. ; Le champ `requirements` n'est pas vide, ou la description dit pourquoi la story ne concerne que la livraison (migration, drapeau, mise en place). ; Les critères d'acceptation sont cités sous la forme `req-<nnn>#acN` (ils se résolvent dans les requirements liés, aucun n'est copié) ou sont des vérifications propres à la story écrites en Gherkin français ; l'un des deux au moins existe. ; La story est une tranche qu'une seule session peut planifier et terminer, et chaque critère est vérifiable sans avoir écrit le code. ; Chaque hypothèse est tranchée avec l'utilisateur ou gardée comme une décision étiquetée `[hypothèse]`. ; La checklist est validée.
  - Raison : confirmé par analyst (délégation du product owner, 2026-11-05)
  - Décidé par : analyst (délégation du product owner, 2026-11-05)
- **d2** · 2026-11-05 · Le maximumError du budget de bundle initial du front passe de 1 Mo à 1,5 Mo, l'avertissement à 500 kB étant gardé. [déclaré] Le 1 Mo est le défaut du squelette Angular et aucune exigence ne l'enregistre ; la branche de sty-129 le dépassait de 301 octets. Commit front 00e466b sur main.
  - Raison : Décision du product owner, 2026-11-05.
  - Décidé par : analyst (décision du product owner, 2026-11-05)
- **d3** · 2026-11-05 · req-106#ac3 s'applique à l'id de l'invitation elle-même : un id inconnu dans le texte de la question n'est pas montré, car la grammaire d'ids existante ne reconnaît que les clés du catalogue et aucune seconde grammaire n'est écrite. [déclaré] Accepté tel que construit, au designer UX de confirmer ou d'étendre plus tard.
  - Raison : Décision du product owner, 2026-11-05.
  - Décidé par : analyst (décision du product owner, 2026-11-05)
- **d4** · 2026-11-05 · Preuves et exceptions pour le passage à done. [observé] Front (agf-studio-front, commit c11e4a0, fusionné en 9d2f70f) : req-106#ac1 à #ac4 prouvés chacun par un test pur dans src/app/artifacts/artifact-hyperlinks.spec.ts et par un test de composant dans resumption.component.spec.ts. Portes sur main après la fusion : profil compact `TOTAL: 1455 SUCCESS`, profil large `TOTAL: 13 SUCCESS`, ci/lint 0, ci/build 0 (bundle initial sous le budget relevé à 1,5 Mo, voir la décision précédente) ; sur la branche, ci/build dépassait le budget de 1 Mo de 301 octets. Revue indépendante R4 : fusionner, aucun P0 ni P1. Exceptions acceptées [déclaré] : aucun test pour un échec de lecture du catalogue (les ids s'affichent alors seuls, sans lien, à la lecture) ni pour un `<` dans un titre (interpolation seule) ; l'id s'affiche sans lien jusqu'à l'arrivée du catalogue ; `.refs` n'a aucun style.
  - Raison : Passage à done après fusion de front 9d2f70f sur main, après revue indépendante.
  - Décidé par : analyst (délégation du product owner, 2026-11-05)
- **d5** · 2026-11-05 · Passage au statut done confirmé : Chaque critère cité et chaque vérification propre à la story a été vérifié, ou une exception acceptée est enregistrée dans une décision. ; La story n'est jamais remise au goût d'un template plus récent une fois `done`.
  - Raison : confirmé par analyst (délégation du product owner, 2026-11-05)
  - Décidé par : analyst (délégation du product owner, 2026-11-05)
