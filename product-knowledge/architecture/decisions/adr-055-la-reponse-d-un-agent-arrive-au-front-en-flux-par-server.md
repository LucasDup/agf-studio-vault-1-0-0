---
id: adr-055
type: adr
title: "La réponse d'un agent arrive au front en flux, par Server-Sent Events sur une route de la conversation ; le reste de l'API reste en requête-réponse"
status: superseded
template_version: 1
kind: decision
supersedes: null
---

# adr-055 · La réponse d'un agent arrive au front en flux, par Server-Sent Events sur une route de la conversation ; le reste de l'API reste en requête-réponse

## Porte sur

cap-super-agent

## Empêche

Une conversation qui attend la fin de la réponse pour l'afficher, contre req-039, ou une seconde pile de transport (WebSocket) pour une seule route.

## Règle

La route conversation-stream envoie en text/event-stream les événements de la session (début, fragment de texte, appel d'outil résumé, changements proposés, fin, erreur), un événement par ligne JSON ; les autres routes (créer une conversation, envoyer un message, relire, « OK », interrompre, lister) gardent l'enveloppe { data } et problem+json ; Cache-Control: no-store sur le flux ; le flux se reprend à partir du dernier événement reçu.

## Pourquoi

req-039 (retour en 1 s, début de réponse en 10 s) et experience sc-010 (réponse au fil de l'eau) ; SSE suffit à un flux descendant et passe les proxys HTTP de l'entreprise sans règle nouvelle [hypothèse] ; WebSocket écarté pour cette raison. Décidé avec le product owner d'agf-studio le 2026-10-20.

## Depuis

2026-10-20

## Décidé par

Architect, avec le product owner d'agf-studio
