# Historique : prd

Décisions et questions sorties de l'artefact ou conservées de la session : répondues, abandonnées, remplacées, corrigées ou jugées utiles à tous.
Ce fichier est écrit par les scripts, jamais à la main.

## Décisions

Origine : prd · replaced
- **d1** · 2026-10-20 · Revue critique du PRD en l'état draft : aucun constat critique ; le PRD tient comme base de travail, avec sept questions ouvertes non bloquantes et un tag [hypothèse].
  - Raison : Checklist du PRD parcourue puis revue critique, exécutées l'une après l'autre en exécution headless ; les écarts entre les documents de planification et le code sont portés par les questions q2, q3, q4 et q5.
  - Décidé par : exécution headless

Origine : prd · replaced
- **d3** · 2026-10-20 · Le produit s'appelle agf-studio.
  - Raison : Décision 2 du cadrage d'agf-studio [déclaré] (product owner d'agf-studio, 2026-10-20) : nom choisi après un brainstorming de noms (la lecture d'un corpus, la trame des liens, l'orientation, la lumière sur le vault) ; la forme agf-<mot> suit les repositories de la factory (agf-method, agf-builder, agf-tester, agf-orchestrator).
  - Alternatives écartées : agf-trame et agf-atlas, les deux autres finalistes du brainstorming.
  - Décidé par : exécution headless

Origine : prd · replaced
- **d10** · 2026-10-20 · Le travail de delivery de l'ancienne direction est remis à plat : les features ftr-001 à ftr-004 et leurs stories sont dropped, leurs requirements retired, les opportunities opp-001 à opp-012 dropped ; aucun fichier n'est supprimé.
  - Raison : Décision 4 du cadrage d'agf-studio [déclaré] (product owner d'agf-studio, 2026-10-20, inbox/cadrage-agf-studio-2026-10-20.md). Ce qu'on abandonne : livrer la chaîne de preuve de BMAD-IHM.
  - Décidé par : coordinateur

Origine : prd · corrected
- **d11** · 2026-10-20 · Toute la livraison est retirée du vault : les dossiers des features et de leurs stories sont supprimés, ainsi que les contrats OpenAPI de la dernière feature ; les requirements ne sont plus rangés dans aucune feature et gardent leur statut ; les opportunities restent comme d'avance. La livraison reprendra une fois la connaissance produit terminée.
  - Raison : Demande du product owner d'agf-studio [déclaré] (2026-10-20) : finir la connaissance produit avant toute livraison, et supprimer les fichiers plutôt que de les passer en dropped, par exception à la règle de la méthode. La décision remplacée disait qu'aucun fichier n'était supprimé.
  - Remplace : prd#d10
  - Décidé par : product owner d'agf-studio

Origine : prd · replaced
- **d7** · 2026-10-20 · La discussion avec le super agent est dans le périmètre du PRD mais hors de la première feature ; son runtime est une question ouverte pour l'Architect.
  - Raison : Décision 7 du cadrage d'agf-studio [déclaré] (product owner d'agf-studio, 2026-10-20) : le runtime envisagé (Claude Agent SDK, Copilot SDK, proxy LiteLLM de l'entreprise) reste à trancher. Ce qu'on diffère : l'interaction directe avec les artefacts, au profit d'une première feature de lecture.
  - Décidé par : exécution headless

## Questions ouvertes

Origine : prd · corrected
- **q1** · 2026-10-20 · open · Quel KPI de succès (north star) retenir pour BMAD-IHM ? Deux candidats viennent des sources : le cycle de préparation d'audit divisé par 5 (brief, 2026-05-10, indicateur primaire) et l'usage spontané de l'export auditeur par la Direction des Risques et de la Conformité lors d'un audit réel (PRD BMAD, 2026-10-14, « seule métrique qui prouve la valeur »). Aucune référence chiffrée du cycle actuel n'existe dans les sources : « plusieurs semaines » n'est pas une mesure.
  - Posée par : exécution headless
  - Responsable : sponsor
  - Bloquante : non

Origine : prd · dropped
- **q1** · 2026-10-20 · dropped · Quel KPI de succès (north star) retenir pour BMAD-IHM ? Deux candidats viennent des sources : le cycle de préparation d'audit divisé par 5 (brief, 2026-05-10, indicateur primaire) et l'usage spontané de l'export forensique par la Direction des Risques et de la Conformité lors d'un audit réel (PRD BMAD, 2026-10-14, « seule métrique qui prouve la valeur »). Aucune référence chiffrée du cycle actuel n'existe dans les sources : « plusieurs semaines » n'est pas une mesure.
  - Posée par : exécution headless
  - Responsable : sponsor
  - Bloquante : non
  - Raison : Question de l'ancienne direction (BMAD-IHM) : la réorientation vers agf-studio (prd#d2) la rend caduque ; un KPI de succès est reposé pour agf-studio.

Origine : prd · dropped
- **q2** · 2026-10-20 · dropped · Le produit est-il mono-projet ou multi-projet aujourd'hui ? Le brief et le PRD BMAD disent mono-projet en v1 et multi-projet en v2, mais le code stocke plusieurs projets onboardés (table des projets, routes par identifiant de projet, vue « Mes projets ») sans limite visible à un seul.
  - Posée par : exécution headless
  - Responsable : sponsor
  - Bloquante : non
  - Raison : Question de l'ancienne direction (BMAD-IHM) sur le nombre de projets du code hérité : la réorientation vers agf-studio (prd#d2) la rend caduque.

Origine : prd · dropped
- **q3** · 2026-10-20 · dropped · Un même utilisateur peut-il cumuler les rôles Lecteur et Validateur ? Le PRD BMAD (matrice des rôles) l'autorise pour les BA, PO et PM, mais le code rejette tout cumul de deux rôles ou plus et traite les quatre rôles comme strictement exclusifs.
  - Posée par : exécution headless
  - Responsable : sponsor
  - Bloquante : non
  - Raison : Question de l'ancienne direction (BMAD-IHM) sur le cumul des rôles Lecteur et Validateur : la réorientation vers agf-studio (prd#d2) abandonne la séparation des tâches.

Origine : prd · dropped
- **q4** · 2026-10-20 · dropped · Le produit est-il « read-only » vis-à-vis du dépôt Git source ? Le PRD BMAD annonce en périmètre MVP des connecteurs read-only sans aucun connecteur d'écriture, alors que l'arbitrage du 2026-08-07 et le code autorisent un commentaire sur le commit de l'artefact (permission d'écriture de contenu accordée à l'application, limitée par un test d'architecture). La frontière à poser dans le périmètre est à confirmer.
  - Posée par : exécution headless
  - Responsable : sponsor
  - Bloquante : non
  - Raison : Question de l'ancienne direction (BMAD-IHM) sur l'écriture dans le repository git source : agf-studio est une vue en lecture (prd#d2), la frontière est posée dans le périmètre.

Origine : prd · dropped
- **q5** · 2026-10-20 · dropped · Quel document fait foi sur l'intention produit : le brief (2026-05-10) ou le PRD BMAD (révisé jusqu'au 2026-10-14) ? Le brief n'a pas suivi les révisions du PRD : il décrit encore une Pull Request générée pour chaque demande de modification, une séparation des tâches sur deux couches, des connecteurs en lecture et écriture et trois scénarios d'acceptation, là où le PRD décrit un objet natif sans écriture Git, une couche unique et quatre scénarios.
  - Posée par : exécution headless
  - Responsable : sponsor
  - Bloquante : non
  - Raison : Question de l'ancienne direction (BMAD-IHM) sur le document qui fait foi entre le brief et le PRD BMAD : le cadrage d'agf-studio (2026-10-20) devient la source, et les deux documents ne restent cités que comme origine du code.

Origine : prd · dropped
- **q6** · 2026-10-20 · dropped · Le produit est-il déjà utilisé par de vrais utilisateurs, et combien de projets sont onboardés ? Le README annonce « Epic 1 en cours » alors que le suivi de livraison marque les cinq epics en cours avec toutes leurs stories terminées ; aucune source ne donne de mesure d'usage, ce qui empêche de fixer une référence pour les indicateurs d'adoption.
  - Posée par : exécution headless
  - Responsable : sponsor
  - Bloquante : non
  - Raison : Question de l'ancienne direction (BMAD-IHM) sur l'usage réel du produit hérité : la réorientation vers agf-studio (prd#d2) la rend caduque.

Origine : prd · dropped
- **q7** · 2026-10-20 · dropped · Quelle échéance pour les engagements que le code ne peut pas livrer : registre des tiers ICT, audit d'accessibilité par un tiers, pré-revue par la Direction des Risques et de la Conformité, identification du responsable sécurité pour la validation de la chaîne de preuve ? Les sources les listent comme actions du sponsor sans date.
  - Posée par : exécution headless
  - Responsable : sponsor
  - Bloquante : non
  - Raison : Question de l'ancienne direction (BMAD-IHM) sur les engagements réglementaires du sponsor : auditeurs et régulateurs ne sont plus une cible d'agf-studio (prd#d2).

Origine : prd · corrected
- **q11** · 2026-10-20 · open · agf-studio doit-il tourner dans le réseau de la banque, ou peut-il être hébergé hors de ce réseau ? Le cadrage ne le dit pas, et la réponse décide de ce que le socle technique peut garder (accès aux repositories, runtime de l'agent).
  - Posée par : exécution headless
  - Responsable : product owner d'agf-studio
  - Bloquante : non

Origine : prd · answered
- **q13** · 2026-10-20 · answered · L'UX Designer, l'Architect et le PM lisent-ils agf-studio comme les product owners et les business analysts, ou ont-ils des besoins de lecture propres ? Le PRD les place parmi les lecteurs par déduction [hypothèse] : le cadrage ne cible que les product owners et les business analysts.
  - Posée par : exécution headless
  - Responsable : product owner d'agf-studio
  - Bloquante : non
  - Réponse : prd#d14
  - Texte de la réponse : Au départ, seuls les product owners et les business analysts sont utilisateurs d'agf-studio ; l'Architect, l'UX Designer et les développeurs ne sont pas une cible et gardent leurs outils.

Origine : prd · answered
- **q8** · 2026-10-20 · answered · Quel KPI de succès (north star) retenir pour agf-studio ? Aucune source ne donne de résultat à mesurer ni de référence : le cadrage décrit ce que l'application montre, pas le changement attendu chez un product owner ou un business analyst (par exemple le temps pour retrouver pourquoi un artefact dit ce qu'il dit).
  - Posée par : exécution headless
  - Responsable : product owner d'agf-studio
  - Bloquante : non
  - Réponse : prd#d15
  - Texte de la réponse : Le KPI north star d'agf-studio est kpi-001, le nombre de product owners et de business analysts actifs avec un agent chaque semaine ; l'adoption (utilisateurs actifs par semaine, rétention à 4 semaines, espaces actifs) y contribue.
