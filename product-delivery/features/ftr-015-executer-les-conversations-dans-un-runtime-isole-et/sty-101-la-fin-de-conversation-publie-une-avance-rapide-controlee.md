---
id: sty-101
type: story
title: "La fin de conversation publie une avance rapide contrôlée et rafraîchit la lecture avant succès"
status: in-progress
template_version: 4
requirements: [req-101, req-032]
depends_on: [sty-100, sty-094]
role: builder
repositories: [agf-studio-back, agf-studio-front]
---

# sty-101 · La fin de conversation publie une avance rapide contrôlée et rafraîchit la lecture avant succès

## Description

L'utilisateur termine une conversation sans conflit et reçoit un résultat publié seulement après contrôle isolé, preuve distante et avance du clone lu.

## Critères d'acceptation

- `req-101` — ensemble des cas de sa méthode de vérification.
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

## Limites

- Le profil éphémère et ses consommateurs v1 gardent leur comportement ; aucun enabler n'active seul le profil complet.

## Références

- interface git-auxiliary (`git-auxiliary.yaml`) — rebase, check, merge et status
- interface conversations (`conversations-v2.json`) — completions et suivi
- adr-024, adr-023
- sty-094
- sc-010

## Décisions

- **d1** · 2026-11-02 · Verdict global : bon — Préconditions de fin, contrôle Docker en deux phases, preuve distante puis clone de lecture, concurrence/unknown et contrôle req-101 complets ; sty-094 reste préalable.
  - Raison : Revue indépendante de cette story, de ses références et des six gates ready ; critères observables, tranche bornée, portée complète et dépendances vérifiées. Aucun constat élevé ou critique. Préparation acceptée par l’orchestrateur, sans preuve d’implémentation ni approbation humaine.
  - Décidé par : reviewer
- **d2** · 2026-11-02 · Passage au statut ready confirmé pour les stories de ftr-015 : Le titre dit ce qui existe ou fonctionne une fois la story terminée, et la description tient en une phrase. ; Le champ `requirements` n'est pas vide, ou la description dit pourquoi la story ne concerne que la livraison (migration, drapeau, mise en place). ; Les critères d'acceptation sont cités sous la forme `req-<nnn>#acN` (ils se résolvent dans les requirements liés, aucun n'est copié) ou sont des vérifications propres à la story écrites en Gherkin français ; l'un des deux au moins existe. ; La story est une tranche qu'une seule session peut planifier et terminer, et chaque critère est vérifiable sans avoir écrit le code. ; Chaque hypothèse est tranchée avec l'utilisateur ou gardée comme une décision étiquetée `[hypothèse]`. ; La checklist est validée.
  - Raison : confirmé par reviewer
  - Décidé par : reviewer
