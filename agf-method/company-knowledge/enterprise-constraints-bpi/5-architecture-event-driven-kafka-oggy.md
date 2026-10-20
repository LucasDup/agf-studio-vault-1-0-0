# 5. Architecture Event-Driven (Kafka / Oggy)

> Toute intégration Kafka dans les services Spring Boot BPI utilise **exclusivement** la librairie interne **Oggy**.
> L'usage direct de `KafkaTemplate` ou `@KafkaListener` sans Oggy est **interdit**.

## 5.1 Dépendances Maven

```xml
<properties>
  <oggy.version>6.5.4</oggy.version>
</properties>

<!-- Dépendance principale -->
<dependency>
  <groupId>fr.bpifrance.oso.framework</groupId>
  <artifactId>oggy-consumer-producer</artifactId>
  <version>${oggy.version}</version>
</dependency>

<!-- Tests : Kafka embarqué (obligatoire) -->
<dependency>
  <groupId>org.springframework.kafka</groupId>
  <artifactId>spring-kafka-test</artifactId>
  <scope>test</scope>
</dependency>

<!-- Tests : assertions asynchrones consumer-side -->
<dependency>
  <groupId>org.awaitility</groupId>
  <artifactId>awaitility</artifactId>
  <scope>test</scope>
</dependency>
```

> `org.skyscreamer:jsonassert` est inclus transitivement via `spring-boot-starter-test` — aucune dépendance
> supplémentaire.

## 5.2 Doctrine BPI — Format des événements

### Structure JSON standard

Tout événement BPI respecte la structure suivante :

```json
{
  "metadata": {},
  "payload": {},
  "origin": {}
}
```

| Attribut   | Obligations | Description                                                                                                |
|------------|-------------|------------------------------------------------------------------------------------------------------------|
| `metadata` | Obligatoire | Informations technico-fonctionnelles communes à tous les événements                                        |
| `payload`  | Obligatoire | Contenu fonctionnel — validé avec l'équipe Data Design et documenté dans DataLink                          |
| `origin`   | Facultatif  | Événement antérieur sérialisé. Présent pour : `INTERNAL_ERROR`, `EXTERNAL_ERROR`, `FIX`, `REPLAY`, `ABORT` |

### Champs metadata obligatoires

| Champ                  | Obligatoire | Description                                                                                |
|------------------------|-------------|--------------------------------------------------------------------------------------------|
| `uuid`                 | Oui         | GUID v4 unique de l'événement                                                              |
| `correlationId`        | Oui         | GUID v4 de corrélation — égal à `uuid` si événement initial                                |
| `parentId`             | Non         | `uuid` de l'événement parent — nul si événement initial                                    |
| `timestamp`            | Oui         | Date/heure de création `YYYY-MM-ddTHH:mm:ss`                                               |
| `type`                 | Oui         | Type de l'événement (voir section 4.3)                                                     |
| `name`                 | Oui         | Nom fonctionnel de l'événement                                                             |
| `source`               | Oui         | Application émettrice : `app` (trigramme) + `domain` (trigramme) + `component` (optionnel) |
| `identity`             | Oui         | Déclencheur : `identifier` (matricule/email/nom batch) + `authentication` (JWT, optionnel) |
| `additionalProperties` | Non         | Map libre de propriétés supplémentaires                                                    |

### Headers Kafka

Les metadata sont automatiquement dupliqués en **headers Kafka** pour permettre le routage sans désérialisation :

`uuid`, `correlationId`, `parentId`, `name`, `type`, `timestamp`, `topic`, `key`, `identity.identifier`,
`identity.authentication`, `source.app`, `source.component`, `source.domain`

### Règles de versioning des schémas payload

| Règle                                            | Directive                                                            |
|--------------------------------------------------|----------------------------------------------------------------------|
| ❌ Ne jamais **supprimer** un champ               | Backward compatibility obligatoire                                   |
| ❌ Ne jamais **renommer** un champ                | Idem                                                                 |
| ✅ Champs **facultatifs avec valeurs par défaut** | Privilégier                                                          |
| ✅ Pas de **FAT MESSAGE**                         | Payload ni trop large ni redondant — uniquement l'info auto-porteuse |
| ✅ Pas de **FLAT MESSAGE**                        | Représenter la réalité métier avec encapsulation                     |

> Si une évolution enfreint ces règles → créer un **nouveau schéma et un nouveau topic**.

---

## 5.3 Types d'événements et builders

| Type             | Description                             | Builder Oggy                             |
|------------------|-----------------------------------------|------------------------------------------|
| `INITIAL`        | Événement initial (cas standard)        | `InitialEventBuilder`                    |
| `FIX`            | Corriger un événement antérieur         | `ChildEventBuilder.fixEventBuilder()`    |
| `REPLAY`         | Rejouer un événement antérieur          | `ChildEventBuilder.replayEventBuilder()` |
| `AUDIT`          | Notification de consommation            | `ChildEventBuilder.auditEventBuilder()`  |
| `INTERNAL_ERROR` | Erreur technique du consumer            | `InternalErrorEventBuilder`              |
| `EXTERNAL_ERROR` | Erreur fonctionnelle du producer        | `ExternalErrorEventBuilder`              |
| `ABORT`          | Abandon d'un événement antérieur        | —                                        |
| `IGNORED`        | Événement déjà consommé (déduplication) | —                                        |
| `STREAM`         | Événement produit par un Streamer       | —                                        |

### Payload d'erreur — structure obligatoire

Pour `INTERNAL_ERROR` et `EXTERNAL_ERROR`, le payload **doit** respecter :

```json
{
  "phase": "use case en erreur",
  "message": "message d'erreur",
  "cause": "stack trace ou cause"
}
```

Oggy génère ce payload automatiquement via `.phase()` et `.cause()` sur les builders d'erreur. Ne pas fournir un
`.payload()` custom sauf besoin explicitement justifié.

---

## 5.4 Nommage et conventions

### Nommage des topics

Convention BPI : `{env}_{app}_{in|out}_{domain}_{entity}_{type}_{version}`

Exemple : `dev_myapp_out_mydomain_myentity_ini_v1`

### Famille de topics par consumer

Pour chaque topic initial, **trois topics** sont définis :

| Suffixe   | Usage                                                                          |
|-----------|--------------------------------------------------------------------------------|
| *(aucun)* | Topic initial — tous les consommateurs                                         |
| `_err`    | **Un par consumer** — événements d'erreur (`INTERNAL_ERROR`, `EXTERNAL_ERROR`) |
| `_rply`   | **Un par consumer** — événements à rejouer                                     |

> Déclarer les topics principaux **ET** les topics `_err` dans `@EmbeddedKafka` pour les tests.

### ClientId — format obligatoire

> ⚠️ **IMPÉRATIF (doctrine BPI) :** Le `clientId` doit être unique au format `clientId-<UUID>`.

Oggy ajoute le suffixe UUID automatiquement — fournir uniquement une base stable dans la configuration YAML :

```yaml
bpi:
  kafka:
    configuration:
      client-id: myapp-my-consumer      # Oggy ajoute -<UUID> automatiquement
      group-id: myapp-my-consumer-group # GroupId doit être unique par consumer group
```

### Clés de messages

Utiliser une **clé métier stable** (ID d'entité) pour garantir l'ordre des messages. L'utilisation des clés est *
*obligatoire si l'ordre global est requis** — les événements de même clé sont garantis sur la même partition.

### Logs — règle absolue

**JAMAIS logger de données personnelles.** Utiliser uniquement des identifiants techniques (userId, matricule).

---

## 5.5 Gestion des erreurs et DLQ

- Oggy configure le DLQ via `.fallbackTopic("topic_err")` et y publie automatiquement les `INTERNAL_ERROR`.
- Utiliser `RetriableException` pour les erreurs transitoires (retry automatique avant DLQ).
- Configurer `maxRetryPerMessage` pour limiter le nombre de tentatives.
- **Idempotence** : un consumer est garant de la cohérence. Un événement déjà consommé (même `correlationId` +
  `payload`) → publier `IGNORED` dans le DLQ via `GlobalKeyStorer`.

---

## 5.6 Tests d'intégration Kafka

> ⚠️ **Contrainte absolue** : Testcontainers est **interdit** (voir section 3.3). Utiliser exclusivement
`@EmbeddedKafka`.

### Approche schema registry

| Approche                                                               | Statut           | Usage                                   |
|------------------------------------------------------------------------|------------------|-----------------------------------------|
| Désactiver via `bpi.kafka.configuration.schema-registry.enabled=false` | ✅ **Recommandé** | Cas standard — zéro dépendance WireMock |
| Mocker avec `@EnableWireMock` + `@ConfigureWireMock`                   | 🔧 Alternative   | Si validation du schéma JSON requise    |

### Utilitaires Oggy pour les tests

- `ObjectMappers.OBJECT_MAPPER` — ObjectMapper pré-configuré Oggy (**ne pas créer un ObjectMapper custom**)
- `ProducerBootstrap` (sans schema) — bootstrap simplifié pour publier des événements de test
- `PlainTextSecurity` — sécurité simplifiée pour les tests (pas de SSL/SASL)
- `JSONAssert` (inclus via `spring-boot-starter-test`) — assertions JSON complètes sur metadata + payload

### Assertions producer (ordre de préférence)

1. `JSONAssert.assertEquals(expected, actual, new CustomComparator(LENIENT, new Customization(...)))` — JSON complet
   avec champs dynamiques ignorés
2. `assertThat(record.key())` — vérification de la clé Kafka
3. `assertThat(record.headers().lastHeader("name"))` — vérification des headers BPI

### Checklist avant de considérer l'intégration Kafka comme complète

- [ ] Topics configurés avec DLQ — famille complète : `topic` + `topic_err` + `topic_rply`
- [ ] `@EmbeddedKafka` déclare les topics principaux **ET** DLQ
- [ ] Schema registry désactivé dans les tests (`schema-registry.enabled=false`)
- [ ] Pas de `@DirtiesContext` entre les classes de test (coûteux)
- [ ] Assertions asynchrones consumer avec **Awaitility**
- [ ] Idempotence vérifiée (`correlationId` + `payload` identiques → `IGNORED`)
- [ ] Shutdown graceful configuré (`SmartLifecycle` ou `ShutdownManager`)
- [ ] Pas de logs de données personnelles

---
