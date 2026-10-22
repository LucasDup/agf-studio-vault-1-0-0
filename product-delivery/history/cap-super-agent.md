# Historique : cap-super-agent

Décisions et questions sorties de l'artefact ou conservées de la session : répondues, abandonnées, remplacées, corrigées ou jugées utiles à tous.
Ce fichier est écrit par les scripts, jamais à la main.

## Décisions

Origine : cap-super-agent · replaced · - · - · r1
- **d2** · 2026-10-20 · La capability devient « Discussion avec les agents » : tous les agents de la méthode, le super agent en tête, lisent et écrivent les artefacts de l'espace pour l'utilisateur, sur une branche par conversation fusionnée par le bot ; l'identifiant cap-super-agent est gardé pour ne pas déplacer req-029.
  - Raison : Réorientation d'agf-studio en plateforme (prd#d12, prd#d13, prd#d30) [déclaré] ; carte des capabilities approuvée par le product owner d'agf-studio le 2026-10-20. Réponse à cap-super-agent#q1 : oui, les agents écrivent les artefacts.
  - Alternatives écartées : Créer une capability cap-discussion-agents et retirer cap-super-agent : écarté, cela obligeait à déplacer req-029 pour un simple nom.
  - Décidé par : product owner d'agf-studio
  - Remplacée par : cap-super-agent#d3

## Questions ouvertes

Origine : cap-super-agent · answered · - · - · r1
- **q1** · 2026-10-20 · answered · La discussion avec le super agent peut-elle modifier un artefact, ou seulement l'expliquer et y répondre ? Le cadrage dit « interagir directement avec ces artefacts » [déclaré] ; le PRD écrit que les agents agiront plus tard par le super agent depuis le produit [déclaré], alors qu'agf-studio est une vue en lecture [document] : le périmètre exact de l'interaction reste à fixer.
  - Posée par : exécution headless
  - Responsable : product owner
  - Bloquante : non
  - Réponse : cap-super-agent#d2
  - Texte de la réponse : La capability devient « Discussion avec les agents » : tous les agents de la méthode, le super agent en tête, lisent et écrivent les artefacts de l'espace pour l'utilisateur, sur une branche par conversation fusionnée par le bot ; l'identifiant cap-super-agent est gardé pour ne pas déplacer req-029.
