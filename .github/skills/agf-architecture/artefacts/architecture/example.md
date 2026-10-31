---
type: architecture
title: Architecture de Factura
status: active
template_version: 7
---

# Architecture de Factura

## Paradigme

Monolithe modulaire en architecture hexagonale : chaque capability est un module qui expose un port et cache ses tables ; les adaptateurs (HTTP, base, file de messages, e-mail) ne dépendent que des ports.

| Couche | Emplacement |
|---|---|
| Domaine et traitements métier, un dossier par capability | `factura-api:src/modules/<capability>/` |
| Adaptateurs entrants (HTTP) | `factura-api:src/adapters/http/` |
| Adaptateurs sortants (base, file, e-mail) | `factura-api:src/adapters/` |
| Interface web | `factura-web:src/` |

```mermaid
flowchart LR
  http[Adaptateur HTTP] --> port[Ports des modules]
  port --> dom[Domaine des modules]
  out[Adaptateurs sortants] --> port
  dom -.->|interdit| out
```

## Standards hérités

| Standard | Version | S'applique à | Suivi par |
|---|---|---|---|
| `ck:4-bases-de-donnees-offre-de-service#catalogue-des-technologies-disponibles` | `b2a2840` | Choix de la base de données | Pile technique (PostgreSQL) |
| `ck:7-securite#7-1-architecture-reseau` | `cf85f9f` | Flux entre l'API, la base, la file et le service d'e-mail | non évalué |

## Conventions

| Sujet | Convention |
|---|---|
| Nommage (entités, fichiers, interfaces, événements) | Tables et champs en français sans accent, `snake_case` ; événements `domaine.action-au-passé` ; un module par capability nommé comme elle. |
| Données et formats (identifiants, dates, erreurs, enveloppes) | Identifiants UUID v7 ; dates en UTC au format ISO 8601, converties à l'affichage ; erreurs HTTP au format `application/problem+json`. |
| État et transverse (mutation, erreurs, journalisation, configuration, authentification) | Une facture émise n'est jamais modifiée : on émet un avoir ; journaux JSON sans donnée client ; configuration par variables d'environnement ; authentification par session, un compte appartient à une seule entreprise. |

## Repositories

| Repository | Rôle | Contenu | Intégration continue |
|---|---|---|---|
| factura-api | back end | L'API, les modules métier et les adaptateurs. | `ci/build`, `ci/contract` |
| factura-web | front end | L'interface web en React. | `ci/build` |

## Interfaces

| Interface | Sens | Type | Propriétaire | Emplacement | Version | Authentification | Double de test |
|---|---|---|---|---|---|---|---|
| API publique de Factura | fournie | API | `factura-api` | `factura-api:openapi/factura.yaml` | 1.0 | session | — |
| Message `email.a-envoyer` | fournie | événement | module `cap-relances` | `factura-api:src/adapters/queue/schemas/email-a-envoyer.json` | — | — | — |
| Format d'export comptable | fournie | données | module `cap-export-comptable` | `factura-api:src/modules/export-comptable/format.md` | — | — | — |
| gitlab-api | consommée | API | GitLab | `interfaces/gitlab-api.yaml`, `https://gitlab.example.com/openapi.yaml` | v4 | jeton | sandbox |

## Pile technique

| Nom | Version |
|---|---|
| Node.js | 22 LTS |
| TypeScript | 5.6 |
| PostgreSQL | 16 |
| Fastify | 5 |
| Interface web : React | 18 |

## Structure et déploiement

```mermaid
flowchart TB
  nav[Navigateur] --> web[factura-web]
  web --> api[factura-api]
  api --> db[(PostgreSQL)]
  api --> file[File de messages]
  file --> mail[Adaptateur e-mail]
  mail --> tiers[Service d'e-mail tiers]
```

Trois environnements : développement local, recette et production, chacun avec sa base et sa file ; la recette envoie les e-mails vers une boîte de capture, jamais vers de vrais clients.
L'hébergement est un fournisseur cloud européen ; l'exploitation (sauvegardes, supervision) est décrite dans les non-functional requirements de `cap-nfr`.

## Carte capabilities → architecture

| Capability ou zone | Vit dans | Régie par |
|---|---|---|
| `cap-devis` | `factura-api:src/modules/devis/` | `adr-001`, `adr-002` |
| `cap-facturation` | `factura-api:src/modules/facturation/` | `adr-001`, `adr-002` |
| `cap-relances` | `factura-api:src/modules/relances/` | `adr-001`, `adr-003` |
| `cap-export-comptable` | `factura-api:src/modules/export-comptable/` | `adr-001`, `adr-002`, `adr-004` |

## Écarts

| adr | Composant | Plan de mise en conformité |
|---|---|---|
| `adr-001` | `cap-export-comptable`, qui lit la vue des factures, couvert par l'exception `adr-004` | Créer le port de lecture de `cap-facturation`, puis retirer l'exception. |
| `adr-003` | `cap-relances`, dont l'envoi de relances n'existe pas encore | Livré par `ftr-002`. |

## Reporté

- Découpage en services séparés : le monolithe suffit tant qu'une seule équipe le livre ; à décider si une capability doit monter en charge seule.
- Choix du fournisseur d'e-mail : attend la conclusion de `spk-001`.

## Questions ouvertes

- **q1** · 2026-09-29 · open · Le délai de reprise d'un envoi en échec (`adr-003`) est-il compatible avec le rappel à 7 jours de `req-014` ?
  - Posée par : architecte
  - Responsable : architecte
  - Bloquante : non
