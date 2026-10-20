# 2. Architecture

## 2.1 Architecture Hexagonale (Java)

### Règles non-négociables

1. Le **domain** n'importe aucune dépendance framework (`@Component`, `@Entity`, `@JsonProperty`…)
2. Les **interfaces** (ports) sont définies dans le domain ou l'application — jamais dans l'infrastructure
3. Les **adapters** implémentent les ports et ne contiennent **aucune logique métier**
4. Un **Application Service** orchestre sans décider — il délègue entièrement au domain
5. Chaque **Aggregate Root** est une frontière transactionnelle : une transaction = un seul agrégat
6. Les **Value Objects** sont immuables — reconstruits, jamais mutés
7. Les **Repositories** exposent uniquement des Aggregate Roots (jamais d'entités internes)
8. La validation de **format** appartient aux Value Objects ; la validation de **contenu** aux Domain Services
9. Les **DTOs** ne traversent jamais la frontière domain — ils s'arrêtent en application layer
10. Les agrégats ne se référencent qu'**par identifiant typé** — jamais par objet
11. Tout accès à une ressource externe passe par un **port** (repository, gateway, notification…)

### Structure des packages canonique

```
src/main/java/fr/company/app/
├── domain/                           ← Cœur métier — zéro dépendance framework
│   ├── model/                        ← Aggregates, Entities, Value Objects, Enums
│   ├── service/                      ← Domain Services (logique inter-agrégats)
│   ├── factory/                      ← Factories (création complexe)
│   └── port/
│       ├── in/                       ← Ports entrants (interfaces Use Case)
│       └── out/                      ← Ports sortants (repository, gateway…)
├── application/                      ← Orchestration — dépend du domain uniquement
│   ├── *Service.java                 ← Implémente les Use Cases
│   └── dto/                          ← Commands entrantes + DTOs sortants
└── infrastructure/                   ← Adapters — dépend de application + domain
    ├── in/
    │   ├── rest/                     ← Adapter REST entrant
    │   └── kafka/                    ← Adapter Kafka entrant
    └── out/
        ├── persistence/              ← Implémente les Repositories (JPA)
        └── payment/ (etc.)           ← Adapters sortants
```

### Règle de compilation

Les dépendances de compilation pointent **toujours vers l'intérieur** :
`Infrastructure → Application → Domain`. Le domain n'a aucune dépendance externe.
Utiliser Maven/Gradle modules séparés ou `ArchUnit` pour enforcer les dépendances.

### Ports — Contraintes

Un port ne laisse jamais fuiter de types techniques. Il n'utilise que des types du domain (`OrderId`, `Money`,
`CustomerId`…). Jamais de `JpaSpecification`, `HttpEntity`, `KafkaRecord`, `ResultSet` dans une signature de port.

### Application Services — Contraintes

- **Stateless** — toute l'information vient des paramètres d'entrée
- **Transaction** — chaque méthode = une transaction (une seule, un seul agrégat)
- **Sécurité** — contrôle d'accès déclaratif (`@Secured`, `@PreAuthorize`)
- **Aucune logique métier** — si une Application Service contient des `if` métier, la logique appartient au domain

### Validation par couche

| Couche                   | Responsabilité                                                         |
|--------------------------|------------------------------------------------------------------------|
| Infrastructure (Adapter) | Sanitisation technique (`@Valid`, `@Size`) — pas de logique métier     |
| Application (Command)    | Présence/nullité des champs (`@NotNull`, Bean Validation)              |
| Domain (Value Object)    | Validation de format dans le constructeur (`IllegalArgumentException`) |
| Domain (Aggregate Root)  | Invariants d'état (`InvalidOrderStateException`)                       |
| Domain (Domain Service)  | Règles inter-agrégats (`DomainException`)                              |

---

## 2.2 Architecture Hexagonale (Angular)

### Les 4 couches et leurs règles

```
┌─────────────────────────────────────────────────────────────────┐
│  Presentation  (Angular — Components, Containers, Pages)        │
│  ┌───────────────────────────────────────────────────────────┐  │
│  │  Infrastructure  (Adapters — HTTP, localStorage, WS…)     │  │
│  │  ┌─────────────────────────────────────────────────────┐  │  │
│  │  │  Application  (Use Cases, Commands, Mappers)        │  │  │
│  │  │  ┌───────────────────────────────────────────────┐  │  │  │
│  │  │  │  Domain  (Models, VOs, Ports, DomainServices) │  │  │  │
│  │  │  └───────────────────────────────────────────────┘  │  │  │
│  │  └─────────────────────────────────────────────────────┘  │  │
│  └───────────────────────────────────────────────────────────┘  │
└─────────────────────────────────────────────────────────────────┘
```

**Règle d'or** : les dépendances de compilation pointent toujours vers l'intérieur.
`Presentation → Infrastructure → Application → Domain`. Jamais l'inverse.

| Couche            | Dépendances autorisées                  | Interdit                                  |
|-------------------|-----------------------------------------|-------------------------------------------|
| `domain/`         | TypeScript pur, zéro import externe     | Tout décorateur Angular, RxJS, HttpClient |
| `application/`    | `domain/` + types Angular injectables   | HttpClient, Component, signal             |
| `infrastructure/` | `application/` + `domain/` + Angular DI | Logique métier, décision                  |
| `presentation/`   | `application/` (ports entrants)         | Accès direct aux adapters infra           |

### Règles (Angular Hexagonal)

1. Le **domain** n'importe rien : ni `@Injectable`, ni `HttpClient`, ni `Signal`
2. Les **ports** (interfaces) sont définis dans `domain/ports/` — jamais dans l'infra
3. Les **adapters** implémentent les ports sortants sans contenir de logique métier
4. Un **use case** orchestre sans décider — toute règle métier est dans le domain
5. Les **Value Objects** sont immuables — jamais mutés après construction
6. Les **DTOs** ne traversent pas la frontière domain — mappés en objets domain en application
7. La **présentation** n'accède qu'aux ports entrants (use cases) — jamais aux adapters

---

## 2.3 Conception d'API REST

### Règles de nommage des URIs

- Ressources en **noms au pluriel**, en minuscules, en **kebab-case** : `/api/v1/evenements-marquants`
- **Pas de verbe** dans les chemins d'URI — le verbe HTTP suffit
- Version au format `vN` uniquement : `/api/v1/` (pas `v1.0.0`, pas `/1/`)
- Langue des URIs **homogène** : tout en français **ou** tout en anglais, jamais de franglais
- Maximum **2 niveaux** de traversée de collections : `/clients/123/commandes/43`
- Identifiants techniques (UUID) — jamais d'identifiant fonctionnel dans les URIs
- **Ne pas utiliser `X-HTTP-Method-Override`**

### Codes de statut obligatoires

| Situation                                  | Code                                    |
|--------------------------------------------|-----------------------------------------|
| GET / PUT / PATCH avec corps               | 200 OK                                  |
| POST synchrone (création)                  | 201 Created + `Location` + corps        |
| POST/PUT asynchrone                        | 202 Accepted + `Location`               |
| DELETE / PUT sans corps                    | 204 No Content                          |
| Traitement asynchrone terminé              | 303 See Other                           |
| Cache non modifié                          | 304 Not Modified                        |
| JSON malformé / requête invalide           | 400 Bad Request                         |
| Authentification manquante                 | 401 Unauthorized                        |
| Authentifié mais non autorisé              | 403 Forbidden                           |
| Ressource inexistante                      | 404 Not Found                           |
| Doublon, conflit d'état                    | 409 Conflict                            |
| Valide syntaxiquement mais invalide métier | 422 Unprocessable Entity                |
| Limite de débit dépassée                   | 429 Too Many Requests                   |
| Échec inattendu                            | 500 Internal Server Error               |
| Surcharge temporaire                       | 503 Service Unavailable + `Retry-After` |

### Format des réponses

- **Format par défaut** : JSON
- Réponse ressource unique : `{ "data": {...} }`
- Collection paginée : `{ "pagination": { ... }, "data": [...] }`
- Réponse d'erreur : format JSON identique aux succès, avec `code` applicatif, `reference` de log, et `message`
  technique (jamais de stack trace).

### Pagination, tri, filtrage

- `parPage` / `byPage` : nombre d'éléments (défaut : 10)
- `page` : numéro de page
- `tri` / `sort` : ex. `tri=numeroRelationAffaire:ASC,numeroSiren:DESC`
- `recherche` / `search` : sélection de ressources avec critères
- `filtre` / `filter` / `fields` : sélection d'attributs (ressource unique)

| Cas d'usage                                   | Type de pagination |
|-----------------------------------------------|--------------------|
| Administration, petits jeux de données (<10K) | Offset             |
| Scroll infini, grands jeux de données         | Curseur            |
| Résultats de recherche                        | Offset             |

### Traitements lourds

Une API REST **doit répondre en moins d'une seconde**. Les traitements lourds sont **asynchrones** :

- Retourner `202 Accepted` + lien `Location` pour suivre le statut.
- Retourner `303 See Other` + lien `Location` une fois le traitement terminé.

### Gestion du cache

Inclure `Last-Modified` (date) et `ETag` (hash) dans les réponses cachables.

### Versioning

- Versionner par chemin d'URL : `/api/v1/`, `/api/v2/`.
- Maintenir **2 versions actives** maximum.
- Préavis de dépréciation de **6 mois** pour les APIs publiques (header `Sunset`).
- Retourner `410 Gone` après la date de fin.

### Documentation

Documenter tous les endpoints avec **OpenAPI / Swagger**.

---
