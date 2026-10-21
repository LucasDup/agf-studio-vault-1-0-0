---
id: sc-010
type: screen
title: "Conversation avec le super agent"
status: draft
template_version: 1
journeys: [jrn-012, jrn-013, jrn-014]
prototype: null
---

# sc-010 · Conversation avec le super agent

## Rôle

Discuter avec le super agent, qui prend la voix des autres agents (`prd#d34`), à plusieurs membres de l'espace dans la tranche partagée, en panneau à côté de l'artefact ou en page entière ; suivre la réponse au fil de l'eau ; ouvrir la relecture (sc-014)

## Accès depuis

Le bouton de conversation de la navigation ou de la page d'un artefact (sc-004) ; une ligne de sc-016 ; une étape de sc-012 ou de sc-015

## États

| ID | État | Traitement |
|---|---|---|
| st1 | Réponse de l'agent au-delà de 10 s | Phrase « L'agent travaille encore… » et bouton « Interrompre » (`req-039`) |

## Éléments et identifiants de test

| Élément | data-testid |
|---|---|
| Panneau de conversation | `conversation-panel` |
| Bouton panneau ou page entière | `conversation-expand-toggle` |
| Champ de message | `conversation-input` |
| Un message | `conversation-message` |
| Auteur d'un message | `conversation-message-author` |
| Indication que l'agent travaille | `conversation-agent-working` |
| Bouton Interrompre | `conversation-interrupt-button` |
| Bouton Inviter un membre | `conversation-invite-button` |
| Liste des participants | `conversation-participants` |
