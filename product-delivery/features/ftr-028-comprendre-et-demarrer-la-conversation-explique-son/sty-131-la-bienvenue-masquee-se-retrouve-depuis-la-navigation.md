---
id: sty-131
type: story
title: "La bienvenue masquée se retrouve depuis la navigation"
status: in-progress
template_version: 4
requirements: [req-103]
depends_on: [sty-130]
role: builder
repositories: [agf-studio-front]
---

# sty-131 · La bienvenue masquée se retrouve depuis la navigation

## Description

Cette story laisse masquer le bloc de bienvenue, retient ce choix dans le navigateur de la personne pour l'espace, et le fait retrouver par le lien « Bienvenue » de la navigation, vers req-103.

## Critères d'acceptation

- `req-103#ac6` « Masqué, puis retrouvé »

## Limites

- À ne pas modifier : le contenu du bloc et ses gestes, posés par la story précédente.
- Aucune écriture dans le vault ni dans le back end pour retenir le masquage : la mémoire est propre au navigateur et à l'espace (`prd#d54`).

## Références

- sc-002#st10 — bienvenue masquée ; sc-017#st21 — bienvenue retrouvée
- sc-002 — identifiant `vault-home-welcome-dismiss` ; sc-017 — identifiant `shell-welcome-link`
- ftr-028#d15 — « première fois » mémorisée par navigateur et par espace, un stockage bloqué revient à une première fois
- req-103#d1 — rechargement après le lien « Bienvenue »
- `agf-studio-front:src/app/workspace/workspace.component.html` — navigation de l'espace, où le lien est ajouté

## Décisions

- **d1** · 2026-11-05 · Passage au statut ready confirmé pour les stories de ftr-028 : Le titre dit ce qui existe ou fonctionne une fois la story terminée, et la description tient en une phrase. ; Le champ `requirements` n'est pas vide, ou la description dit pourquoi la story ne concerne que la livraison (migration, drapeau, mise en place). ; Les critères d'acceptation sont cités sous la forme `req-<nnn>#acN` (ils se résolvent dans les requirements liés, aucun n'est copié) ou sont des vérifications propres à la story écrites en Gherkin français ; l'un des deux au moins existe. ; La story est une tranche qu'une seule session peut planifier et terminer, et chaque critère est vérifiable sans avoir écrit le code. ; Chaque hypothèse est tranchée avec l'utilisateur ou gardée comme une décision étiquetée `[hypothèse]`. ; La checklist est validée.
  - Raison : confirmé par analyst (délégation du product owner, 2026-11-05)
  - Décidé par : analyst (délégation du product owner, 2026-11-05)
