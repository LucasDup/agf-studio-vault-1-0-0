---
id: sty-131
type: story
title: "La bienvenue masquée se retrouve depuis la navigation"
status: draft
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
