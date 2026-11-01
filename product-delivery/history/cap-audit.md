# Historique : cap-audit

Décisions et questions sorties de l'artefact ou conservées de la session : répondues, abandonnées, remplacées, corrigées ou jugées utiles à tous.
Ce fichier est écrit par les scripts, jamais à la main.

## Décisions

## Questions ouvertes

Origine : cap-audit · dropped · - · - · r1
- **q1** · 2026-10-20 · dropped · À propos de req-002 : l'image du job (maven:3.9-eclipse-temurin-21) fournit-elle déjà OpenSSL et unzip ? Le scénario les exige dans le PATH (bmad-ihm:frontend/e2e/tests/acr/acr3-forensic-export-verifiable-offline.spec.ts) [observé] ; le job n'installe que nodejs et postgresql-client (bmad-ihm:.gitlab-ci.yml) [observé]. [hypothèse] OpenSSL est déjà dans l'image, ce qui ne prouve pas la vérification sur un runner qui ne l'embarque pas.
  - Posée par : exécution headless
  - Responsable : sponsor
  - Bloquante : non
  - Raison : Capability retirée par la réorientation vers agf-studio (prd#d19) ; la question n'a plus d'objet

Origine : cap-audit · dropped · - · - · r1
- **q2** · 2026-10-20 · dropped · À propos de req-008 : l'échec de capture doit-il être une entrée signée du journal d'approbations ou un affichage tiré du journal du système, et quels rôles le voient ? Aujourd'hui l'échec n'est écrit que dans le journal du système et pas dans le journal d'approbations [document] (opp-002) ; l'audit trail est servi aux rôles Lecteur, Validateur et Auditeur (bmad-ihm:backend/src/main/java/tech/bank/bmadihm/adapter/in/web/artifact/ArtifactAuditTrailController.java) [observé]. adr-097 réserve le journal d'approbations aux décisions de gouvernance : un échec technique en est-il une ? « audit trail » manque au product glossary (le code et l'interface l'emploient).
  - Posée par : exécution headless
  - Responsable : architecte
  - Bloquante : non
  - Raison : Capability retirée par la réorientation vers agf-studio (prd#d19) ; la question n'a plus d'objet

Origine : cap-audit · dropped · - · - · r1
- **q3** · 2026-10-20 · dropped · À propos de req-012 : l'échec réseau est-il déjà couvert, et que reste-t-il à corriger ? Les échecs de la demande et du téléchargement affichent déjà un message et rendent le bouton (bmad-ihm:frontend/src/app/features/dashboard/auditor-dashboard/auditor-dashboard.component.ts, bmad-ihm:frontend/src/app/features/artifacts/artifact-list/artifact-list.component.ts) [observé], contrairement à ce que disait la revue de code de la Story 4.5 [document] (opp-003). Restent deux trous [observé] : une réponse sans contenu ne produit aucun fichier mais affiche le message de réussite, et une exception de création de l'adresse locale du fichier ou du clic laisse le bouton désactivé. ac1 et ac2 fixent donc un comportement existant ; ac3 et ac4 sont les écarts. Le même code est copié dans trois composants, dont l'export du journal du système de cap-administration (bmad-ihm:frontend/src/app/features/admin/system-logs/system-logs.component.ts).
  - Posée par : exécution headless
  - Responsable : sponsor
  - Bloquante : non
  - Raison : Capability retirée par la réorientation vers agf-studio (prd#d19) ; la question n'a plus d'objet
