---
id: sc-007
type: screen
title: "Journal des décisions"
status: draft
template_version: 1
journeys: [jrn-008]
prototype: null
---

# sc-007 · Journal des décisions

## Rôle

Lire les décisions et les questions du vault, du plus récent au plus ancien, chacune avec l'artefact dont elle vient (`req-026`)

## Accès depuis

La navigation du vault `[hypothèse]`

## États

| ID | État | Traitement |
|---|---|---|
| st1 | Journal vide | Message d'état « Le journal des décisions est vide. » (`req-026#ac4`) |
| st2 | Vault sans artefact | Message d'état « Le journal des décisions est vide. » (`req-026#ac4`) |

## Éléments et identifiants de test

| Élément | data-testid |
|---|---|
| Liste du journal des décisions | `decision-log-list` |
| Une entrée du journal | `decision-log-entry` |
| Date d'une entrée | `decision-log-entry-date` |
| Texte d'une entrée | `decision-log-entry-text` |
| Rôle d'une entrée | `decision-log-entry-role` |
| État ou raison d'une entrée | `decision-log-entry-state` |
| Artefact d'origine d'une entrée | `decision-log-entry-origin-artifact` |
| Mention de la décision remplacée | `decision-log-entry-replaces` |
| Message de journal vide | `decision-log-empty-message` |
