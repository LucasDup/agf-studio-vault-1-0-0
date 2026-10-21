---
id: factura-api
type: repository
title: "factura-api"
status: active
template_version: 1
kind: back end, API
---

# factura-api · factura-api

## Contenu

Les modules métier, les adaptateurs et le contrat OpenAPI de l'API publique.

## Pile

- Node.js et TypeScript
- Fastify
- PostgreSQL

## Contrats

- `factura-api:openapi/factura.yaml` : API publique de Factura
- `factura-api:src/adapters/queue/schemas/email-a-envoyer.json` : message `email.a-envoyer`
- `factura-api:src/modules/export-comptable/format.md` : format d'export comptable

## Intégration continue

- `ci/build` : compile et empaquette l'API
- `ci/unit` : lance les tests unitaires
- `ci/contract` : vérifie les contrats ci-dessus

## Tests

- `npm test` : tests unitaires de chaque module
- `npm run test:contract` : tests de contrat de l'API et des messages
