---
id: sty-001
type: story
title: "Le fichier OpenAPI du back end existe et porte le contrat vaults"
status: draft
template_version: 3
requirements: []
depends_on: []
role: builder
repositories: [agf-studio-back]
---

# sty-001 · Le fichier OpenAPI du back end existe et porte le contrat vaults

## Description

Story de livraison sans requirement propre : elle crée le fichier OpenAPI du back end à partir du fichier de contrat de la feature et y met la route des vaults configurés, que les autres stories de la feature lisent.

## Critères d'acceptation

1. **Le fichier OpenAPI existe et décrit la route des vaults** (`sty-001#c1`)
   **Étant donné** le fichier de contrat `vaults` du dossier `contracts/` de la feature, évolution compatible
   **Quand** le fichier OpenAPI du back end est ouvert
   **Alors** il décrit la route de liste des vaults configurés avec les paramètres, la forme de la réponse et la forme de l'erreur du fichier de contrat
2. **Le fichier OpenAPI est valide** (`sty-001#c2`)
   **Étant donné** le fichier OpenAPI du back end
   **Quand** un outil de validation OpenAPI le lit
   **Alors** il le déclare valide

## Limites

- À ne pas modifier : le fichier de contrat de la feature, qui reste la source de la forme du contrat.

## Références

- adr-036 — la première story copie le contrat de la feature dans le fichier OpenAPI du code
- contrat vaults (`vaults.yaml`) — liste des vaults configurés
