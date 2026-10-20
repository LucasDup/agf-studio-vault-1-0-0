# 4. Bases de Données — Offre de Service

> L'équipe **ABD** est le point de contact pour tout projet nécessitant une base de données.
> Contacter ABD **avant** tout choix technologique ou provisionnement.

## Catalogue des technologies disponibles

| Mode       | Technologie                             | Notes                                                                          |
|------------|-----------------------------------------|--------------------------------------------------------------------------------|
| **OnPrem** | PostgreSQL                              | Base relationnelle on-premises                                                 |
| **OnPrem** | Oracle                                  | Base relationnelle on-premises                                                 |
| **OnPrem** | SQL Server                              | Base relationnelle on-premises                                                 |
| **OnPrem** | DB2                                     | Base relationnelle on-premises                                                 |
| **NoSQL**  | ELK (Elasticsearch / Logstash / Kibana) | Recherche full-text et observabilité                                           |
| **Cloud**  | RDS PostgreSQL (AWS)                    | Base relationnelle managée AWS                                                 |
| **Cloud**  | MongoDB Atlas                           | Base documentaire managée cloud — `spring-boot-starter-data-mongodb` côté Java |

## Règles d'utilisation

- **Toujours contacter l'équipe ABD** avant de choisir ou provisionner une base de données.
- Le choix technologique doit être **validé par ABD** — ne pas utiliser une technologie hors catalogue sans accord.
- Les connexions à toutes les bases de données doivent utiliser **TLS avec vérification du certificat** (voir
  section [7.1 Architecture Réseau](#71-architecture-réseau)).
- Ne jamais utiliser de compte superuser/DBA pour les connexions applicatives — principe du moindre privilège.

---
