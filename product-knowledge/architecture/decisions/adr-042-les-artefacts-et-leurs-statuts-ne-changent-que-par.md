---
id: adr-042
type: adr
title: "Les artefacts et leurs statuts ne changent que par les skills d'agf-method lancés par les agents"
status: superseded
template_version: 1
kind: decision
supersedes: adr-017
---

# adr-042 · Les artefacts et leurs statuts ne changent que par les skills d'agf-method lancés par les agents

## Porte sur

all

## Empêche

Deux chemins d'écriture d'un artefact, l'un par un écran d'agf-studio, l'autre par un skill, qui feraient diverger le vault des règles de la méthode.

## Règle

Le code propre d'agf-studio n'écrit jamais un fichier d'artefact, une entrée ou un statut ; toute écriture dans le vault vient d'un agent qui exécute un skill d'agf-method dans le worktree de sa conversation ; agf-studio orchestre (sessions, relecture, fusion) et lit le vault par les scripts d'agf-method (adr-018).

## Pourquoi

Réorientation en plateforme : les agents écrivent les artefacts (prd#d12, cap-super-agent) ; règle de la factory : agf-method possède le format du vault [déclaré] (prd#d5). Remplace adr-017, qui interdisait au produit de changer un statut quand il n'était qu'une vue en lecture.

## Depuis

2026-10-20

## Décidé par

Architect, avec le product owner d'agf-studio
