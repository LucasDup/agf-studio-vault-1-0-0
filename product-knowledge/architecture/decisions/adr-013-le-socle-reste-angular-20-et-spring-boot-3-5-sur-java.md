---
id: adr-013
type: adr
title: "Le socle reste Angular 20 et Spring Boot 3.5 sur Java 21, en architecture hexagonale gardée par ArchUnit"
status: superseded
template_version: 1
kind: decision
supersedes: null
---

# adr-013 · Le socle reste Angular 20 et Spring Boot 3.5 sur Java 21, en architecture hexagonale gardée par ArchUnit

## Porte sur

all

## Empêche

Deux parties construites avec des piles ou des découpages différents, ou un back end sans frontière vérifiable entre le domaine et le reste.

## Règle

Le front est Angular 20 et le back end Spring Boot 3.5 sur Java 21, dans le repository bmad-ihm ; le back end garde les couches domain, application, adapter/in et adapter/out, et les tests ArchUnit du domaine (aucune dépendance à Spring, JPA ni servlet) restent en CI ; une couche ajoutée passe par une nouvelle décision.

## Pourquoi

Décision 5 du cadrage d'agf-studio [déclaré] (2026-10-20) ; proposition du coordinateur à partir du rapport d'analyse 03, sur la décision 5 du cadrage ; à confirmer par le product owner. Écartés : réécrire le front ou le back end (aucune raison donnée). [observé] versions dans bmad-ihm:backend/pom.xml et bmad-ihm:frontend/package.json, test dans bmad-ihm:backend/src/test/java/tech/bank/bmadihm/architecture/HexagonalArchitectureTest.java. Écart de version avec les contraintes d'entreprise, voir architecture#q14.

## Depuis

2026-10-20

## Décidé par

exécution headless
