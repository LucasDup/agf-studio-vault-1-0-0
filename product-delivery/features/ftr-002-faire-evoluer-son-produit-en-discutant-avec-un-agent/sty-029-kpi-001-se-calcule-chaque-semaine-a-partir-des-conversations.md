---
id: sty-029
type: story
title: "kpi-001 se calcule chaque semaine à partir des conversations, avec un pseudonyme stable"
status: draft
template_version: 3
requirements: [req-054]
depends_on: [sty-020]
role: builder
repositories: [agf-studio-back]
---

# sty-029 · kpi-001 se calcule chaque semaine à partir des conversations, avec un pseudonyme stable

## Description

Les responsables du produit lisent kpi-001 pour chaque semaine calendaire, calculé sur les messages d'utilisateur des conversations, sans identité dans les données d'usage, vers les trois critères de `req-054`.

## Critères d'acceptation

- `req-054#ac1`
- `req-054#ac2`
- `req-054#ac3`

1. **Chaque message d'utilisateur porte le pseudonyme et le rôle** (`sty-029#c1`)
   **Étant donné** un utilisateur qui envoie un message dans une conversation
   **Quand** le message est enregistré
   **Alors** il porte le pseudonyme de l'utilisateur et son rôle
   **Et** il ne porte ni son identifiant ni son nom

## Références

- adr-050 — le pseudonyme est un HMAC à clé secrète, stable d'une session à l'autre
- adr-051 — le contenu des messages est chiffré
- cap-mesure-usage#d2 — la tranche locale ne compte que les conversations
- kpi-001
- ftr-002#d1 — les autres événements d'usage attendent la tranche partagée
