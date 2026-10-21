---
id: adr-027
type: adr
title: "Le cache en mémoire est clé par le HEAD git et l'état du dossier de travail, revérifié à chaque ouverture ; aucune base ; le vault se lit dans un dossier local"
status: superseded
template_version: 1
kind: decision
supersedes: adr-014
---

# adr-027 · Le cache en mémoire est clé par le HEAD git et l'état du dossier de travail, revérifié à chaque ouverture ; aucune base ; le vault se lit dans un dossier local

## Porte sur

all

## Empêche

Une page plus ancienne que les fichiers du vault, ou une page qui mêle des frontmatters en cache et des liens frais des scripts.

## Règle

Le back end ne persiste rien ; dans la première livraison le vault se lit dans un dossier local seulement (le clone persistant est reporté) ; le cache en mémoire est clé par le HEAD git plus un condensat de l'état du dossier de travail (git status --porcelain) quand le dossier est un repository, et par un condensat des dates de modification sous product-knowledge/ et product-delivery/ quand il n'en est pas un ; chaque ouverture de page revérifie la clé, donc une page n'est jamais plus ancienne que les fichiers ; l'action « actualiser » ne fait que forcer le recalcul ; PostgreSQL, Flyway, Spring Session JDBC, JPA, HashiCorp Vault, S3 WORM, Bouncy Castle, Ping Identity OIDC, Resilience4j et Bucket4j restent hors des dépendances.

## Pourquoi

Revue 08r, constats 2, 6 et 13 ; décision de la demande de coordination, à confirmer par le product owner. Les agents écrivent sans committer, donc un cache clé par le seul HEAD sert des pages périmées et contredit req-021#ac2 et req-027#ac3 ; un vault sans git n'a pas de HEAD ; un clone persistant est reporté et ne peut pas rester dans la règle. Écarté : garder la relève périodique seule (adr-023). Remplace adr-014.

## Depuis

2026-10-20

## Décidé par

exécution headless
