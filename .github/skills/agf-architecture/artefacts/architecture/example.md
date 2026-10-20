---
type: architecture
title: Architecture de Factura
status: active
template_version: 4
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

## Standards hérités

| Standard | Version | S'applique à | Suivi par |
|---|---|---|---|
| `ck:4-bases-de-donnees-offre-de-service#catalogue-des-technologies-disponibles` | `b2a2840` | Choix de la base de données | Pile technique (PostgreSQL) |
| `ck:7-securite#7-1-architecture-reseau` | `cf85f9f` | Flux entre l'API, la base, la file et le service d'e-mail | non évalué |

## Décisions

```mermaid
flowchart LR
  http[Adaptateur HTTP] --> port[Ports des modules]
  port --> dom[Domaine des modules]
  out[Adaptateurs sortants] --> port
  dom -.->|interdit| out
```

### adr-001 · Un module par capability, sans accès croisé aux tables

- **Type :** decision
- **Porte sur :** `cap-devis`, `cap-facturation`, `cap-relances`, `cap-export-comptable`
- **Empêche :** deux modules qui lisent ou écrivent les mêmes tables et font diverger la représentation de la facture.
- **Règle :** un module n'accède qu'à ses propres tables ; il lit les données d'un autre module par son port, jamais par une jointure ou une requête directe.
- **Pourquoi :** le découpage reste valable si un module devient un service ; alternative écartée : base partagée librement, plus rapide à écrire mais couplée.
- **Depuis :** 2026-02-10
- **Décidé par :** architecte
- **Remplace :** aucune
- **Pas encore respectée par :** `cap-export-comptable`, qui lit la vue des factures, couvert par l'exception `adr-004` jusqu'à la création du port de lecture.

### adr-002 · Les montants sont des entiers en centimes

- **Type :** decision
- **Porte sur :** `cap-devis`, `cap-facturation`, `cap-export-comptable`
- **Empêche :** des arrondis différents entre le calcul d'une facture et l'export comptable.
- **Règle :** tout montant est un entier de centimes d'euro ; le taux de TVA est un entier en centièmes de pour cent ; l'arrondi se fait une seule fois, par ligne, à l'arrondi commercial.
- **Pourquoi :** évite les écarts de virgule flottante ; alternative écartée : décimaux en base, qui laissent chaque module choisir son arrondi. [ADOPTÉ] : le code existant le fait déjà.
- **Depuis :** 2026-02-10
- **Décidé par :** architecte
- **Remplace :** aucune
- **Pas encore respectée par :** aucun

### adr-003 · Les e-mails partent par un service tiers, via une file de messages

- **Type :** decision
- **Porte sur :** `cap-relances`, `cap-facturation`
- **Empêche :** un envoi d'e-mail synchrone dans une requête, ou deux modules qui appellent chacun le fournisseur avec leurs propres reprises.
- **Règle :** un module publie un message `email.a-envoyer` ; seul l'adaptateur d'e-mail le consomme et appelle le service tiers ; l'envoi est idempotent grâce à une clé portée par le message, et les échecs sont repris trois fois avant d'être mis en erreur.
- **Pourquoi :** un fournisseur lent ou indisponible ne doit pas bloquer l'application ; alternative écartée : serveur d'envoi hébergé par nous, trop coûteux à maintenir et à faire accepter par les messageries. Le choix du fournisseur est à confirmer par `spk-001`.
- **Depuis :** 2026-04-22
- **Décidé par :** architecte
- **Remplace :** aucune
- **Pas encore respectée par :** aucun, l'envoi de relances n'existe pas encore (`ftr-002`).

### adr-004 · Exception : l'export comptable lit la table des factures

- **Type :** exception
- **Porte sur :** `cap-export-comptable`
- **Empêche :** un blocage de l'export comptable le temps de créer le port de lecture de `cap-facturation`.
- **Règle :** l'export peut lire directement la vue `factures_export`, et aucune autre table de `cap-facturation`.
- **Pourquoi :** le port de lecture n'existe pas encore ; alternative écartée : dupliquer les factures dans le module d'export.
- **Depuis :** 2026-03-03
- **Décidé par :** architecte
- **Remplace :** aucune
- **Pas encore respectée par :** aucun
- **Portée de l'exception :** `adr-001`, lecture seule de la vue `factures_export` par `cap-export-comptable`.
- **Risque et parades :** un changement de la vue casse l'export sans alerte ; la vue est versionnée dans `factura-api:src/modules/facturation/db/` et couverte par un test de contrat.
- **À revoir avant le :** 2026-12-31

## Conventions

| Sujet | Convention |
|---|---|
| Nommage (entités, fichiers, interfaces, événements) | Tables et champs en français sans accent, `snake_case` ; événements `domaine.action-au-passé` ; un module par capability nommé comme elle. |
| Données et formats (identifiants, dates, erreurs, enveloppes) | Identifiants UUID v7 ; dates en UTC au format ISO 8601, converties à l'affichage ; erreurs HTTP au format `application/problem+json`. |
| État et transverse (mutation, erreurs, journalisation, configuration, authentification) | Une facture émise n'est jamais modifiée : on émet un avoir ; journaux JSON sans donnée client ; configuration par variables d'environnement ; authentification par session, un compte appartient à une seule entreprise. |

## Contrats

| Contrat | Type | Propriétaire | Emplacement |
|---|---|---|---|
| API publique de Factura | API | `factura-api` | `factura-api:openapi/factura.yaml` |
| Message `email.a-envoyer` | événement | module `cap-relances` | `factura-api:src/adapters/queue/schemas/email-a-envoyer.json` |
| Format d'export comptable | données | module `cap-export-comptable` | `factura-api:src/modules/export-comptable/format.md` |

## Pile technique

| Nom | Version |
|---|---|
| Node.js | 22 LTS |
| TypeScript | 5.6 |
| PostgreSQL | 16 |
| Fastify | 5 |
| Interface web : React | 18 |

## Repositories

| Repository | Rôle | Contenu |
|---|---|---|
| `factura-api` | back end, API | Les modules métier, les adaptateurs et le contrat OpenAPI de l'API publique. |
| `factura-web` | front end | L'interface web, qui appelle l'API. |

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

## Reporté

- Découpage en services séparés : le monolithe suffit tant qu'une seule équipe le livre ; à décider si une capability doit monter en charge seule.
- Choix du fournisseur d'e-mail : attend la conclusion de `spk-001`.

## Questions ouvertes

- **q1** · 2026-09-29 · open · Le délai de reprise d'un envoi en échec (`adr-003`) est-il compatible avec le rappel à 7 jours de `req-014` ?
  - Posée par : architecte
  - Responsable : architecte
  - Bloquante : non
