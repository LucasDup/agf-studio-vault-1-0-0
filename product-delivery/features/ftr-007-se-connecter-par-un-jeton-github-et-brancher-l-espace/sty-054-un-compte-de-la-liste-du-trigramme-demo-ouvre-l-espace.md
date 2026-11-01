---
id: sty-054
type: story
title: "Un compte de la liste du trigramme démo ouvre l'espace démo, les autres comptes en sont refusés"
status: draft
template_version: 4
requirements: [req-042]
depends_on: [sty-047, sty-048, sty-051]
role: builder
repositories: [agf-studio-back, agf-studio-front]
---

# sty-054 · Un compte de la liste du trigramme démo ouvre l'espace démo, les autres comptes en sont refusés

## Description

Un membre connecté voit et ouvre l'espace démo si son login est dans la liste de la configuration du poste, et lit qu'il faut demander l'accès sinon (`req-042`).

## Critères d'acceptation

- `req-042#ac1` « Seuls les espaces habilités sont visibles »
- `req-042#ac2` « L'accès direct à un espace non habilité est refusé »
- `req-042#ac3` « Aucune habilitation »
- `req-042#ac4` « Le login se compare sans tenir compte de la casse »
- `req-042#ac5` « Une habilitation retirée prend effet à la requête suivante »
- `req-042#ac6` « Un vault sans espace est fermé »

1. **Seul le trigramme démo a une liste de comptes** (`sty-054#c1`)
   **Étant donné** un poste dont la configuration allume la connexion et déclare une liste de comptes pour un trigramme autre que « démo »
   **Quand** le back end démarre
   **Alors** il refuse de démarrer
   **Et** le message nomme le trigramme refusé

## Limites

- À ne pas modifier : l'ouverture directe de l'espace déclaré, connexion éteinte (ftr-005).
- À ne pas modifier : la connexion et la fermeture de la session (sty-051 à sty-053).

## Références

- adr-064 — la liste de logins de la configuration tient lieu d'appartenance à l'organisation sur le poste
- adr-087 — la configuration du poste fait foi pour les espaces, relue à chaque contrôle d'accès (la version locale suit encore la règle remplacée telle qu'écrite : ARCHITECTURE.md, Écarts)
- contrat spaces (`spaces.yaml`) — liste des espaces du compte connecté
- contrat session (`session.yaml`) — codes 401 et 403 sous `/api/v1/vaults` et `/api/v1/spaces`
- `sc-011`, `sc-011#st5`
- prd#d41 — le trigramme démo est le seul espace du poste

## Décisions

- **d1** · 2026-10-22 · Verdict global : bon — req-042#ac1 à ac6 cités, liste relue à chaque contrôle d'accès (adr-087), refus de démarrer pour un autre trigramme que démo vérifiable, codes 401 et 403 du contrat session nommés.
  - Raison : Revue de conception du reviewer de ftr-007.
  - Décidé par : reviewer
