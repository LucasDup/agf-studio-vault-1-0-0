---
id: adr-010
type: adr
title: "La session est côté serveur : aucun token OIDC n'atteint le navigateur"
status: superseded
template_version: 1
kind: decision
supersedes: null
---

# adr-010 · La session est côté serveur : aucun token OIDC n'atteint le navigateur

## Porte sur

cap-acces, cap-nfr

## Empêche

Un token d'annuaire exposé au JavaScript de l'interface, ou une authentification locale de secours.

## Règle

Le navigateur ne reçoit qu'un cookie de session opaque (session stockée en base) ; les tokens OIDC restent dans le BFF ; la connexion utilise le flux Authorization Code avec PKCE auprès de l'annuaire ; le rôle effectif est dérivé des groupes de l'annuaire et contrôlé par route ; aucun compte local.

## Pourquoi

Choix du 2026-05-10 [document] (bmad-ihm:_bmad-output/planning-artifacts/architecture.md, D2.1 à D2.3) : sécurité de niveau bancaire, chaîne OAuth entièrement côté serveur, à l'abri du XSS, confortable pour l'audit du responsable sécurité ; la complexité du BFF et du CSRF est jugée acceptable. [observé] bmad-ihm:backend/src/main/java/tech/bank/bmadihm/adapter/in/web/auth/SecurityConfig.java (PKCE, CSRF par cookie lisible, session) et bmad-ihm:backend/src/main/resources/application.yml (session JDBC). La contrainte d'entreprise ck:7-securite#7-6-oidc-oauth2@6630f5f impose Authorization Code avec PKCE.

## Depuis

2026-10-20

## Décidé par

exécution headless
