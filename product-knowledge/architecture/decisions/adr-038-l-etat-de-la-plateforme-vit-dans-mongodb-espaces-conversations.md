---
id: adr-038
type: adr
title: "L'état de la plateforme vit dans MongoDB : espaces, conversations, événements d'usage ; le vault reste la source des artefacts"
status: superseded
template_version: 1
kind: decision
supersedes: adr-027
---

# adr-038 · L'état de la plateforme vit dans MongoDB : espaces, conversations, événements d'usage ; le vault reste la source des artefacts

## Porte sur

cap-acces, cap-administration, cap-super-agent, cap-mesure-usage

## Empêche

Un état réparti entre fichiers, mémoire et base, ou un artefact recopié en base qui divergerait du vault.

## Règle

Trois agrégats, chacun un document MongoDB et une frontière transactionnelle : l'espace (trigramme, vault, repositories liés, jetons chiffrés, progression calculée), la conversation (espace, utilisateur pseudonymisé, messages, branche, état), l'événement d'usage ; aucun artefact du vault n'est copié en base, il se lit dans le vault par les scripts d'agf-method (adr-018) ; MongoDB tourne en conteneur en local et sur MongoDB Atlas sur AWS ; connexion en TLS avec vérification du certificat, avec un compte applicatif sans droit d'administration.

## Pourquoi

Le produit garde désormais un état (prd#d25, prd#d30, prd#d31) ; choix du product owner d'agf-studio [déclaré] (2026-10-20) : MongoDB, accès facile et le plus simple ; MongoDB Atlas est au catalogue de l'entreprise, sous réserve de l'accord de l'équipe ABD [document] (ck:4-bases-de-donnees-offre-de-service@3988ff9). Écarté : PostgreSQL (aussi au catalogue, moins naturel pour des conversations), tout garder dans git ou des fichiers (fragile pour les conversations et l'usage).

## Depuis

2026-10-20

## Décidé par

Architect, avec le product owner d'agf-studio
