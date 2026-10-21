---
id: sc-009
type: screen
title: "Repositories liés"
status: draft
template_version: 1
journeys: [jrn-012]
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
