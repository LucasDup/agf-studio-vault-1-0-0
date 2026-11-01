---
id: sty-092
type: story
title: "Le contrat space-progress est disponible pour ses deux consommateurs"
status: draft
template_version: 4
requirements: []
depends_on: []
role: builder
repositories: [agf-studio-back]
---

# sty-092 · Le contrat space-progress est disponible pour ses deux consommateurs

## Description

Cette story de livraison applique l'évolution compatible de l'interface space-progress au contrat canonique pour que les constructeurs du back end et du front réalisent la même lecture sans dépendre d'un contrat provisoire.

## Critères d'acceptation

1. **La nouvelle lecture est décrite sans changer les opérations existantes** (`sty-092#c1`)
   **Étant donné** le contrat canonique avant la progression
   **Quand** un consommateur charge la nouvelle version du contrat
   **Alors** il trouve getSpaceProgress, ses paramètres, ses dix types et ses réponses 200, 304, 401, 403, 404 et 503
   **Et** les opérations existantes gardent leurs chemins, schémas et règles d'accès
2. **Les deux constructeurs partagent les cas limites** (`sty-092#c2`)
   **Étant donné** des exemples de progression complète, vide, partielle et indisponible
   **Quand** le contrat est vérifié avec ces exemples
   **Alors** les comptes entiers, l'ordre unique des dix lignes, la complétude et l'erreur sans compte sont vérifiables
   **Et** le contrat distingue les gardes d'accès, le 304 sans corps et l'échec 503 même avec un ancien ETag
3. **La livraison du contrat ne prétend pas livrer la route** (`sty-092#c3`)
   **Étant donné** le back end existant
   **Quand** ses tests et sa construction sont exécutés après l'ajout du contrat
   **Alors** ils passent sans activation de MongoDB, du profil runtime complet ou d'une route factice renvoyant des comptes inventés

## Limites

- Cette tranche ne prouve aucun critère de req-047 : la lecture réelle et son affichage appartiennent aux stories de comportement.
- Le contrat existant de vault-overview reste inchangé.

## Références

- ftr-027 — interface space-progress (`space-progress.yaml`), opération getSpaceProgress
- adr-004 — contrat canonique fourni par le back end
- `agf-studio-back:contracts/openapi.yaml` — contrat OpenAPI 3.1 existant à compléter
- `agf-studio-back:ci/unit` — tests Maven sans Docker dans le runner
- `agf-studio-back:ci/build` — vérification de construction existante
