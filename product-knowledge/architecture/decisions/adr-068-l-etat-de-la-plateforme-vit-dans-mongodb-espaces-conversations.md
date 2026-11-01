---
id: adr-068
type: adr
title: "L'état de la plateforme vit dans MongoDB : espaces, conversations, membres, événements d'usage ; le vault reste la source des artefacts"
status: superseded
template_version: 1
kind: decision
supersedes: adr-038
---

# adr-068 · L'état de la plateforme vit dans MongoDB : espaces, conversations, membres, événements d'usage ; le vault reste la source des artefacts

## Porte sur

cap-acces, cap-administration, cap-super-agent, cap-mesure-usage, req-061

## Empêche

Un état réparti entre fichiers, mémoire et base, ou un artefact recopié en base qui divergerait du vault ; un token Neurones rangé par une unité dans l'espace et lu par une autre dans un document du membre ; un token qui survit au retrait de son login.

## Règle

Quatre agrégats, chacun un document MongoDB et une frontière transactionnelle : l'espace (trigramme, vault, repositories liés, jetons GitLab chiffrés, saut du guide de premier usage de chaque membre ; la progression et l'état des étapes du guide se calculent à la lecture et ne sont pas stockés) ; la conversation (espace, utilisateur pseudonymisé, messages, branche, état) ; le membre ; l'événement d'usage. Aucun artefact du vault n'est copié en base, il se lit dans le vault par les scripts d'agf-method (adr-018). MongoDB tourne en conteneur en local et sur MongoDB Atlas sur AWS ; connexion en TLS avec vérification du certificat, avec un compte applicatif sans droit d'administration.

Le document du membre est clé par l'identifiant GitHub du compte, stable quand le login change ; il porte le dernier login connu et le token Neurones du membre, chiffré selon adr-052, et rien d'autre `[hypothèse]`. Il complète adr-050 : seul le service du membre du back end l'écrit ; il naît au premier enregistrement d'un token (req-061) ; retirer son token efface le champ (req-061#ac4) ; quand la relecture de la configuration (adr-065) ne trouve plus son login dans la liste d'aucun espace, le document est supprimé, token compris. Connexion éteinte, aucun document du membre n'existe.

## Pourquoi

Le produit garde un état (prd#d25, prd#d30, prd#d31) ; choix du product owner d'agf-studio [déclaré] (2026-10-20) : MongoDB, accès facile et le plus simple ; MongoDB Atlas est au catalogue de l'entreprise, sous réserve de l'accord de l'équipe ABD [document] (ck:4-bases-de-donnees-offre-de-service@3988ff9). Le token Neurones est propre à chaque membre et vaut pour tous ses espaces [déclaré] (product owner d'agf-studio, 2026-10-22, `req-061`) : il n'a sa place ni dans l'espace ni dans la conversation. La progression et le guide se calculent à la lecture (`ftr-004#d16`, `ftr-004#d18`) : adr-038 disait la progression « calculée » dans l'espace. Écartés : PostgreSQL (aussi au catalogue, moins naturel pour des conversations), tout garder dans git ou des fichiers (fragile pour les conversations et l'usage), le token dans le document de l'espace (il faudrait le saisir de nouveau dans chaque espace). Remplace adr-038, dont il reprend la règle en ajoutant l'agrégat du membre.

## Depuis

2026-10-22

## Décidé par

Architect, avec le product owner d'agf-studio
