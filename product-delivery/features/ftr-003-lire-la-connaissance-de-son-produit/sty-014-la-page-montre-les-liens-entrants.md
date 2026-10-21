---
id: sty-014
type: story
title: "La page montre les liens entrants"
status: draft
template_version: 3
requirements: [req-021]
depends_on: [sty-013]
role: builder
repositories: [agf-studio-back, agf-studio-front]
---

# sty-014 · La page montre les liens entrants

## Description

Un product owner voit, dans le panneau latéral de la page d'un artefact, les artefacts dont un champ de lien pointe vers lui, calculés à la lecture, avec l'ID, le titre et le statut de chacun.

## Critères d'acceptation

- `req-021#ac1`
- `req-021#ac2`
- `req-021#ac3`
- `req-021#ac4`

## Limites

- À ne pas modifier : les liens sortants et le reste de la page, qui s'affichent même quand les liens entrants sont indisponibles.

## Références

- adr-022 — les liens entrants sont ceux de `links.py incoming`
- contrat artifact-links (`artifact-links.yaml`) — liens entrants
- `experience#sc5`, `experience#st9`, `design#cp4`, `design#cp13`
