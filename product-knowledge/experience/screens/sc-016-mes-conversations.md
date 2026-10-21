---
id: sc-016
type: screen
title: "Mes conversations"
status: draft
template_version: 1
journeys: [jrn-013]
prototype: null
---

# sc-016 · Mes conversations

## Rôle

Lister ses conversations en cours et abandonnées sans « OK », et en reprendre une tant que sa branche est gardée, 7 jours (`jrn-013#d2`)

## Accès depuis

La conversation en page entière (sc-010)

## États

| ID | État | Traitement |
|---|---|---|
| st1 | Aucune conversation | La phrase « Aucune conversation pour l'instant. » `[hypothèse]` |
| st2 | Conversation abandonnée | La ligne montre l'état « abandonnée » et la date jusqu'à laquelle elle est gardée, 7 jours après son abandon ; passé cette date, la conversation ne peut plus être reprise (`jrn-013#d2`) |

## Éléments et identifiants de test

| Élément | data-testid |
|---|---|
| Liste des conversations | `conversation-list` |
| Une conversation | `conversation-list-row` |
| État d'une conversation | `conversation-list-row-state` |
| Message sans conversation | `conversation-list-empty-message` |
