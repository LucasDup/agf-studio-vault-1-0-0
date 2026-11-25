---
id: adr-003
type: adr
title: "Connexion par GitHub OAuth avec les comptes gérés de l'entreprise, accès aux espaces par habilitation"
status: accepted
template_version: 1
kind: decision
supersedes: null
accepted_on: 2026-10-20
decided_by: "Architect, avec le product owner d'agf-studio"
review_before: null
---

# adr-003 · Connexion par GitHub OAuth avec les comptes gérés de l'entreprise, accès aux espaces par habilitation

## Porte sur

cap-acces

## Empêche

Un serveur partagé ouvert sans connexion, ou un compte GitHub hors de l'entreprise qui entre dans un espace.

## Règle

L'utilisateur se connecte par GitHub OAuth, qui passe par le SSO de l'entreprise pour les comptes gérés ; IdentityPort vérifie l'appartenance à l'organisation GitHub de l'entreprise, puis l'habilitation agf-studio du trigramme avant d'ouvrir un espace ; le jeton GitHub reste en mémoire le temps de la session, n'est jamais écrit en base et sert aussi de licence Copilot (adr-024) ; il n'y a qu'un droit par espace au MVP.

## Pourquoi

Décisions du product owner d'agf-studio [déclaré] : prd#d28, prd#d29, prd#d30. La conformité au flux Authorization Code avec PKCE (ck:7-securite#7-6-oidc-oauth2@6630f5f) et la lecture de l'habilitation restent à prouver (architecture#q25, architecture#q26). Remplace l'absence d'authentification, qui ne tient pas sur un serveur partagé.
