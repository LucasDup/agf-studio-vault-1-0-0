---
id: sty-096
type: story
title: "Le contrat public v2 décrit tous les parcours des conversations durables"
status: done
template_version: 1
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

## À préserver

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
- **d3** · 2026-11-02 · Verdict global : excellent — sty-096 est vérifiée et intégrée localement dans agf-studio-back@39643dc. [observé] c1 : les 16 routes v2 et 28 composants nommés sont appliqués depuis le fragment accepté, avec découverte, contexte, messages, flux, revues, approbations, opérations et fermeture. c2 : les exemples distinguent publication en attente, résultat inconnu, perte et nettoyage incomplet. c3 : chaque route et composant v1 du main 859eec2 est conservé sémantiquement, y compris la connexion et le rafraîchissement ; aucune route auxiliaire n’est publique. c4 : les bornes de pagination et les refus avant données, cache, flux ou mutation sont décrits et contrôlés par les tests de contrat. [mesure] 369 tests combinés dans 21 classes sans échec, erreur ni test ignoré ; packaging réussi.
  - Raison : Revue indépendante du fragment v2, des exemples et de l’application additive au contrat canonique. Les extensions de session et de jetons du main sont conservées ; seule l’extension de migration v2 est ajoutée. L’orchestrateur a accepté les preuves et autorisé la clôture. Preuves : /tmp/agf-protocol-combined-tests/summary.json ; /tmp/agf-protocol-combined-build.log ; /private/tmp/agf-protocol-final-review/MergeContracts.java. Il s’agit d’une livraison de contrat, sans prétendre livrer ses handlers ni la migration complète du client.
  - Décidé par : reviewer
- **d4** · 2026-11-02 · Passage au statut done confirmé : Chaque critère cité et chaque vérification propre à la story a été vérifié, ou une exception acceptée est enregistrée dans une décision. ; La story n'est jamais remise au goût d'un template plus récent une fois `done`.
  - Raison : confirmé par reviewer
  - Décidé par : reviewer
