---
id: sty-096
type: story
title: "Le contrat public v2 décrit tous les parcours des conversations durables"
status: in-progress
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

## Décisions

- **d1** · 2026-11-02 · Verdict global : bon — Famille publique v2 complète, contextes requis/nullable et autorisation avant données ; v1 inchangée, états inconnus distincts et pagination vérifiables.
  - Raison : Revue indépendante de cette story, de ses références et des six gates ready ; critères observables, tranche bornée, portée complète et dépendances vérifiées. Aucun constat élevé ou critique. Préparation acceptée par l’orchestrateur, sans preuve d’implémentation ni approbation humaine.
  - Décidé par : reviewer
- **d2** · 2026-11-02 · Passage au statut ready confirmé pour les stories de ftr-015 : Le titre dit ce qui existe ou fonctionne une fois la story terminée, et la description tient en une phrase. ; Le champ `requirements` n'est pas vide, ou la description dit pourquoi la story ne concerne que la livraison (migration, drapeau, mise en place). ; Les critères d'acceptation sont cités sous la forme `req-<nnn>#acN` (ils se résolvent dans les requirements liés, aucun n'est copié) ou sont des vérifications propres à la story écrites en Gherkin français ; l'un des deux au moins existe. ; La story est une tranche qu'une seule session peut planifier et terminer, et chaque critère est vérifiable sans avoir écrit le code. ; Chaque hypothèse est tranchée avec l'utilisateur ou gardée comme une décision étiquetée `[hypothèse]`. ; La checklist est validée.
  - Raison : confirmé par reviewer
  - Décidé par : reviewer
