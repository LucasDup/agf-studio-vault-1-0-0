---
id: adr-014
type: adr
title: "Aucune base de données : le vault, lu sur le disque, fait foi, et un cache en mémoire suit le HEAD git"
status: superseded
template_version: 1
kind: decision
supersedes: adr-001
---

# adr-014 · Aucune base de données : le vault, lu sur le disque, fait foi, et un cache en mémoire suit le HEAD git

## Porte sur

all

## Empêche

Un état du produit stocké hors du vault, qui diverge de ce que le vault et git disent.

## Règle

Le back end ne persiste rien : il lit le vault dans un dossier local ou dans un clone complet persistant sur disque ; PostgreSQL, Flyway, Spring Session JDBC, JPA, HashiCorp Vault, S3 WORM, Bouncy Castle, Ping Identity OIDC, Resilience4j et Bucket4j quittent les dépendances ; un cache en mémoire, clé par le HEAD git du vault, remplace les tables d'index ; un HEAD nouveau vide le cache.

## Pourquoi

Décision 5 du cadrage [déclaré] ; proposition du coordinateur à partir du rapport d'analyse 03, sur la décision 5 du cadrage ; à confirmer par le product owner. Écarté : garder PostgreSQL pour l'index (il ne sert que l'index, les instantanés, les sessions et le journal de la chaîne de preuve, rapport 03 partie A3). Conséquence : le cache se perd au redémarrage, ce que la lecture seule accepte. Remplace adr-001 (journal signé en base) et retire la base qu'adr-002, adr-003, adr-010 et adr-011 supposaient.

## Depuis

2026-10-20

## Décidé par

exécution headless
