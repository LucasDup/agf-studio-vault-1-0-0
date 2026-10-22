---
id: adr-053
type: adr
title: "Deux profils d'un même back end : local sans connexion, un espace déclaré dans la configuration, l'utilisateur du poste ; partagé avec la connexion GitHub et les espaces de MongoDB"
status: superseded
template_version: 1
kind: decision
supersedes: null
---

# adr-053 · Deux profils d'un même back end : local sans connexion, un espace déclaré dans la configuration, l'utilisateur du poste ; partagé avec la connexion GitHub et les espaces de MongoDB

## Porte sur

all

## Empêche

Un premier utilisateur qui attend la connexion GitHub, l'habilitation, les jetons GitLab et l'hébergement pour parler au super agent, ou deux codes distincts pour le poste et le serveur.

## Règle

Le même back end (adr-043) tourne sous deux profils. Profil local : aucune connexion, un seul espace déclaré dans la configuration du poste avec le chemin de son clone, aucun jeton GitLab, l'identité des commits lue dans la configuration git du poste, la fusion faite dans ce clone sans push, l'écoute sur 127.0.0.1 seulement, MongoDB en conteneur. Profil partagé : adr-041 (connexion et habilitation), adr-048 (push et fusion avec le jeton du vault), adr-052 (jetons chiffrés) et les espaces de MongoDB (adr-038). Les ports sont les mêmes ; seuls les adapters d'identité et d'espace git changent de réglage. Dans la tranche locale, la branche principale du clone n'est pas protégée et aucun jeton ne fusionne.

## Pourquoi

Tranches du product owner d'agf-studio [déclaré] (prd#d32, 2026-10-20) : le premier utilisateur de kpi-001 est l'équipe sur son propre vault. adr-024 avait raison pour le poste et adr-041 pour le serveur : les deux deviennent des profils. Décidé avec le product owner le 2026-10-20.

## Depuis

2026-10-20

## Décidé par

Architect, avec le product owner d'agf-studio
