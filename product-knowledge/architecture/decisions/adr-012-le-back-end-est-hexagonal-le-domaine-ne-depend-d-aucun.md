---
id: adr-012
type: adr
title: "Le back end est hexagonal : le domaine ne dépend d'aucun framework, tout accès externe passe par un port sortant, et un test d'architecture le garde en CI"
status: accepted
template_version: 1
kind: decision
supersedes: null
accepted_on: 2026-11-01
decided_by: "Architect, avec le product owner d'agf-studio"
review_before: null
---

# adr-012 · Le back end est hexagonal : le domaine ne dépend d'aucun framework, tout accès externe passe par un port sortant, et un test d'architecture le garde en CI

## Porte sur

all

## Empêche

Un appel au Copilot SDK, à git, au chiffrement, à GitHub ou à la base écrit dans un service d'application ou un contrôleur, qui lierait le domaine à une technologie.

## Règle

- Le back end garde quatre couches : `domain`, `application`, `infrastructure/in`, `infrastructure/out` ; une couche ajoutée passe par une nouvelle décision. La configuration Spring (`infrastructure/config`) et le workflow local transitoire (`infrastructure/local`) sont hors de ces couches ; leur écart est tenu dans l'architecture.
- Le domaine ne dépend d'aucun framework (ni Spring, ni JPA, ni servlet).
- Tout accès à une ressource externe passe par un port sortant, défini dans le domaine ou l'application. Chaque port a un seul adapter de production par profil (local, partagé) ; un port dont les deux profils diffèrent a un adapter par profil, et jamais plus.
- Un test d'architecture (ArchUnit) garde la règle du domaine ; il tourne en CI.

## Pourquoi

Règles non négociables de l'hexagonal de l'entreprise : tout accès à une ressource externe passe par un port `[document]` (`ck:2-architecture#2-1-architecture-hexagonale-java/regles-non-negociables@336af2a`, règle 11), et réorientation en plateforme (`prd#d12`) : la plateforme ajoute des accès (runtime d'agents, git, secrets, identité, mesure d'usage). Cadrage `[déclaré]` (2026-10-20). Ce que le test garde au-delà du domaine reste ouvert (`architecture#q1`).
