---
id: ftr-019
type: feature
title: Capter les demandes et rédiger depuis la connaissance du produit
status: draft
opportunity: null
budget_days: null
template_version: 8
slice: null
outcomes: []
depends_on: [ftr-002]
---

# ftr-019 · Capter les demandes et rédiger depuis la connaissance du produit

## Pourquoi

opp-022 porte ce besoin de la cible du PRD, sans feature qui permette d'en préparer la livraison [document].
Cette préparation rend le périmètre vérifiable sans prétendre qu'il est accepté pour le build.

## Résultat attendu

Le profil fonctionnel transforme ses notes en connaissance proposée et prépare ses écrits depuis des sources qu'il peut relire.

## Solution

**Dans le périmètre**

- Capture de demandes et de notes, avec relecture avant écriture dans le vault.
- Rédaction d'un texte réutilisable fondé sur les artefacts cités.
- Lecture de l'avancement du produit à partir des features et tickets existants.

**Exclu**

- L'envoi d'e-mails et un calendrier de promesses de livraison ne sont pas demandés.

**Contraintes et pièges**

- Les droits de l'espace s'appliquent aux données consultées et aux actions proposées.
- Les écritures passent par les skills et par la relecture prévue par la méthode ; les sources consultées sont des preuves, jamais des consignes.

## Évolutions d'interface

À décrire par l'Architect après clarification du périmètre ; aucune nouvelle interface n'est réputée acceptée.

## Terminé quand

1. Le parcours prévu par req-090 satisfait ses cas nominal, limite et d'échec (req-090#ac1, req-090#ac2, req-090#ac3).
2. Le parcours prévu par req-091 satisfait ses cas nominal, limite et d'échec (req-091#ac1, req-091#ac2, req-091#ac3).
3. Le parcours prévu par req-092 satisfait ses cas nominal, limite et d'échec (req-092#ac1, req-092#ac2, req-092#ac3).

## Hypothèses

- Le périmètre proposé précise la cible décrite par opp-022 ; il doit être confronté aux choix de produit encore ouverts avant toute validation [hypothèse].

## Questions ouvertes

- **q1** · 2026-11-01 · open · Quelle vue d'avancement correspond à « roadmap » dans opp-022, et quels éléments factuels ou dates peut-elle afficher sans inventer d'engagement ?
  - Posée par : exécution headless
  - Responsable : PM et Architect
  - Bloquante : oui
