# Historique : cap-mesure-usage

Décisions et questions sorties de l'artefact ou conservées de la session : répondues, abandonnées, remplacées, corrigées ou jugées utiles à tous.
Ce fichier est écrit par les scripts, jamais à la main.

## Décisions

Origine : cap-mesure-usage · replaced · 2026-11-03 · product owner d'agf-studio · r1
- **d2** · 2026-10-20 · Dans la tranche locale, la mesure se limite à out-001, calculé sur les conversations, et à la conservation des journaux qu'agf-method écrit dans chaque session d'agent, rangés dans MongoDB (adr-018) ; les événements d'usage, les irritants et l'analyse des conversations viennent avec la tranche partagée ; « recherches sans résultat » est retiré des irritants, le produit n'ayant pas de recherche.
  - Raison : Revue du MVP par le coordinateur, acceptée par le product owner d'agf-studio [déclaré] (2026-10-20) : out-001 est une requête sur les conversations et n'a pas besoin d'une chaîne d'événements ; les journaux d'agf-method (usage, feedback) disparaissent avec le conteneur de session, et le product owner choisit de les ranger dans MongoDB, « pas idéal mais le plus rapide ».
  - Alternatives écartées : Un puits de logs distant fourni par agf-method : plus tard, s'il existe. Garder tous les événements dès la tranche locale : écarté.
  - Décidé par : product owner d'agf-studio
  - Remplacée par : cap-mesure-usage#d3

## Questions ouvertes
