---
id: sty-127
type: story
title: "La liste, la page et l'historique écrivent les types et les statuts avec les mots de la méthode et les expliquent"
status: done
template_version: 1
requirements: [req-105, req-107]
depends_on: [sty-125]
role: builder
repositories: [agf-studio-front]
---

# sty-127 · La liste, la page et l'historique écrivent les types et les statuts avec les mots de la méthode et les expliquent

## Description

Cette story reprend le libellé et le contrôle d'explication de la balle traçante sur la liste des artefacts, la page d'un artefact et son historique, avec la même explication partout, y compris celle d'une transition, vers req-107 et req-105.

## Critères d'acceptation

- `req-107#ac1` « La liste écrit les mots de la méthode et offre leur explication »
- `req-107#ac2` « La page écrit les mêmes mots »
- `req-107#ac3` « La même explication partout »
- `req-107#ac4` « Un statut hors des familles du design garde son mot »
- `req-105#ac3` « L'explication d'une transition dit ce qu'elle demande » — la part livrée est celle de l'historique d'un artefact.

## À préserver

- À ne pas modifier : les couleurs et les familles de la pastille (`req-070`, `req-017`), ni le choix d'un statut par la pastille de l'aperçu.
- À ne pas modifier : le texte et les sources de l'explication, posés par la balle traçante ; cette tranche les affiche, elle ne les réécrit pas.

## Références

- sc-003 — liste : `artifact-list-row`, `artifact-list-row-type`, `artifact-list-row-status`
- sc-004 — page : `artifact-page-tag`, `artifact-page-status-badge` ; historique : `artifact-history-explanation-trigger` (sc-004#d6)
- sc-017#st18 — explication ouverte ; sc-017#st19 — explication indisponible
- ftr-028#d13 — le libellé du statut est le `label` de la méthode ; le type s'écrit comme la méthode l'écrit, l'identifiant du statut est dans le panneau
- prd#d54 — aucune table propre au produit
- req-107#d2 — décision d'alignement des libellés
- `agf-studio-front:src/app/artifacts/artifact-list.component.html` — ligne de la liste
- `agf-studio-front:src/app/artifacts/artifact-page.component.html` — tag et pastille de la page
- `agf-studio-front:src/app/artifacts/artifact-history.component.html` — statut et transition de chaque entrée de l'historique

## Décisions

- **d1** · 2026-11-05 · Passage au statut ready confirmé pour les stories de ftr-028 : Le titre dit ce qui existe ou fonctionne une fois la story terminée, et la description tient en une phrase. ; Le champ `requirements` n'est pas vide, ou la description dit pourquoi la story ne concerne que la livraison (migration, drapeau, mise en place). ; Les critères d'acceptation sont cités sous la forme `req-<nnn>#acN` (ils se résolvent dans les requirements liés, aucun n'est copié) ou sont des vérifications propres à la story écrites en Gherkin français ; l'un des deux au moins existe. ; La story est une tranche qu'une seule session peut planifier et terminer, et chaque critère est vérifiable sans avoir écrit le code. ; Chaque hypothèse est tranchée avec l'utilisateur ou gardée comme une décision étiquetée `[hypothèse]`. ; La checklist est validée.
  - Raison : confirmé par analyst (délégation du product owner, 2026-11-05)
  - Décidé par : analyst (délégation du product owner, 2026-11-05)
- **d2** · 2026-11-06 · Preuves et exceptions pour le passage à done. [observé] Front (agf-studio-front, commits 649ee2b, bb0dacd et 32ac984, fusionnés en 98dc2e7) : req-107#ac1, #ac3 et #ac4 prouvés dans artifact-list.component.spec.ts (l.336, 348, 357 et 368), #ac2 à #ac4 dans artifact-page.component.spec.ts (l.910, 918, 927), req-105#ac3 et req-107#ac3 et #ac4 dans artifact-history.component.spec.ts (l.598, 613, 622), et deux tests de focus « sty-127 (R3 P2) » dans method-explanation.component.spec.ts. Portes sur main après la fusion : profil compact 1467 tests, profil large 13, ci/lint 0, ci/build 0 (bundle initial 1,00 Mo). Revue indépendante R7 : fusionner, aucun P0 ni P1. Conception : les libellés passent par MethodExplanationService.typeLabel et statusLabel (l'id brut quand la méthode ne le connaît pas) ; app-method-explanation reçoit une entrée optionnelle d'identifiant de test pour son déclencheur (artifact-history-explanation-trigger sur le statut cible de la transition) ; ArtifactHistoryComponent reçoit une entrée optionnelle `type` transmise par la page ; aucun contrôle sur les en-têtes de groupe de la liste (ils sont dans un bouton à bascule). Exceptions acceptées [déclaré] : la correction de focus du R3 P2 a retiré l'assertion de retour du focus du test existant de req-105#ac5 (un clic hors du panneau le ferme sans déplacer le focus ; Échap rend toujours le focus), voir la décision de req-105 ; typeLabel et statusLabel sont dupliqués dans vault-overview.component.ts (P3).
  - Raison : Passage à done après fusion de front 98dc2e7 sur main, après revue indépendante R7.
  - Décidé par : analyst (délégation du product owner, 2026-11-06)
- **d3** · 2026-11-06 · Passage au statut done confirmé : Chaque critère cité et chaque vérification propre à la story a été vérifié, ou une exception acceptée est enregistrée dans une décision. ; La story n'est jamais remise au goût d'un template plus récent une fois `done`.
  - Raison : confirmé par analyst (délégation du product owner, 2026-11-06)
  - Décidé par : analyst (délégation du product owner, 2026-11-06)
