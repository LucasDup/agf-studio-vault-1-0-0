# 3. Développement Backend Java

## 3.1 Stack technique

| Composant               | Version standard                                                   | Notes                                                              |
|-------------------------|--------------------------------------------------------------------|--------------------------------------------------------------------|
| **Java**                | **25**                                                             | Version unique — aucune alternative acceptée                       |
| **Maven**               | **3.x**                                                            | Gestionnaire de packages — `mvnw` embarqué dans chaque projet      |
| **Spring Boot**         | **4.x.x**                                                          | `spring-boot-starter-parent` — version cible pour tous les projets |
| **Base image Docker**   | `artifactory.laforge.cloud.bpifrance.fr/dhi-io/eclipse-temurin:25` | Utiliser digest SHA256 pour les projets critiques                  |
| **Base de données**     | **MongoDB (voir ABD Team)**                                        | `spring-boot-starter-data-mongodb` — les projets avec persistance  |
| **Messagerie**          | **Apache Kafka**                                                   | `spring-kafka` — les projets event-driven                          |
| **Sérialisation Kafka** | Framework interne BPI **Oggy** `6.5.4`                             | `fr.bpifrance.oso.framework:oggy-consumer-producer`                |

---

## 3.2 Tests Unitaires

### Stack technique

| Outil             | Rôle               |
|-------------------|--------------------|
| JUnit 5 (Jupiter) | Framework de test  |
| Mockito           | Mocking            |
| AssertJ           | Assertions fluides |

Tout est inclus dans `spring-boot-starter-test` — aucune dépendance supplémentaire.

### Quand écrire un test unitaire

✅ **Écrire** des tests unitaires pour :

- Logique algorithmique (calculs, tri, transformations)
- Règles métier isolées (validation, calcul de prix, remises)
- Mappers / convertisseurs (DTO ↔ Entity)
- Utilitaires (formatage, parsing)
- Cas limites (valeurs nulles, listes vides, bornes)

❌ **Ne pas écrire** de test unitaire pour :

- Getters/setters triviaux
- Classes de configuration de framework
- Repositories JPA sans logique custom
- Le simple câblage entre couches (délégation pure)
- Code généré (Lombok, MapStruct auto-generated)

### Structure : pattern AAA obligatoire

```java
@ExtendWith(MockitoExtension.class)
class PriceServiceTest {

    @Test
    void should_apply_percentage_discount_to_total_price() {
        // Arrange
        //...
        // Act
        //...
        // Assert
        //...
    }
}
```

- Nommage : format `should_[comportement]_when_[condition]`
- `@DisplayName` uniquement si le contexte fonctionnel est complexe
- Seules les dépendances directes sont mockées
- Assertions avec **AssertJ** (pas `assertEquals` de JUnit)
- `verify()` uniquement pour les effets de bord importants
- Tests indépendants — pas d'état partagé mutable entre tests

### Anti-patterns à éviter

- Mocker ce qu'on peut instancier (Value Objects)
- Tester l'implémentation plutôt que le comportement
- Un test qui teste tout (plusieurs scénarios dans un seul test)
- Tests interdépendants (état créé par un test consommé par un autre)

---

## 3.3 Tests de Comportement

### Philosophie : Test Diamond

La stratégie de test adopte une forme en **losange (Test Diamond)** plutôt qu'une pyramide :

- Peu de tests unitaires, réservés aux algorithmes et à la logique pure stable
- Un **large centre de tests de comportement** — c'est là que réside la confiance
- Un sommet étroit de tests end-to-end multi-services

### Infrastructure de test : tout en mémoire, sans Testcontainers

> ⚠️ **Contrainte absolue** : Testcontainers n'est **pas utilisé** dans ce projet.

Raisons :

- Limitation de licences Docker Desktop
- Instabilités sur les pipelines Jenkins

Utiliser **exclusivement** :

- `@EmbeddedKafka` (spring-kafka-test) pour Kafka
- `de.flapdoodle.embed.mongo` pour MongoDB
- `@EnableWireMock` (wiremock-spring-boot) pour les APIs HTTP

Ne jamais proposer ni introduire de Testcontainers.

### Types de tests et outils

| Type                      | Framework                                         | Quand l'utiliser                      |
|---------------------------|---------------------------------------------------|---------------------------------------|
| Tests unitaires Java      | JUnit 5 + Mockito + AssertJ (via Spring Boot BOM) | Tous les projets Java                 |
| Tests BDD                 | Cucumber + JUnit Platform                         | Services métier avec règles complexes |
| Tests API REST            | REST Assured (`spring-mock-mvc`)                  | Services exposant une API REST        |
| Tests contrats            | Spring Cloud Contract + WireMock                  | Services consommant des APIs tierces  |
| Tests intégration MongoDB | Flapdoodle (`de.flapdoodle.embed.mongo.spring4x`) | Services avec persistance MongoDB     |
| Tests E2E front           | Playwright (Firefox)                              | Front-end Angular                     |
| Tests unitaires front     | Karma + Jasmine + `@testing-library/angular`      | Front-end Angular                     |
| Tracking tests            | Jira XRay                                         | Projets avec exigences de traçabilité |

### Structure des scénarios

Chaque scénario est décrit par des **fichiers JSON** dans `src/test/resources/scenarios/`. Aucune modification Java
n'est nécessaire pour ajouter un scénario.

---
