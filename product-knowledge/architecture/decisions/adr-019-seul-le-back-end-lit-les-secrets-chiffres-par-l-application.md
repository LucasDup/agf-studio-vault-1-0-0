---
id: adr-019
type: adr
title: "Seul le back end lit les secrets : chiffrés par l'application, clé tournée, conversations masquées"
status: accepted
template_version: 1
kind: decision
supersedes: null
accepted_on: 2026-11-01
decided_by: "Architect, avec le product owner d'agf-studio"
review_before: null
---

# adr-019 · Seul le back end lit les secrets : chiffrés par l'application, clé tournée, conversations masquées

## Porte sur

cap-administration, cap-super-agent, cap-mesure-usage

## Empêche

Un secret lisible en base, dans un journal, dans l'API ou dans une session d'agent ; une clé qu'on ne peut pas changer sans tout perdre.

## Règle

- SecretCipherPort chiffre côté application, en AES-256-GCM avec un nonce de 96 bits unique par chiffrement, comme l'impose le standard d'entreprise (`ck:7-securite#7-2-cryptographie/chiffrement-symetrique-aes-gcm-256-obligatoire@1fa9067`), et écrit la version de la clé avec chaque donnée.
- Les clés viennent de variables d'environnement du back end, jamais d'un fichier commité ni d'une session d'agent. À la rotation planifiée, une nouvelle clé chiffre les nouvelles données et les anciennes sont rechiffrées.
- Un jeton GitLab n'est jamais renvoyé par l'API ni journalisé ; seul le back end le déchiffre, pour appeler GitLab ou le remettre au seul auxiliaire git (adr-024). Son expiration est signalée aux membres de l'espace avant l'échéance ; chaque remplacement est journalisé avec le pseudonyme de son auteur. Un remote rendu ou journalisé passe par le retrait de credential d'adr-010.
- Le token Neurones d'un membre est chiffré de la même façon, avec la version de sa clé, jamais renvoyé par l'API ni journalisé (req-065).
- Avant d'écrire un message, le service de conversation masque les secrets reconnus (jetons, clés, mots de passe), puis SecretCipherPort en chiffre le contenu. Tant que l'exception d'adr-009 dure (local en mémoire, sans MongoDB), le masque précède tout stockage et toute émission, et le chiffrement en base est différé ; hors de cette exception, le contenu est toujours chiffré.
- Seul le product owner d'agf-studio relit les conversations pour l'analyse, sans voir l'identité derrière le pseudonyme ; la durée de conservation reste à fixer (prd#q22).

## Pourquoi

Revue de sécurité du 2026-10-20 (clé fixe, jetons sans expiration surveillée, secret possible dans une conversation d'agent, interdit dans les journaux [document]) (`ck:7-securite#7-7-journalisation-securite/ce-qu-il-ne-faut-jamais-journaliser@32371ae`). Chiffrement côté application recommandé [document] (`ck:7-securite#7-3-chiffrement-des-donnees-en-base/approche-recommandee-chiffrement-cote-client-cse@3ef49c0`) ; secrets par variable d'environnement [document] (`ck:7-securite#7-4-securite-backend-java/gestion-des-secrets@9a26e31`) ; utilisateurs pseudonymisés (prd#d31).
