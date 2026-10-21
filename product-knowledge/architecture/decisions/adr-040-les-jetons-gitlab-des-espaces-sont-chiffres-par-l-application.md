---
id: adr-040
type: adr
title: "Les jetons GitLab des espaces sont chiffrés par l'application en AES-GCM-256 et rangés dans MongoDB"
status: superseded
template_version: 1
kind: decision
supersedes: null
---

# adr-040 · Les jetons GitLab des espaces sont chiffrés par l'application en AES-GCM-256 et rangés dans MongoDB

## Porte sur

cap-administration

## Empêche

Un jeton GitLab lisible en base, dans un journal ou dans une réponse de l'API.

## Règle

Le jeton est chiffré en AES-GCM-256 par SecretCipherPort avant d'être écrit dans le document de l'espace ; la clé vient d'une variable d'environnement, jamais d'un fichier commité ; le jeton n'est jamais renvoyé par l'API, jamais journalisé, et n'est déchiffré qu'au moment de l'appel à GitLab ; HashiCorp Vault pourra remplacer ce chiffrement si la sécurité le demande.

## Pourquoi

Choix du product owner d'agf-studio [déclaré] (2026-10-20), option la plus simple pour le MVP, utilisable en local. Contraintes [document] : chiffrement côté application recommandé (ck:7-securite#7-3-chiffrement-des-donnees-en-base/approche-recommandee-chiffrement-cote-client-cse@3ef49c0), secrets jamais commités, via variable d'environnement ou Vault (ck:7-securite#7-4-securite-backend-java/gestion-des-secrets@9a26e31). Écartés : Vault dès le MVP (une dépendance de plus), gestionnaire de secrets d'AWS (non documenté dans les contraintes d'entreprise, absent en local).

## Depuis

2026-10-20

## Décidé par

Architect, avec le product owner d'agf-studio
