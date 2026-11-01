---
id: sty-100
type: story
title: "Une approbation produit le commit exact relu et rend son push durable explicite"
status: draft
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
