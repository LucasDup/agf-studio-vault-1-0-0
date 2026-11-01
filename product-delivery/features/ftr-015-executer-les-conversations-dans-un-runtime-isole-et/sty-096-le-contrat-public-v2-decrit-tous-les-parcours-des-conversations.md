---
id: sty-096
type: story
title: "Le contrat public v2 décrit tous les parcours des conversations durables"
status: draft
template_version: 4
requirements: []
depends_on: []
role: builder
repositories: [agf-studio-back]
---

# sty-096 · Le contrat public v2 décrit tous les parcours des conversations durables

## Description

Cette story de livraison applique la nouvelle famille publique nécessaire au client durable, en laissant les consommateurs v1 inchangés.

## Critères d'acceptation

1. **Famille complète** (`sty-096#c1`)
   **Étant donné** les routes et schémas publics v2
   **Quand** le contrat canonique est appliqué
   **Alors** la découverte, liste, détail, contexte, messages, SSE, revues, approbations, opérations, confirmation et fermeture sont décrits avec leurs refus

2. **Résultats durables distincts** (`sty-096#c2`)
   **Étant donné** une approbation en attente de push, une fusion unknown et un nettoyage en attente
   **Quand** les exemples sont validés
   **Alors** aucun n'est confondu avec une publication prouvée, une reprise perdue ou un abandon terminé

3. **Compatibilité v1** (`sty-096#c3`)
   **Étant donné** les consommateurs et tests contractuels v1 existants
   **Quand** les routes v2 sont ajoutées
   **Alors** leurs contrats et sémantiques ne changent pas, et aucune route auxiliaire ne devient publique

4. **Bornes et autorisation** (`sty-096#c4`)
   **Étant donné** un curseur ou contexte d'un autre espace et un fournisseur d'autorisation absent
   **Quand** les exemples négatifs et schémas sont vérifiés
   **Alors** les refus précèdent cache/SSE/mutation et les listes/messages sont paginés sans perte silencieuse

## Limites

- Le profil éphémère et ses consommateurs v1 gardent leur comportement ; aucun enabler n'active seul le profil complet.

## Références

- interface conversations (`conversations-v2.json`) — découverte et famille complète v2
- ftr-015#d1
- agf-studio-back:contracts/openapi.yaml — référence publique existante
