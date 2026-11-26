---
id: sty-123
type: story
title: "Le front accepte toute cause de la découverte des capacités de conversation"
status: done
template_version: 1
requirements: []
depends_on: []
role: builder
repositories: [agf-studio-front]
---

# sty-123 · Le front accepte toute cause de la découverte des capacités de conversation

## Description

Cette story de livraison applique côté front l'évolution compatible de l'interface conversations : la lecture de la découverte accepte toute valeur de `reason`, ou son absence, pour qu'une cause ajoutée plus tard par le back end ne fasse pas échouer la lecture ; elle ne cite aucun critère de requirement, qui sont ceux de la story du panneau.

## Critères d'acceptation

1. **Une cause nouvelle ou absente ne fait pas échouer la lecture** (`sty-123#c1`)
   **Étant donné** une découverte des capacités de conversation qui répond `activation` `unavailable` avec une valeur de `reason` que le front ne connaît pas, ou sans `reason`
   **Quand** le front lit la découverte
   **Alors** la lecture réussit et la cause est celle d'une cause inconnue
   **Et** elle n'est pas traitée comme une découverte en échec
2. **Les causes connues et les refus de forme restent tenus** (`sty-123#c2`)
   **Étant donné** une découverte qui répond `reason` `runtime-disabled` ou `activation-incomplete`, ou `reason` nul
   **Quand** le front lit la découverte
   **Alors** il retient la valeur telle que le back end l'écrit
   **Mais** une découverte `ready` qui porte une cause, ou dont `mode` ou `activation` est hors des valeurs déclarées, reste refusée comme avant
3. **Le contrat du back end n'est pas modifié** (`sty-123#c3`)
   **Étant donné** le fichier de contrat des conversations du back end
   **Quand** cette story est livrée
   **Alors** aucune opération, aucun schéma ni aucune valeur du fichier n'a changé
   **Et** le front traite `dependency-unavailable` comme une cause inconnue, et son retrait du contrat revient à `sty-124` (`ftr-028#d20`)

## À préserver

- À ne pas modifier : le texte et les éléments du panneau d'indisponibilité, qui appartiennent à la story du panneau.
- À ne pas modifier : la lecture des autres champs de la découverte (`mode`, `activation`) et des autres routes de conversation.

## Références

- ftr-028 — interface conversations (`conversations-v2.json`), schéma Capabilities, champ `reason`
- ftr-028#d11 — point de conception 3 : le front rejette aujourd'hui toute valeur hors des trois déclarées
- ftr-028#d20 — `dependency-unavailable` retirée du contrat par sty-124 ; le front la traite comme une cause inconnue
- architecture#d119 — une cause est une observation du back end, jamais un texte du front
- `agf-studio-front:src/app/runtime/runtime-model.ts` — validation actuelle de `reason` dans la lecture de la découverte

## Décisions

- **d1** · 2026-11-05 · [déclaré] La story est alignée sur ftr-028#d20 : les critères sty-123#c2 et sty-123#c3 ne citent plus `dependency-unavailable` comme valeur déclarée, le front la traite comme une cause inconnue, et son retrait du contrat revient à sty-124.
  - Raison : ftr-028#d20 demande à l'analyste de reprendre les stories draft ; le retrait de la valeur est porté par sty-124 et suit sty-123 (ftr-028#d11, point 4).
  - Décidé par : analyst
- **d2** · 2026-11-05 · Passage au statut ready confirmé pour les stories de ftr-028 : Le titre dit ce qui existe ou fonctionne une fois la story terminée, et la description tient en une phrase. ; Le champ `requirements` n'est pas vide, ou la description dit pourquoi la story ne concerne que la livraison (migration, drapeau, mise en place). ; Les critères d'acceptation sont cités sous la forme `req-<nnn>#acN` (ils se résolvent dans les requirements liés, aucun n'est copié) ou sont des vérifications propres à la story écrites en Gherkin français ; l'un des deux au moins existe. ; La story est une tranche qu'une seule session peut planifier et terminer, et chaque critère est vérifiable sans avoir écrit le code. ; Chaque hypothèse est tranchée avec l'utilisateur ou gardée comme une décision étiquetée `[hypothèse]`. ; La checklist est validée.
  - Raison : confirmé par analyst (délégation du product owner, 2026-11-05)
  - Décidé par : analyst (délégation du product owner, 2026-11-05)
- **d3** · 2026-11-05 · Preuves et exceptions pour le passage à done. [observé] Front (agf-studio-front, commit d849466, fusionné sur main par --no-ff en d8cb8e6) : c1 et c2 prouvés par deux tests de src/app/runtime/runtime-client.spec.ts qui citent sty-123#c1 et sty-123#c2 (valeur inconnue acceptée, `reason` absente normalisée à `null`, un nombre toujours refusé, `ready` avec une cause refusé, les deux valeurs connues et `null` gardées telles quelles) ; c3 par le diff (`git diff --stat 8a78296..d849466` ne liste que runtime-model.ts et runtime-client.spec.ts). Portes de la branche : profil compact `Executed 1432 of 1432 SUCCESS`, ci/lint 0, ci/build 0. Revue indépendante R1 : fusionner, 36 lignes modifiées, aucun P0 ni P1. Exception : aucune.
  - Raison : Passage à done après fusion de front d8cb8e6 sur main, après revue indépendante.
  - Décidé par : analyst (délégation du product owner, 2026-11-05)
- **d4** · 2026-11-05 · Passage au statut done confirmé : Chaque critère cité et chaque vérification propre à la story a été vérifié, ou une exception acceptée est enregistrée dans une décision. ; La story n'est jamais remise au goût d'un template plus récent une fois `done`.
  - Raison : confirmé par analyst (délégation du product owner, 2026-11-05)
  - Décidé par : analyst (délégation du product owner, 2026-11-05)
