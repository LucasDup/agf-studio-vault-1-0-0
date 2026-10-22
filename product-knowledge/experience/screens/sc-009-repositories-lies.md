---
id: sc-009
type: screen
title: "Repositories liés"
status: draft
template_version: 1
journeys: [jrn-010, jrn-012]
prototype: null
---

# sc-009 · Repositories liés

## Rôle

Lire les seuls repositories liés à l'espace, avec le rôle de chacun (`cap-administration`)

## Accès depuis

La navigation du vault ; le setup guidé (sc-012)

## États

| ID | État | Traitement |
|---|---|---|
| st1 | Aucun repository lié | Message d'état « Aucun repository n'est lié à ce vault. » (`req-027#ac2`) |
| st2 | Repository que l'architecture ne décrit pas | La ligne du repository est listée sans rôle, avec la phrase « L'architecture ne décrit pas ce repository. » `[hypothèse]` pour la phrase ; les autres lignes montrent leur rôle (`req-027#ac6`) |

## Éléments et identifiants de test

| Élément | data-testid |
|---|---|
| Liste des repositories liés | `linked-repositories-list` |
| Un repository lié | `linked-repositories-row` |
| Nom d'un repository lié | `linked-repositories-row-name` |
| Remote d'un repository lié | `linked-repositories-row-remote` |
| Branch d'un repository lié | `linked-repositories-row-branch` |
| Message d'absence de repository | `linked-repositories-empty-message` |
| Rôle d'un repository lié | `linked-repositories-row-role` |
| Mention d'un repository que l'architecture ne décrit pas | `linked-repositories-row-role-missing` |
