---
id: sty-007
type: story
title: "Le contrat OpenAPI du back end décrit les cinq routes de lecture d'un vault"
status: draft
template_version: 3
requirements: []
depends_on: []
role: builder
repositories: [bmad-ihm]
---

# sty-007 · Le contrat OpenAPI du back end décrit les cinq routes de lecture d'un vault

## Description

Cette story applique les cinq évolutions de contrat de la feature en recopiant ses fichiers dans le fichier OpenAPI du repository, qui devient la référence ; elle n'a pas de requirement, car elle ne porte aucun comportement.

## Critères d'acceptation

1. **Le fichier décrit exactement les cinq routes** (`sty-007#c1`)
   **Étant donné** les cinq fichiers de contrat du dossier `contracts/` de la feature
   **Quand** on lit le fichier OpenAPI du repository
   **Alors** il décrit les routes des contrats `vaults`, `artifact-list`, `artifact`, `artifact-links` et `artifact-history`, avec les paramètres, les réponses et les erreurs de ces fichiers
   **Et** il ne décrit aucune autre route
2. **Le schéma d'erreur commun est écrit une seule fois** (`sty-007#c2`)
   **Étant donné** les cinq fichiers de la feature, qui répètent chacun le schéma d'erreur
   **Quand** on lit le fichier OpenAPI du repository
   **Alors** le schéma d'erreur y figure une seule fois
   **Et** chaque réponse d'erreur le désigne
3. **Un fichier qui n'est pas un OpenAPI valide fait échouer les tests** (`sty-007#c3`)
   **Étant donné** le fichier OpenAPI du repository
   **Quand** la suite de tests du back end s'exécute
   **Alors** un test lit le fichier et passe quand c'est un OpenAPI 3.1 valide
   **Et** ce test échoue quand on y casse un champ obligatoire
4. **Les points « à préciser » restent marqués** (`sty-007#c4`)
   **Étant donné** un point que les fichiers de la feature laissent « à préciser », avec la question qui le porte (par exemple le format du nom d'un vault)
   **Quand** le fichier OpenAPI du repository est lu
   **Alors** la mention « à préciser » et la question citée y figurent aussi

## Limites

- À ne pas modifier : les cinq fichiers du dossier `contracts/` de la feature, qui restent la source des évolutions de contrat de cette feature.

## Références

- adr-036 — le contrat d'une feature s'écrit d'abord dans son dossier `contracts/`, puis la première story le copie dans le fichier du code
- contrat `vaults` (`vaults.yaml`) — liste des vaults configurés
- contrat `artifact-list` (`artifact-list.yaml`) — liste des artefacts d'un vault
- contrat `artifact` (`artifact.yaml`) — page d'un artefact
- contrat `artifact-links` (`artifact-links.yaml`) — liens sortants et entrants
- contrat `artifact-history` (`artifact-history.yaml`) — modifications d'un artefact
