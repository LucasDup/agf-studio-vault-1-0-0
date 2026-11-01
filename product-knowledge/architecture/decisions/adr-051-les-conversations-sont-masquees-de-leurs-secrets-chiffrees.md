---
id: adr-051
type: adr
title: "Les conversations sont masquées de leurs secrets, chiffrées par l'application et lues par peu de personnes"
status: superseded
template_version: 1
kind: decision
supersedes: null
---

# adr-051 · Les conversations sont masquées de leurs secrets, chiffrées par l'application et lues par peu de personnes

## Porte sur

cap-super-agent, cap-mesure-usage

## Empêche

Un jeton ou un secret affiché par une commande d'agent et conservé en clair dans une conversation.

## Règle

Avant d'écrire un message en base, le service de conversation masque les valeurs reconnues comme secrets (jetons, clés, mots de passe) ; le contenu des messages est chiffré par SecretCipherPort ; seul le product owner d'agf-studio peut relire les conversations pour l'analyse, sans voir l'identité derrière le pseudonyme ; la durée de conservation reste à fixer (prd#q22).

## Pourquoi

Revue de sécurité du 2026-10-20 : les agents ont des outils shell et une conversation peut contenir un secret, qu'il est interdit de journaliser [document] (ck:7-securite#7-7-journalisation-securite/ce-qu-il-ne-faut-jamais-journaliser@32371ae) ; chiffrement côté application recommandé [document] (ck:7-securite#7-3-chiffrement-des-donnees-en-base/approche-recommandee-chiffrement-cote-client-cse@3ef49c0) ; contenu gardé en entier avec utilisateurs pseudonymisés (prd#d31).

## Depuis

2026-10-20

## Décidé par

Architect, avec le product owner d'agf-studio
