---
id: sty-101
type: story
title: "La fin de conversation publie une avance rapide contrôlée et rafraîchit la lecture avant succès"
status: draft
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
