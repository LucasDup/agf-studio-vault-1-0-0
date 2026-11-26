---
id: sty-101
type: story
title: "La fin de conversation publie une avance rapide contrôlée et rafraîchit la lecture avant succès"
status: done
template_version: 1
requirements: [req-101, req-032]
depends_on: [sty-100, sty-094]
role: builder
repositories: [agf-studio-back, agf-studio-front]
---

# sty-101 · La fin de conversation publie une avance rapide contrôlée et rafraîchit la lecture avant succès

## Description

L'utilisateur termine une conversation sans conflit et reçoit un résultat publié seulement après contrôle isolé, preuve distante et avance du clone lu.

## Critères d'acceptation

- `req-101` — cas de sa méthode de vérification hors consentement humain : doublon d'identifiant, erreur nouvelle, erreur préexistante, règle exclue, avertissement, contrôle interrompu, expiré ou tronqué, main avancé après contrôle. Les cas de consentement (base changée à confirmer, conflit) restent à sty-102, sous l'exception bornée consignée ci-dessous ; aucune acceptation de l'ensemble de req-101 par cette seule tranche.
- `req-032` — contrôle sans secret et publication.

1. **Préconditions et intentions** (`sty-101#c1`)
   **Étant donné** un utilisateur face aux têtes relues de la branche et de main
   **Quand** il confirme la fin
   **Alors** le serveur refuse copie sale, pending-push, têtes périmées ou tour actif, puis réserve une opération durable sans second effet au rejeu

2. **Contrôle en deux phases** (`sty-101#c2`)
   **Étant donné** les deux arbres exacts préparés par l'auxiliaire
   **Quand** le backend lance le contrôle Docker puis transmet son résultat signé
   **Alors** aucun socket n'est remis à l'auxiliaire ; version, SHA et exclusions concordent, et timeout ou troncature n'autorisent pas la fusion

3. **Preuve complète** (`sty-101#c3`)
   **Étant donné** une avance rapide poussée
   **Quand** le remote contient le résultat
   **Alors** le clone de lecture avance via son hook avant annonce fusionnee, et les rapports nomment les SHA contrôlés et publiés

4. **Concurrence et inconnu** (`sty-101#c4`)
   **Étant donné** main avancé ou réponse de push perdue
   **Quand** l'opération est suivie
   **Alors** les gardes SHA empêchent l'écrasement, trois nouvelles tentatives au plus ont lieu quand permises, unknown bloque les autres fusions jusqu'à preuve

## À préserver

- Le profil éphémère et ses consommateurs v1 gardent leur comportement ; aucun enabler n'active seul le profil complet.
- Les cas de req-101 qui exigent un consentement humain (base changée à confirmer, conflit) ne sont pas prouvés par sty-101 : ils sont livrés et prouvés par sty-102, sous l'interface gelée par ftr-015#d25 ; l'exception de clôture acceptée est consignée ci-dessous. Cette clôture ne vaut ni acceptation complète de req-101 ou de req-032, ni clôture de ftr-015.

## Références

- interface git-auxiliary (`git-auxiliary.yaml`) — rebase, check, merge et status
- interface conversations (`conversations-v2.json`) — completions et suivi
- adr-024, adr-023
- sty-094
- sc-010
- `agf-studio-back:container/runtime-acceptance/evidence/2026-11-03/sty-101-completion-evidence.json` — preuve de complétion : code fusionné en c484831dc0ea6d43584db6cc2d27799fca389cac (PR sandbox/agf-studio-back#4), gate `ci/runtime-completion` (336 tests, 0 échec), `ci/runtime-images` (12 tests), suite unitaire 1653/0, `ci/contract` code 0, image de contrôle réelle sha256:9cee7079c115516a09f240a3212939f0e8df0a56c0cc07566cc33cd3d9625ea2 construite depuis agf-method bf50c2883eee6ca5c5a11f94f7136c26a390fb41.
- `agf-studio-back:container/runtime-acceptance/evidence/2026-11-03/sty-101-completion-evidence.md` — lecture de la même preuve : cas req-101 exécutés sur la méthode réelle, scan req-032 de marqueurs uniques, écarts et observations.

## Décisions

- **d1** · 2026-11-02 · Verdict global : bon — Préconditions de fin, contrôle Docker en deux phases, preuve distante puis clone de lecture, concurrence/unknown et contrôle req-101 complets ; sty-094 reste préalable.
  - Raison : Revue indépendante de cette story, de ses références et des six gates ready ; critères observables, tranche bornée, portée complète et dépendances vérifiées. Aucun constat élevé ou critique. Préparation acceptée par l’orchestrateur, sans preuve d’implémentation ni approbation humaine.
  - Décidé par : reviewer
- **d2** · 2026-11-02 · Passage au statut ready confirmé pour les stories de ftr-015 : Le titre dit ce qui existe ou fonctionne une fois la story terminée, et la description tient en une phrase. ; Le champ `requirements` n'est pas vide, ou la description dit pourquoi la story ne concerne que la livraison (migration, drapeau, mise en place). ; Les critères d'acceptation sont cités sous la forme `req-<nnn>#acN` (ils se résolvent dans les requirements liés, aucun n'est copié) ou sont des vérifications propres à la story écrites en Gherkin français ; l'un des deux au moins existe. ; La story est une tranche qu'une seule session peut planifier et terminer, et chaque critère est vérifiable sans avoir écrit le code. ; Chaque hypothèse est tranchée avec l'utilisateur ou gardée comme une décision étiquetée `[hypothèse]`. ; La checklist est validée.
  - Raison : confirmé par reviewer
  - Décidé par : reviewer
- **d4** · 2026-11-03 · Exception ACCEPTÉE pour le gate done de sty-101 sur req-101, prise par l'exécution autonome sur la délégation du product owner du 2026-11-02, comme ftr-015#d25 : les cas de req-101 qui exigent un consentement humain (base changée nécessitant confirmation, conflit) ne sont pas prouvés par sty-101. Ils sont livrés et prouvés par sty-102, sous l'interface gelée par ftr-015#d25. sty-101 se clôt avec cette exception, comme sty-100#d3. Aucun critère c1 à c4 n'est supprimé ni réduit ; aucune acceptation complète de req-101, de req-032 ou de ftr-015 n'est revendiquée.
  - Raison : [déclaré] Le product owner d'agf-studio a délégué les décisions autonomes à cette exécution (instruction de l'orchestrateur, 2026-11-02) : cette décision est prise par l'exécution autonome, non par un humain, et aucun rôle n'y a participé. [document] Gate done de la story : chaque critère doit être vérifié ou faire l'objet d'une exception acceptée consignée. [document] sty-102 cite req-101 et porte la confirmation humaine de la nouvelle base et la résolution des conflits (sty-102#c1 à c3). [observé] Preuve de complétion agf-studio-back:container/runtime-acceptance/evidence/2026-11-03/sty-101-completion-evidence.json : code fusionné en c484831dc0ea6d43584db6cc2d27799fca389cac (PR sandbox/agf-studio-back#4) sur le code sty-101 déjà dans main ; les cas req-101 hors consentement y sont exécutés sur l'image de contrôle réelle. L'exception est locale à la clôture de sty-101 et ne dispense pas sty-102 de sa preuve.
  - Décidé par : exécution headless
- **d5** · 2026-11-03 · Verdict global : bon. Revue indépendante de sty-101 (8 commits fusionnés en c484831). Aucun changement de code de production. Les critères c1 à c4 et les cas req-101 hors consentement (doublon d'ID, erreur nouvelle, erreur préexistante, règle exclue, avertissement, contrôle interrompu, expiré ou tronqué, main avancé après contrôle) sont couverts par des tests qui exécutent le comportement, sur l'image de contrôle réelle pour la méthode ; rejoués par le reviewer : 67 tests de complétion et 9 tests conteneur, 0 échec. Le scan req-032 plante des marqueurs uniques, couvre réponses, journaux, sorties, Mongo, fichiers et fil signé, avec contrôle positif. Le gate ci/runtime-completion respecte les codes 0/1/2 et refuse tout skip. Un refus pending-push apparaît unknown/reconciliation-required (cause review-outdated) quand la réponse du push est perdue, sans aucun effet ; accepté. Réserves consignées : lanceur de production du contrôle non exercé avec l'image réelle, image construite avec un étage uv substitué (binaire officiel uv 0.13.6, le téléchargement ghcr étant refusé dans le bac à sable), cas pending-push sans réponse perdue non testé. Les cas de consentement humain (base changée, conflit) restent livrés par sty-102 sous l'exception bornée.
  - Raison : [observé] Revue indépendante du reviewer sur la preuve de complétion agf-studio-back:container/runtime-acceptance/evidence/2026-11-03/sty-101-completion-evidence.json, code fusionné en c484831dc0ea6d43584db6cc2d27799fca389cac (PR sandbox/agf-studio-back#4). [mesure] Gate ci/runtime-completion : 336 tests, 0 échec, avec l'image de contrôle réelle sha256:9cee7079c115516a09f240a3212939f0e8df0a56c0cc07566cc33cd3d9625ea2 construite depuis agf-method bf50c2883eee6ca5c5a11f94f7136c26a390fb41 ; ci/runtime-images : 12 tests ; suite unitaire : 1653 tests, 0 échec ; ci/contract : code 0. [document] L'exception bornée sur les cas de consentement est consignée dans sty-101#d4.
  - Décidé par : reviewer
- **d6** · 2026-11-03 · Passage au statut done confirmé : Chaque critère cité et chaque vérification propre à la story a été vérifié, ou une exception acceptée est enregistrée dans une décision. ; La story n'est jamais remise au goût d'un template plus récent une fois `done`.
  - Raison : confirmé par reviewer
  - Décidé par : reviewer
