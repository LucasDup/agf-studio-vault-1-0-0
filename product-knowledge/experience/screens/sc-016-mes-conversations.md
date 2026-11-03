---
id: sc-016
type: screen
title: "Mes conversations"
status: draft
template_version: 2
journeys: [jrn-013]
prototype: null
---

# sc-016 · Mes conversations

## Rôle

Lister ses conversations avec l'état de chacune (en cours, en attente de « OK », abandonnée), et reprendre une conversation abandonnée sans « OK » tant que sa rétention de 7 jours n'est pas échue (`req-053`, `jrn-013#d2`)

## Accès depuis

La conversation en page entière (sc-010)

## États

| ID | État | Traitement |
|---|---|---|
| st1 | Aucune conversation | La phrase « Aucune conversation pour l'instant. » `[hypothèse]` |
| st2 | Conversation abandonnée | La ligne montre l'état « abandonnée » et la date jusqu'à laquelle elle est gardée, 7 jours après son abandon ; passé cette date, la conversation ne peut plus être reprise (`jrn-013#d2`) |
| st3 | Rétention échue | Reprendre la conversation est refusé par un message d'état « Cette conversation ne peut plus être reprise. » `[hypothèse]` pour la phrase ; aucun de ses changements n'est fusionné (`req-053#ac3`) |
| st4 | Conversation abandonnée explicitement | Après l'abandon depuis la conversation (sc-010), la ligne montre l'état « abandonnée » ; rien n'est fusionné, et la conversation se reprend tant que sa rétention de 7 jours n'est pas échue (`req-053#ac4`) |

## Éléments et identifiants de test

| Élément | data-testid |
|---|---|
| Liste des conversations | `conversation-list` |
| Une conversation | `conversation-list-row` |
| État d'une conversation | `conversation-list-row-state` |
| Message sans conversation | `conversation-list-empty-message` |
| Message de conversation qui ne peut plus être reprise | `conversation-list-expired-message` |
