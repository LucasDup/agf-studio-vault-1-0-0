# Historique : cap-acces

Décisions et questions sorties de l'artefact ou conservées de la session : répondues, abandonnées, remplacées, corrigées ou jugées utiles à tous.
Ce fichier est écrit par les scripts, jamais à la main.

## Décisions

Origine : cap-acces · replaced · - · - · r1
- **d4** · 2026-10-20 · La connexion et l'habilitation sont de la tranche partagée ; la tranche locale n'a aucune connexion, et l'utilisateur est celui du poste.
  - Raison : prd#d32, décision du product owner d'agf-studio [déclaré] (2026-10-20) ; adr-025 porte le profil local.
  - Décidé par : product owner d'agf-studio
  - Remplacée par : cap-acces#d5

## Questions ouvertes

Origine : cap-acces · dropped · - · - · r1
- **q1** · 2026-10-20 · dropped · Le guide contextuel par rôle (FR52-53) existe-t-il au-delà de l'écran « about » ?
  - Posée par : analyste
  - Responsable : analyste
  - Bloquante : non
  - Justification : Non vérifié dans le code.
  - Raison : Doublon de q2, écrite à la main par la session puis réenregistrée par le script.

Origine : cap-acces · dropped · - · - · r1
- **q2** · 2026-10-20 · dropped · Le guide contextuel par rôle (FR52-53) existe-t-il au-delà de l'écran « about » ? Non vérifié dans le code.
  - Posée par : exécution headless
  - Responsable : analyste
  - Bloquante : non
  - Raison : Question sur le guide par rôle de l'ancienne direction ; agf-studio n'a plus de rôles applicatifs ni de guide par rôle, et la capability est réécrite pour agf-studio (prd#d2).

Origine : cap-acces · dropped · - · - · r1
- **q3** · 2026-10-20 · dropped · À propos de req-014 : quels tokens remplacent les valeurs restantes du panneau ? Le panneau écrit en dur 18px et 14px de police, des hauteurs de ligne en pixels (24px, 20px) là où les tokens de typographie donnent un coefficient (1,6), une largeur de 380px, une hauteur maximale de calc(100vh - 80px), une ombre et un décalage de 16 et 64 en TypeScript (bmad-ihm:frontend/src/app/shared/components/role-guide-panel/role-guide-panel.component.scss, bmad-ihm:frontend/src/app/shared/components/role-guide-panel/role-guide-panel.component.ts) [observé]. Les tokens existent pour la police (title-large 18px, body-medium 14px), pour l'espacement (space-4 16px, space-16 64px) et pour l'élévation (bmad-ihm:frontend/src/styles/tokens/) [observé], mais aucun ne vaut 80px ou 380px. Passer à la hauteur de ligne des tokens change la mise en page (28,8px au lieu de 24px) : à confirmer avec le design (product-knowledge/DESIGN.md, cp13). [hypothèse] ac4 associe -16 à space-4 et 64 à space-16.
  - Posée par : exécution headless
  - Responsable : UX designer
  - Bloquante : non
  - Raison : Question sur req-014, retiré par la réorientation en agf-studio (prd#d2) : le guide par rôle et ses tokens ne font plus partie du produit.

Origine : cap-acces · answered · - · - · r1
- **q4** · 2026-10-20 · answered · agf-studio exige-t-il une connexion de l'utilisateur, et par quel moyen (annuaire de l'entreprise ou autre), ou s'ouvre-t-il sans connexion ? Le cadrage dit « qu'ils s'y connectent » [déclaré] sans nommer de moyen ; le code de départ exige une connexion et quatre rôles [document] (PRD, Finalité) ; l'hébergement dans le réseau de l'entreprise (prd#q11) pèse sur la réponse.
  - Posée par : exécution headless
  - Responsable : Architect
  - Bloquante : non
  - Réponse : cap-acces#d3
  - Texte de la réponse : La capability devient « Connexion et accès aux espaces » : connexion par le compte GitHub d'entreprise et le SSO, accès à l'espace d'un trigramme selon son habilitation agf-studio ; d1 reste l'historique de la réécriture précédente.
