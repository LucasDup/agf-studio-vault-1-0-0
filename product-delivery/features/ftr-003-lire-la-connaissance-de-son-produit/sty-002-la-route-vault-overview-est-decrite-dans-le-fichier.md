---
id: sty-002
type: story
title: "La route vault-overview est décrite dans le fichier OpenAPI"
status: draft
template_version: 3
requirements: []
depends_on: [sty-001]
role: builder
repositories: [agf-studio-back]
---

# sty-002 · La route vault-overview est décrite dans le fichier OpenAPI

## Description

Story de livraison sans requirement propre : elle ajoute au fichier OpenAPI du back end la route de l'aperçu d'un vault, écrite pour cette feature, que les stories de l'aperçu lisent.

## Critères d'acceptation

1. **Le fichier OpenAPI décrit la route de l'aperçu** (`sty-002#c1`)
   **Étant donné** le fichier de contrat `vault-overview` du dossier `contracts/` de la feature, évolution compatible
   **Quand** le fichier OpenAPI du back end est ouvert
   **Alors** il décrit la route de l'aperçu d'un vault avec les comptes par type et par statut, les trois groupes, les paramètres et la forme de l'erreur du fichier de contrat
2. **Le fichier OpenAPI reste valide** (`sty-002#c2`)
   **Étant donné** le fichier OpenAPI du back end avec la route de l'aperçu
   **Quand** un outil de validation OpenAPI le lit
   **Alors** il le déclare valide
   **Et** les routes déjà décrites n'ont pas changé

## Limites

- À ne pas modifier : le fichier de contrat de la feature, ni les autres routes du fichier OpenAPI.

## Références

- adr-036 — chaque feature écrit son fichier de contrat, le code reste la référence
- contrat vault-overview (`vault-overview.yaml`) — aperçu d'un vault
