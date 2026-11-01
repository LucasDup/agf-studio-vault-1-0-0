---
id: adr-052
type: adr
title: "Les jetons GitLab et les conversations sont chiffrés en AES-GCM-256 avec une clé versionnée, tournée et jamais donnée aux agents"
status: superseded
template_version: 1
kind: decision
supersedes: adr-040
---

# adr-052 · Les jetons GitLab et les conversations sont chiffrés en AES-GCM-256 avec une clé versionnée, tournée et jamais donnée aux agents

## Porte sur

cap-administration, cap-super-agent

## Empêche

Un jeton GitLab lisible en base, dans un journal, dans une réponse de l'API ou dans un conteneur d'agent, ou une clé qu'on ne peut pas changer sans tout perdre.

## Règle

SecretCipherPort chiffre en AES-256-GCM avec un nonce de 96 bits unique par chiffrement, et écrit la version de la clé avec chaque donnée chiffrée ; les clés viennent de variables d'environnement du back end, jamais d'un fichier commité ni d'un conteneur de session ; une nouvelle clé chiffre les nouvelles données et les anciennes sont rechiffrées à la rotation planifiée ; un jeton GitLab n'est jamais renvoyé par l'API ni journalisé, n'est déchiffré qu'au moment de l'appel à GitLab, et son expiration est signalée aux membres de l'espace avant l'échéance ; chaque remplacement d'un jeton est journalisé avec le pseudonyme de son auteur ; HashiCorp Vault pourra remplacer ces clés si la sécurité le demande.

## Pourquoi

Revue de sécurité du 2026-10-20 (clé fixe sans rotation, jetons sans expiration surveillée) ; AES-GCM recommandé, seuls les modes authentifiés autorisés [document] (ck:7-securite#7-2-cryptographie/chiffrement-symetrique-aes-gcm-256-obligatoire@1fa9067) ; secrets par variable d'environnement ou Vault [document] (ck:7-securite#7-4-securite-backend-java/gestion-des-secrets@9a26e31). Remplace adr-040.

## Depuis

2026-10-20

## Décidé par

Architect, avec le product owner d'agf-studio
