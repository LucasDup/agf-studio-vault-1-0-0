---
id: sty-102
type: story
title: "Une résolution et une nouvelle base sont relues avant de poursuivre la fusion"
status: draft
template_version: 4
requirements: [req-101]
depends_on: [sty-101]
role: builder
repositories: [agf-studio-back, agf-studio-front]
---

# sty-102 · Une résolution et une nouvelle base sont relues avant de poursuivre la fusion

## Description

L'utilisateur arbitre chaque conflit et confirme la somme rebasée quand main a changé, sans verrou d'espace conservé pendant son attente.

## Critères d'acceptation

- `req-101` — nouvelle base après contrôle et corrections des erreurs introduites.

1. **Conflit conservé** (`sty-102#c1`)
   **Étant donné** un rebase arrêté
   **Quand** le harnais propose une résolution
   **Alors** l'utilisateur voit les textes complets et la résolution, le rebase interrompu est conservé et aucune fusion ne précède l'accord

2. **Chaque arrêt relu** (`sty-102#c2`)
   **Étant donné** une résolution approuvée suivie d'un autre conflit
   **Quand** le rebase continue
   **Alors** la nouvelle résolution exige une nouvelle revue exacte et une nouvelle approbation, sans éditeur ou hook exécutable privilégié

3. **Nouvelle base confirmée** (`sty-102#c3`)
   **Étant donné** main a avancé depuis les commits approuvés
   **Quand** la branche est rebasée et repoussée avec garde
   **Alors** la somme exacte contre ce main est montrée avant confirmation et une revue integration ne crée pas de commit

4. **Attente sans gel** (`sty-102#c4`)
   **Étant donné** une confirmation utilisateur attend
   **Quand** un autre utilisateur termine son opération
   **Alors** le verrou d'espace est libre ; au retour, une nouvelle tête main invalide l'accord et relance la phase sûre sous la même intention

## Limites

- Le profil éphémère et ses consommateurs v1 gardent leur comportement ; aucun enabler n'active seul le profil complet.

## Références

- interface git-auxiliary (`git-auxiliary.yaml`) — rebase, review, resolve, merge
- interface conversations (`conversations-v2.json`) — confirmations et opérations
- adr-024
- sc-010
