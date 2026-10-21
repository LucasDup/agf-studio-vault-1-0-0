---
id: sty-021
type: story
title: "Un super agent qui ne peut pas répondre le dit dans la conversation en nommant la cause"
status: draft
template_version: 3
requirements: [req-029, req-056]
depends_on: [sty-020]
role: builder
repositories: [agf-studio-back, agf-studio-front]
---

# sty-021 · Un super agent qui ne peut pas répondre le dit dans la conversation en nommant la cause

## Description

Quand le harnais ne peut pas ouvrir une session, l'utilisateur lit la cause dans la conversation et garde l'artefact lisible, vers `req-029#ac3` et la seconde phrase de `req-056`.

## Critères d'acceptation

- `req-029#ac3`
- `req-056` — le cas où le harnais ne peut pas ouvrir une session

1. **Chaque cause d'échec est nommée** (`sty-021#c1`)
   **Étant donné** une session qui ne s'ouvre pas pour l'une de ces causes : politique de l'organisation, modèle refusé, Copilot CLI absent
   **Quand** l'utilisateur envoie un message
   **Alors** la conversation dit laquelle de ces causes s'applique
   **Et** aucun message technique brut n'est affiché
2. **L'échec ne laisse aucun conteneur ni aucun changement** (`sty-021#c2`)
   **Étant donné** une session qui ne s'ouvre pas
   **Quand** l'échec est affiché
   **Alors** aucun conteneur de session ne reste lancé pour cette conversation
   **Et** aucun changement n'est proposé

## Références

- adr-046 — un conteneur par session d'agent
- `experience#sc10`
- `experience#st19` — lecture en échec, hors cas décrits (formulation non décrite par les sources)
