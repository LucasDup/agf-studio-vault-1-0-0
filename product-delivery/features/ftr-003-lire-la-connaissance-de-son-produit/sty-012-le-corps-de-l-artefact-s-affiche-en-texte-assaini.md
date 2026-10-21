---
id: sty-012
type: story
title: "Le corps de l'artefact s'affiche en texte assaini"
status: draft
template_version: 3
requirements: [req-018]
depends_on: [sty-010]
role: builder
repositories: [agf-studio-front]
---

# sty-012 · Le corps de l'artefact s'affiche en texte assaini

## Description

Un product owner lit le corps markdown d'un artefact en texte mis en forme, sans les symboles du markdown, et un script ou du HTML actif dans le corps ne s'exécute pas ; le corps arrive déjà dans la réponse de l'artefact, le front le rend et l'assainit [hypothèse : assainissement par le front, `EXPERIENCE.md`].

## Critères d'acceptation

- `req-018#ac1`
- `req-018#ac2`
- `req-018#ac3`
- `req-018#ac4`

## Limites

- À ne pas modifier : le frontmatter de la page, rendu par une autre story.

## Références

- contrat artifact (`artifact.yaml`) — corps markdown
- `ck:7-securite#7-5-securite-frontend-typescript` (`43cd2ce`) — rendu d'un corps markdown sans HTML actif
- `experience#sc4`, `design#cp9`
