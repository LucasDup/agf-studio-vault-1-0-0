---
id: adr-002
type: adr
title: "Exception : le socle garde Java 21, Spring Boot 3.5.3 et Angular 20.3 contre les standards d'entreprise"
status: accepted
template_version: 1
kind: exception
supersedes: null
accepted_on: 2026-10-20
decided_by: "exécution headless"
review_before: 2026-11-15
---

# adr-002 · Exception : le socle garde Java 21, Spring Boot 3.5.3 et Angular 20.3 contre les standards d'entreprise

## Porte sur

all

## Empêche

Un écart au standard d'entreprise sans enregistrement, sans risque dit ni date de revue.

## Règle

Le produit garde Java 21, Spring Boot 3.5.3 et Angular 20.3 (adr-012) ; aucune montée de version n'est faite sans décision, et aucun déploiement partagé n'est fait avant la revue de cette exception.

## Pourquoi

Décision 5 du cadrage [déclaré] : Angular et Spring Boot sont conservés « pour l'instant » ; revue 08r, constat 5 ; décision de la demande de coordination, à confirmer par le product owner. Standards non suivis : ck:3-developpement-backend-java#3-1-stack-technique@636d758 (Java 25, « aucune alternative acceptée », Spring Boot 4.x) et ck:6-developpement-frontend-angular@7599d1c (Angular 19.x). Remplace la question architecture#q14.

## Portée de l'exception

Les versions Java 21, Spring Boot 3.5.3 et Angular 20.3 du repository bmad-ihm, contre Java 25 et Spring Boot 4.x (ck:3-developpement-backend-java#3-1-stack-technique@636d758) et Angular 19.x (ck:6-developpement-frontend-angular@7599d1c).

## Risque et parades

Fin du support open source de Spring Boot 3.5 (2026-06-30) et d'Angular 20 (2026-11-28) selon le document de planning de BMAD-IHM, dates non vérifiées sur le web ; parades : pas de déploiement partagé, revue avant la première feature construite, politique de montée de version décidée par le product owner. Responsable : product owner d'agf-studio.

## À revoir avant le

2026-11-15
