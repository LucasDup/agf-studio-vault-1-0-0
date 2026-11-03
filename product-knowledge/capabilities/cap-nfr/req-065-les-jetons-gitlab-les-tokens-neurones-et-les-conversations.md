---
id: req-065
type: requirement
title: Les jetons GitLab, les tokens Neurones et les conversations sont chiffrés en base
status: proposed
template_version: 4
kind: non-functional
provenance: null
slice: null
opportunities:
  - opp-029
features:
  - ftr-009
replaces: req-033
adrs: [adr-019, adr-006]
---

# req-065 · Les jetons GitLab, les tokens Neurones et les conversations sont chiffrés en base

## Requirement

Le système doit chiffrer en base les jetons GitLab des espaces, le token Neurones de chaque membre et le contenu des messages des conversations.

## Catégorie

sécurité

## Seuil

100 % des jetons GitLab, des tokens Neurones et des contenus de messages sont chiffrés en AES-256-GCM, chacun avec la version de sa clé ; 0 de ces champs n'est lisible en clair `[document]` (`ck:7-securite#7-2-cryptographie/chiffrement-symetrique-aes-gcm-256-obligatoire@1fa9067`).

## Vérification

Inspection automatisée de la base de recette après un parcours complet, qui saisit les jetons GitLab d'un espace et le token Neurones d'au moins un membre : chaque champ concerné est un chiffré qui porte une version de clé et ne contient aucune valeur connue du parcours ; le développeur produit le rapport à chaque version.
