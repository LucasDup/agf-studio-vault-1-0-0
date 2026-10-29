---
id: sty-077
type: story
title: "Lire les explications de la méthode installée"
status: draft
template_version: 4
requirements: [req-083]
depends_on: [sty-073]
role: builder
repositories: [agf-studio-back, agf-studio-front]
---

# sty-077 · Lire les explications de la méthode installée

## Description

Permettre de comprendre les agents, les cycles et la personnalisation de la méthode réellement installée dans l'espace.

## Critères d'acceptation

- `req-083#ac1` — Comprendre le rôle d'un agent.
- `req-083#ac2` — Comprendre le cycle d'un artefact.
- `req-083#ac3` — Comprendre la personnalisation.
- `req-083#ac4` — Expliquer la méthode installée.

### c1 · Source indisponible

```gherkin
Étant donné une définition absente, illisible ou incohérente
Quand la rubrique est ouverte
Alors elle indique son indisponibilité et propose Réessayer sans contenu générique ni configuration brute
```

## Limites

Les critères des requirements restent entiers. Cette story ne vaut ni acceptation de la feature ni preuve de ses autres tranches. Les décisions de navigation et de reprise déjà acceptées restent applicables.

## Références

- sc-017
- ftr-011 — contrat method-help.yaml
