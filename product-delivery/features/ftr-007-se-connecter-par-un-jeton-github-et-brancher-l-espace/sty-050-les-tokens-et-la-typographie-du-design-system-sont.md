---
id: sty-050
type: story
title: "Les tokens et la typographie du design system sont installés dans le front"
status: draft
template_version: 4
requirements: []
depends_on: []
role: builder
repositories: [agf-studio-front]
---

# sty-050 · Les tokens et la typographie du design system sont installés dans le front

## Description

Story de livraison sans requirement propre : elle installe dans les styles globaux du front les tokens et la typographie du design system, que les écrans de connexion et d'administration de l'espace emploient `[hypothèse]` ; elle est sans objet si une autre feature les a déjà livrés.

## Critères d'acceptation

1. **Les tokens du design system sont dans les styles globaux** (`sty-050#c1`)
   **Étant donné** les styles globaux du front
   **Quand** une page du front est ouverte
   **Alors** les couleurs, les espacements et les filets du design system sont disponibles sous le nom que leur donne le design, sans préfixe `--`
   **Et** aucun écran existant ne change d'apparence de façon visible
2. **La typographie du design system est servie par le front** (`sty-050#c2`)
   **Étant donné** les polices du design system
   **Quand** une page du front est ouverte
   **Alors** les titres, la lecture et les identifiants s'affichent dans les trois familles prévues
   **Et** les polices viennent du front, sans appel à un site extérieur
3. **Le front se construit** (`sty-050#c3`)
   **Étant donné** le front avec les tokens et les polices
   **Quand** la construction du front est lancée
   **Alors** elle réussit

## Limites

- À ne pas modifier : les écrans déjà livrés (liste, page, liens, historique, repositories liés).

## Références

- adr-001 — le design system remplace Angular Material par étapes
- design#d1 — le design system « Agentic Factory » est le socle
- `agf-studio-front:src/styles.css` — les styles globaux, sans fichier de tokens ni polices à ce jour (écart d'adr-001 dans l'architecture)

## Décisions

- **d1** · 2026-10-22 · Verdict global : bon — story de fondation du front, critères vérifiables (tokens, trois familles de polices servies localement, construction) ; la question sty-050#q1 (clone absent) reste ouverte, non bloquante.
  - Raison : Revue de conception du reviewer de ftr-007.
  - Décidé par : reviewer

## Questions ouvertes

- **q1** · 2026-10-22 · open · Le clone local de agf-studio-front est absent du vault : ses styles globaux portent-ils déjà les tokens et les polices du design system (écart d'adr-001 : aucun fichier de tokens à ce jour) ? [hypothèse] : non, la story les installe ; si une autre feature les a livrés, la story est sans objet.
  - Posée par : exécution headless
  - Responsable : business analyst
  - Bloquante : non
