# Historique : experience

Décisions et questions sorties de l'artefact ou conservées de la session : répondues, abandonnées, remplacées, corrigées ou jugées utiles à tous.
Ce fichier est écrit par les scripts, jamais à la main.

## Décisions

## Questions ouvertes

Origine : experience · corrected
- **q7** · 2026-10-20 · open · Le guide du rôle contient des consignes qui ne correspondent plus aux écrans ni au PRD : il demande à l'Admin d'utiliser « Ajouter un projet » (le bouton s'appelle « Onboarder un nouveau projet »), dit qu'une demande de modification « génère automatiquement une PR Git » (le produit n'écrit rien dans le dépôt, q4 du PRD), renvoie à une section « Changements appliqués sur ce projet » (le cockpit affiche « Changements appliqués » avec un texte provisoire) et à des ordres de dashboard à vérifier (bmad-ihm:frontend/src/app/shared/components/role-guide-panel/role-guide-panel.component.ts). Qui met à jour ce contenu et d'après quelle source ?
  - Posée par : exécution headless
  - Responsable : responsable produit
  - Bloquante : non

Origine : experience · corrected
- **q11** · 2026-10-20 · open · Plusieurs libellés de l'interface s'écartent du product glossary ou de la spécification UX : « Administrateur » (pastille de rôle) pour Admin, « Ségrégation des Devoirs » pour séparation des tâches, « four-eyes » pour validation à quatre yeux, « Change proposal » et « Changements en cours » pour demande de modification, et des boutons « OK », « Confirmer » et « Soumettre » que la spécification proscrit au profit de l'action précise. Le message de succès de l'approbation n'a pas non plus la forme de la spécification (« entrée tracée journal » au lieu de « dans le journal »). Quels libellés l'équipe veut-elle retenir ?
  - Posée par : exécution headless
  - Responsable : responsable produit
  - Bloquante : non

Origine : experience · corrected
- **q10** · 2026-10-20 · open · Les identifiants de test de ce document sont à ajouter dans le code : une seule balise data-testid existe aujourd'hui, export-forensic-button, sur le bouton d'export de la liste des artefacts (bmad-ihm:frontend/src/app/features/artifacts/artifact-list/artifact-list.component.html), et son nom ne suit pas la forme <écran>-<élément>. Garde-t-on ce nom tel quel, puisqu'un test peut déjà le cibler, et qui ajoute les autres au fil des tickets ?
  - Posée par : exécution headless
  - Responsable : responsable produit
  - Bloquante : non
