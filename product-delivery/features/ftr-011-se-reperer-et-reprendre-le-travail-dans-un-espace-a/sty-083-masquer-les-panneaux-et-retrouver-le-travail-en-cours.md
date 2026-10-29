---
id: sty-083
type: story
title: "Masquer les panneaux et retrouver le travail en cours"
status: draft
template_version: 4
requirements: [req-079]
depends_on: [sty-075, sty-078]
role: builder
repositories: [agf-studio-front]
---

# sty-083 · Masquer les panneaux et retrouver le travail en cours

## Description

Permettre de masquer les panneaux de lecture et de conversation, de retrouver la conversation et son brouillon, et de continuer à chercher sans interrompre l’agent.

## Critères d'acceptation

- `req-079#ac2` — Retrouver la conversation et le brouillon.
- `req-079#ac3` — L'agent continue pendant le masquage.
- `req-079#ac4` — Utiliser l'espace libéré.
- `req-079#ac5` — Artefact supprimé pendant le masquage.
- `req-079#ac7` — Retrouver les commandes avec deux panneaux masqués.
- `req-079#ac8` — Rouvrir sans notification automatique.
- `req-079#ac9` — Rechercher pendant que seule la conversation est visible.

## Limites

La mémoire reste limitée à l’espace ouvert ; aucun brouillon n’est promis après rechargement ou reconnexion. Une lecture devenue introuvable ne conserve pas un ancien corps comme contenu courant. Le changement de contexte reste explicite selon adr-077.

## Références

- sc-010 — panneau, contexte et brouillon
- sc-017 — masquage et commandes toujours accessibles
- sc-004 — lecture absente ou en erreur
- adr-077 — état de conversation, brouillon et flux conservés pendant le masquage
- interface conversations (`conversations.yaml`) — opération getConversation du contrat partiel de ftr-011
- interface conversation-stream (`conversation-stream.yaml`) — opération streamConversation du contrat partiel de ftr-011

## Décisions

- **d1** · 2026-10-29 · Cette story reçoit de sty-080 les critères entiers req-079#ac2, ac3, ac4, ac5, ac7, ac8 et ac9 : sept contrôles, sans copie de leur texte. Elle reste draft ; sty-080 compose ensuite les quatre accès avec les panneaux restaurés.
  - Raison : F3 de revue 30 : isoler les commandes de panneaux, la continuité de conversation et la recherche ; réutiliser l’état/flux de sty-078 et la lecture de sty-075.
  - Décidé par : analyste, correction auteur de mission 36
- **d2** · 2026-10-29 · Autocontrôle auteur : sept critères entiers de req-079, une tranche de gestion des panneaux côté front end, prérequis sty-075 et sty-078 existants et sans cycle. Aucun critère supprimé ou regroupé artificiellement. La story reste draft et sa revue indépendante est à faire.
  - Raison : Contrôle de couverture, de dimensionnement et des limites de conservation ; aucune preuve d’exécution ni acceptation PM.
  - Décidé par : analyste, autocontrôle auteur
