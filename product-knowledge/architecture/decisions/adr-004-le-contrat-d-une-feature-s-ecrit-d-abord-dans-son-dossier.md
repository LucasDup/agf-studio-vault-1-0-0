---
id: adr-004
type: adr
title: "Le contrat d'une feature s'écrit d'abord dans son dossier contracts/, puis est copié dans agf-studio-back:contracts/openapi.yaml par la première story ; chaque fichier de contrat est complet et ses schémas partagés sont identiques"
status: accepted
template_version: 1
kind: decision
supersedes: null
accepted_on: 2026-10-21
decided_by: "exécution headless"
review_before: null
---

# adr-004 · Le contrat d'une feature s'écrit d'abord dans son dossier contracts/, puis est copié dans agf-studio-back:contracts/openapi.yaml par la première story ; chaque fichier de contrat est complet et ses schémas partagés sont identiques

## Porte sur

all

## Empêche

Un fichier OpenAPI attendu dans un repository que le produit n'a plus, ou deux fichiers de contrat dont la fusion par le contrôle de contrat perd un paramètre ou garde la mauvaise version d'un schéma partagé.

## Règle

Le fichier de contrat d'une feature, un par contrat dans le dossier contracts/ de la feature, est la source tant que le fichier du code n'existe pas ; la première story le copie dans agf-studio-back:contracts/openapi.yaml, qui devient la référence ; une feature qui change ensuite des routes écrit ses propres fichiers, avec les seules sections changées. Un fichier de contrat complet ne référence que ses components.schemas, jamais components.parameters ni components.responses ; un schéma du même nom (Problem) est identique dans chaque fichier où il figure.

## Pourquoi

Les repositories du produit sont agf-studio-back et agf-studio-front (ftr-003#d9) [déclaré] ; agf-studio-back:ci/contract attend contracts/openapi.yaml et fusionne les fichiers de contrat complets par leurs paths et leurs components.schemas seulement, le dernier schéma du même nom l'emportant [observé]. Garde la règle d'un ADR regroupé depuis et en change le chemin.
