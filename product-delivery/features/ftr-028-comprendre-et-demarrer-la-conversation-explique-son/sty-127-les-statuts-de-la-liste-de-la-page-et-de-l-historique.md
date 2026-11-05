---
id: sty-127
type: story
title: "La liste, la page et l'historique écrivent les types et les statuts avec les mots de la méthode et les expliquent"
status: draft
template_version: 4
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

## Limites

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
