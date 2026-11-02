---
id: sty-102
type: story
title: "Une résolution et une nouvelle base sont relues avant de poursuivre la fusion"
status: in-progress
template_version: 4
requirements: [req-101]
depends_on: [sty-101, sty-107]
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

## Décisions

- **d1** · 2026-11-02 · Verdict global : bon — Chaque résolution relue, somme sur main confirmée sans commit supplémentaire, verrou libéré pendant attente et accord invalidé si main change.
  - Raison : Revue indépendante de cette story, de ses références et des six gates ready ; critères observables, tranche bornée, portée complète et dépendances vérifiées. Aucun constat élevé ou critique. Préparation acceptée par l’orchestrateur, sans preuve d’implémentation ni approbation humaine.
  - Décidé par : reviewer
- **d2** · 2026-11-02 · Passage au statut ready confirmé pour les stories de ftr-015 : Le titre dit ce qui existe ou fonctionne une fois la story terminée, et la description tient en une phrase. ; Le champ `requirements` n'est pas vide, ou la description dit pourquoi la story ne concerne que la livraison (migration, drapeau, mise en place). ; Les critères d'acceptation sont cités sous la forme `req-<nnn>#acN` (ils se résolvent dans les requirements liés, aucun n'est copié) ou sont des vérifications propres à la story écrites en Gherkin français ; l'un des deux au moins existe. ; La story est une tranche qu'une seule session peut planifier et terminer, et chaque critère est vérifiable sans avoir écrit le code. ; Chaque hypothèse est tranchée avec l'utilisateur ou gardée comme une décision étiquetée `[hypothèse]`. ; La checklist est validée.
  - Raison : confirmé par reviewer
  - Décidé par : reviewer
- **d3** · 2026-11-02 · Ajouter sty-107 aux prérequis de la continuation humaine, en conservant sty-101 : la boucle de résolution/correction exige la continuité normale du contexte fournisseur après revue. Aucun critère de résolution, nouvelle base ou attente n’est retiré ni déclaré prouvé.
  - Raison : [déclaré] Découpage complémentaire autorisé dans ftr-015. [observé] Le reviewer indépendant du ticket signale que le seul prérequis sty-101 permettait de planifier la continuation humaine sans sa continuité fournisseur. Correction du lien aval ; état ready conservé, sty-103 inchangée.
  - Décidé par : analyste
