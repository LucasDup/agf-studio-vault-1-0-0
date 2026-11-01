---
id: sty-103
type: story
title: "Le runtime reprend une opération durable sans double effet ni ancien propriétaire actif"
status: draft
template_version: 4
requirements: [req-089]
depends_on: [sty-100, sty-101]
role: builder
repositories: [agf-studio-back, agf-studio-front]
---

# sty-103 · Le runtime reprend une opération durable sans double effet ni ancien propriétaire actif

## Description

Une reprise après panne restaure la phase prouvée de la conversation et rend une perte ou une publication inconnue explicite à l'utilisateur.

## Critères d'acceptation

- `req-089#ac1` « Le travail approuvé est retrouvé »
- `req-089#ac2` « Une publication impossible est visible »
- `req-089#ac3` « Une ancienne session ne reprend pas les écritures »

1. **Fenêtres de panne exercées** (`sty-103#c1`)
   **Étant donné** des arrêts réels avant et après intention, commit, push de branche et push main
   **Quand** le backend ou l'auxiliaire redémarre
   **Alors** les cas nommés dans le rapport retrouvent les mêmes intentions et SHA sans second commit ni publication annoncée sans preuve

2. **Clôture avant reprise** (`sty-103#c2`)
   **Étant donné** un CLI et un auxiliaire de l'ancienne génération encore présents
   **Quand** le backend reprend
   **Alors** il arrête le CLI puis clôt l'auxiliaire avant tout nouvel effet ; sans preuve de fence aucun nouveau propriétaire n'écrit

3. **Reprise auxiliaire fermée** (`sty-103#c3`)
   **Étant donné** un auxiliaire arrêté dont les volumes subsistent
   **Quand** il redémarre
   **Alors** aucun clone ni ordre hors fence ne précède la clôture, puis pending-push est prouvé avant wip

4. **Perte visible** (`sty-103#c4`)
   **Étant donné** un pod disparu ou une preuve distante impossible
   **Quand** l'utilisateur consulte sa conversation
   **Alors** perdue et unknown sont distincts, aucun clone vide ne remplace le travail et aucune fusion concurrente ne contourne unknown

## Limites

- Le profil éphémère et ses consommateurs v1 gardent leur comportement ; aucun enabler n'active seul le profil complet.

## Références

- interface git-auxiliary (`git-auxiliary.yaml`) — fence, status, resume, push et save-wip
- interface conversations (`conversations-v2.json`) — reprise et opérations
- adr-024, adr-025
- sc-010, sc-016
