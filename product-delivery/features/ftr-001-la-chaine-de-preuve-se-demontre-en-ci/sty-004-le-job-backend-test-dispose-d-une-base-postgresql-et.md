---
id: sty-004
type: story
title: "Le job backend:test dispose d'une base PostgreSQL et d'un service de signature"
status: draft
template_version: 3
requirements: []
depends_on: []
role: devops
repositories: [bmad-ihm]
---

# sty-004 · Le job backend:test dispose d'une base PostgreSQL et d'un service de signature

## Description

Le job `backend:test` démarre une base PostgreSQL et un service de signature pour que les tests d'intégration du journal d'approbations s'exécutent en CI ; c'est une mise en place sans requirement propre, nécessaire pour que les tests de `req-003` et `req-004` soient vus passer dans le pipeline.

## Critères d'acceptation

1. **Les tests d'intégration du journal s'exécutent sur la base du service** (`sty-004#c1`)
   **Étant donné** le pipeline de la branche par défaut, avec une base PostgreSQL et un service de signature démarrés comme services du job
   **Quand** le job `backend:test` s'exécute
   **Alors** les tests d'intégration du journal d'approbations se connectent à la base du service et à son service de signature
   **Et** le rapport du job liste ces tests exécutés, aucun ignoré

## Limites

- À ne pas modifier : les autres jobs du pipeline et le comportement des tests unitaires qui n'ont pas besoin de base.

## Références

- ftr-001 — Hypothèses (le banc de test peut être hébergé par un runner de la CI) et Périmètre
- adr-002 — le journal est chaîné et signé par le service de signature
- `bmad-ihm:.gitlab-ci.yml` — jobs `backend:test` et `e2e:db-image`
- `bmad-ihm:backend/src/test/resources/application.properties` — base de test `bmadihm_test`

## Questions ouvertes

- **q1** · 2026-10-20 · open · La mise en place d'une base et d'un service de signature pour le job backend:test est-elle dans le périmètre de ftr-001 ? [observé] ce job n'a aucun service alors que les tests d'intégration du journal visent une base bmadihm_test ; [hypothèse] ils ne s'exécutent donc pas en CI aujourd'hui, ce qu'un pipeline en échec ou une exécution du job confirmerait. Les deux feature et requirements demandent des tests des échecs du service de signature, sans dire dans quel job ils s'exécutent.
  - Posée par : exécution headless
  - Responsable : responsable produit
  - Bloquante : non
