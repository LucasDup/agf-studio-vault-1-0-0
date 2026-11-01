# Historique : cap-historique

Décisions et questions sorties de l'artefact ou conservées de la session : répondues, abandonnées, remplacées, corrigées ou jugées utiles à tous.
Ce fichier est écrit par les scripts, jamais à la main.

## Décisions

## Questions ouvertes

Origine : cap-historique · answered · - · - · r1
- **q1** · 2026-10-20 · answered · Quel script d'agf-method donne l'historique git d'un artefact et le diff entre deux versions ? `vault_git.py --help` ne liste que status, save et init [observé] : aucune commande ne lit l'historique d'un fichier. Selon la décision 6 du cadrage [déclaré], la lacune est remontée comme feedback à agf-method et comme gap dans l'inbox de l'umbrella, pas comblée dans agf-studio.
  - Posée par : exécution headless
  - Responsable : Architect
  - Bloquante : non
  - Réponse : cap-historique#d2
  - Texte de la réponse : [déclaré] (product owner d'agf-studio, 2026-10-21) Aucun script d'agf-method ne lit l'historique git d'un fichier ni un diff entre deux versions ; agf-studio les lit lui-même avec JGit sur le clone du vault (adr-017), par exception à prd#d5. La lacune est remontée à agf-method en feedback.

Origine : cap-historique · answered · - · - · r1
- **q2** · 2026-10-20 · answered · Comment l'application désigne-t-elle qui a modifié un artefact : l'auteur du commit tel que git l'enregistre, ou un rôle ? Les artefacts de la méthode désignent les personnes par leur rôle, jamais par leur nom [document] (agf-method/conventions.md), alors que git enregistre le nom de l'auteur [hypothèse] ; le cadrage demande « qui a modifié » [déclaré].
  - Posée par : exécution headless
  - Responsable : product owner
  - Bloquante : non
  - Réponse : cap-historique#d3
  - Texte de la réponse : [déclaré] (product owner d'agf-studio, 2026-10-21) L'auteur d'une modification est montré tel que git l'enregistre, puisque les commits d'un espace portent l'identité de l'utilisateur qui a demandé le changement (prd#d30) ; le nommage par rôle de la méthode vaut pour le texte des artefacts, pas pour l'écran d'historique.
