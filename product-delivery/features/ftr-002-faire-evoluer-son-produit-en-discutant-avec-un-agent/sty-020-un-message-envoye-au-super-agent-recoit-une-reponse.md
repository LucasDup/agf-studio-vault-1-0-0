---
id: sty-020
type: story
title: "Un message envoyé au super agent reçoit une réponse d'un Copilot CLI lancé dans un conteneur de session"
status: draft
template_version: 3
requirements: [req-029, req-056]
depends_on: [sty-017, sty-018]
role: builder
repositories: [agf-studio-back, agf-studio-front]
---

# sty-020 · Un message envoyé au super agent reçoit une réponse d'un Copilot CLI lancé dans un conteneur de session

## Description

Un product owner ou un business analyst ouvre une conversation, envoie un message et voit la réponse du super agent arriver au fil de l'eau ; c'est la tranche traceur, qui traverse l'écran de conversation, l'API, le flux et le conteneur de session piloté par le Copilot SDK, vers `req-029` et `req-056`.

## Critères d'acceptation

- `req-029#ac2` — un message simple reçoit une réponse ; l'écran peut rester minimal, la mise en page à côté de l'artefact est livrée par sty-027
- `req-056` — les points (1), (2) et (4) du seuil ; le point (3), l'écriture par un skill, est livré par sty-022, et l'échec d'ouverture de session par sty-021

1. **Chaque conversation a son propre conteneur, avec son seul worktree** (`sty-020#c1`)
   **Étant donné** deux conversations ouvertes dans l'espace
   **Quand** les deux sessions tournent
   **Alors** chaque session est un Copilot CLI dans un conteneur distinct
   **Et** chaque conteneur ne monte que le worktree de sa conversation
2. **Le conteneur ne reçoit aucun secret du back end** (`sty-020#c2`)
   **Étant donné** une session ouverte
   **Quand** l'environnement du conteneur est lu
   **Alors** il ne contient ni la clé de chiffrement du back end ni un jeton GitLab
3. **La session démarre sur le super agent du vault** (`sty-020#c3`)
   **Étant donné** un vault de test qui contient les agents et les skills d'agf-method
   **Quand** une conversation s'ouvre
   **Alors** la session est ouverte avec le seul agent super agent, sans sélecteur d'agent dans l'écran
4. **La réponse s'affiche au fil de l'eau** (`sty-020#c4`)
   **Étant donné** une conversation ouverte
   **Quand** le super agent répond
   **Alors** les fragments de la réponse apparaissent dans la conversation avant la fin de la réponse

## Limites

- À ne pas modifier : les fichiers du vault, que le code d'agf-studio n'écrit jamais.

## Références

- adr-046 — un conteneur par session d'agent
- adr-055 — la réponse arrive en flux
- adr-056 — la session démarre sur le super agent
- adr-053 — le profil local, sans connexion
- contrat conversations (`conversations.yaml`) — création d'une conversation et envoi d'un message
- contrat conversation-stream (`conversations.yaml`) — flux des événements
- `sc-010`
- spk-001 — le harnais prouvé

## Questions ouvertes

## Décisions

- **d1** · 2026-10-21 · The title says what exists or works when the story is done, and the description is one sentence.
  - Raison : Revue de spécification de ftr-002 (ftr-002#d6) : ligne de gate confirmée par le rôle reviewer.
  - Décidé par : reviewer
- **d2** · 2026-10-21 · `requirements` is not empty, or the description says why the story is delivery-only (migration, flag, set-up).
  - Raison : Revue de spécification de ftr-002 (ftr-002#d6) : ligne de gate confirmée par le rôle reviewer.
  - Décidé par : reviewer
- **d3** · 2026-10-21 · Acceptance criteria are cited as `req-<nnn>#acN` (they resolve in the linked requirements, none is copied) or are story-only checks written in French Gherkin; at least one of the two exists.
  - Raison : Revue de spécification de ftr-002 (ftr-002#d6) : ligne de gate confirmée par le rôle reviewer.
  - Décidé par : reviewer
- **d4** · 2026-10-21 · Each assumption is an open question offered to the user; no blocking question is open; every reference resolves.
  - Raison : Revue de spécification de ftr-002 (ftr-002#d6) : ligne de gate confirmée par le rôle reviewer.
  - Décidé par : reviewer
- **d5** · 2026-10-23 · Verdict global : faible — revue de spécification de ftr-002 (ftr-002#d23) : aucun critère ne fait passer le jeton Copilot, lu dans COPILOT_GITHUB_TOKEN, au conteneur de session par son entrée standard, exigé avant la construction par ftr-002#d18 (critique) ; les conséquences de ftr-002#d17 manquent : setCliUrl vers un CLI serveur en conteneur, règle headless en instruction de session, contrôle du fichier écrit et de check.py (élevé) ; le partage des points de req-056 avec sty-022 ne suit pas la numérotation de ftr-002#d17 (moyen) ; adr-053 est cité au lieu d'adr-065 (faible).
  - Raison : Revue de spécification de l'usine, exécution headless par le rôle reviewer, le 2026-10-23.
  - Décidé par : reviewer
