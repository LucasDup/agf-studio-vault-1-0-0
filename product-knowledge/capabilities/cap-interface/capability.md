---
id: cap-interface
type: capability
title: Interface au design de la factory
status: draft
template_version: 4
without_journey: "transverse : l'interface s'applique aux écrans de tous les parcours"
---

# cap-interface · Interface au design de la factory

## Finalité

**Intention :** Un product owner ou un business analyst lit son espace dans une interface qui applique le design de la factory (ses tokens, ses polices, sa coque, ses composants et ses états), pour s'y repérer sans effort et lire le texte des artefacts avant le cadre.

**Réussite :** Sur chaque écran construit, aucune couleur, police ni espacement ne vient d'ailleurs que du fichier de tokens, et le product owner reconnaît le design de la factory (`design`).

## Utilisateurs servis

- **Product owner** et **business analyst** : lisent leur espace et les artefacts que les agents écrivent `[déclaré]` (cadrage d'agf-studio, 2026-10-20, `src-001`).

## Frontière

**Inclut :**

- L'apparence de tous les écrans construits : tokens, polices, rythme des espacements, largeur du contenu.
- La coque commune, la pastille de statut, le message d'état et le squelette de chargement.
- La mise en page des écrans de lecture : aperçu, liste des artefacts, page d'un artefact, historique et diff.

**N'inclut pas :**

- Ce que l'écran fait : le contenu et le comportement de la lecture sont ceux de `cap-consultation`, `cap-navigation` et `cap-historique`.
- L'écran d'ouverture de l'espace et ses états : `cap-administration` (`req-028`).
- Les écrans qui ne sont pas construits (graphes, journal, conversation, connexion) : ils adoptent la coque et les tokens quand leur feature les construit.
- L'adaptation aux écrans de moins de 1280 px (`experience#d6`) et le mode sombre (`design#q17`).
- Les qualités chiffrées de toute l'interface (accessibilité, ouverture d'une page) : `cap-nfr`.

## Contraintes

- Le design est celui du design system « Agentic Factory », employé à titre d'exception au design system de l'entreprise (source : `design#d1`, `prd#d6`).
- Les composants s'écrivent avec les classes et les tokens du design system, sans bibliothèque de composants (source : `design#d10`, `adr-025`).

## Provenance

- Retour du product owner sur l'interface, 2026-10-23 (`src-009`) `[déclaré]` ; audit de l'interface construite, même source `[observé]`.
