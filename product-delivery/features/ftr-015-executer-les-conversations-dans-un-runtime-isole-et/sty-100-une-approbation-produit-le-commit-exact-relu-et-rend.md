---
id: sty-100
type: story
title: "Une approbation produit le commit exact relu et rend son push durable explicite"
status: ready
template_version: 4
requirements: [req-032, req-089]
depends_on: [sty-099]
role: builder
repositories: [agf-studio-back, agf-studio-front]
---

# sty-100 · Une approbation produit le commit exact relu et rend son push durable explicite

## Description

L'utilisateur relit son travail entier puis approuve un commit exact dont la publication de branche et les échecs restent visibles.

## Critères d'acceptation

- `req-032` — parcours de revue et publication des changements.
- `req-089#ac1` « Le travail approuvé est retrouvé » — intention et SHA stables de l'approbation ; la reprise complète reste à la tranche de récupération.

1. **Revue exacte retenue** (`sty-100#c1`)
   **Étant donné** un tour terminé avec modifications
   **Quand** l'utilisateur demande puis relit une revue
   **Alors** diff et manifeste complets sont liés à HEAD, arbre, copie et génération, reconstruits des objets retenus sans texte de diff dans le journal

2. **Mutation refusée** (`sty-100#c2`)
   **Étant donné** une modification après la revue ou un secret détecté
   **Quand** une approbation est demandée
   **Alors** aucun commit n'est créé et une nouvelle revue est exigée sans exposer le secret

3. **Commit déterministe** (`sty-100#c3`)
   **Étant donné** une identité, date et message réservés avec l'intention
   **Quand** la réponse est perdue après création du commit puis l'appel repris
   **Alors** le même parent, arbre et SHA sont retrouvés, sans second commit ni identité de bot

4. **Push aussitôt explicite** (`sty-100#c4`)
   **Étant donné** un commit approuvé
   **Quand** son push est accepté, rejeté ou sans réponse
   **Alors** le navigateur distingue pending-push, pushed prouvé et résultat inconnu, et le pod n'est pas détruit pour inactivité avant réconciliation

## Limites

- Le profil éphémère et ses consommateurs v1 gardent leur comportement ; aucun enabler n'active seul le profil complet.

## Références

- interface git-auxiliary (`git-auxiliary.yaml`) — review, approve, push et status
- interface conversations (`conversations-v2.json`) — revues, approbations et opérations
- adr-024, adr-019
- sc-010

## Décisions

- **d1** · 2026-11-02 · Verdict global : bon — Revue exacte retenue, mutation ou secret refusés, identité/date/parent/arbre déterministes et états pending-push/inconnu séparés ; cas de réponse perdue couvert.
  - Raison : Revue indépendante de cette story, de ses références et des six gates ready ; critères observables, tranche bornée, portée complète et dépendances vérifiées. Aucun constat élevé ou critique. Préparation acceptée par l’orchestrateur, sans preuve d’implémentation ni approbation humaine.
  - Décidé par : reviewer
- **d2** · 2026-11-02 · Passage au statut ready confirmé pour les stories de ftr-015 : Le titre dit ce qui existe ou fonctionne une fois la story terminée, et la description tient en une phrase. ; Le champ `requirements` n'est pas vide, ou la description dit pourquoi la story ne concerne que la livraison (migration, drapeau, mise en place). ; Les critères d'acceptation sont cités sous la forme `req-<nnn>#acN` (ils se résolvent dans les requirements liés, aucun n'est copié) ou sont des vérifications propres à la story écrites en Gherkin français ; l'un des deux au moins existe. ; La story est une tranche qu'une seule session peut planifier et terminer, et chaque critère est vérifiable sans avoir écrit le code. ; Chaque hypothèse est tranchée avec l'utilisateur ou gardée comme une décision étiquetée `[hypothèse]`. ; La checklist est validée.
  - Raison : confirmé par reviewer
  - Décidé par : reviewer
