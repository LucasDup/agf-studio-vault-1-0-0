---
id: adr-043
type: adr
title: "Le même conteneur tourne en local et sur EKS, le front derrière CloudFront ; les appels de scripts restent bornés et validés"
status: superseded
template_version: 1
kind: decision
supersedes: adr-033
---

# adr-043 · Le même conteneur tourne en local et sur EKS, le front derrière CloudFront ; les appels de scripts restent bornés et validés

## Porte sur

all

## Empêche

Un back end configuré différemment en local et sur le serveur, ou un appel de script d'agf-method sans borne sur un serveur partagé.

## Règle

Le back end est une seule image de conteneur, lancée en local et sur EKS avec la même configuration, aux valeurs près fournies par l'environnement ; le front est servi en fichiers statiques derrière CloudFront ; les clones des vaults vivent sur un volume persistant du pod du back end ; les appels aux scripts d'agf-method gardent les règles d'adr-033 (vault et clé validés, délai de 10 s, pool borné), sauf l'écoute sur 127.0.0.1 seulement, qui ne vaut plus qu'en local.

## Pourquoi

Hébergement décidé par le product owner d'agf-studio [déclaré] (prd#d21) ; EKS, Kubernetes et CloudFront sont non documentés dans les contraintes d'entreprise (architecture#q28 à venir). Un déploiement partagé attend la revue de l'exception adr-032 (2026-11-15). Remplace adr-033, dont l'écoute locale seule ne tient plus sur un serveur.

## Depuis

2026-10-20

## Décidé par

Architect, avec le product owner d'agf-studio
