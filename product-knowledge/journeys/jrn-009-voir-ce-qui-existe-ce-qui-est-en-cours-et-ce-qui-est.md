---
id: jrn-009
type: journey
title: "Voir ce qui existe, ce qui est en cours et ce qui est prévu"
status: draft
template_version: 4
capabilities: [cap-acces, cap-consultation, cap-navigation, cap-administration]
---

# jrn-009 · Voir ce qui existe, ce qui est en cours et ce qui est prévu

## Protagoniste et contexte

Un product owner veut, au début d'une semaine de travail, savoir ce qui existe dans le vault de son produit, ce qui est en cours et ce qui est prévu, sans lire les artefacts un par un `[hypothèse]`.
Le cadrage dit qu'il se connecte pour « voir la connaissance du produit, ce qui est en cours, ce qui est prévu » et qu'il veut voir « le graphe global de tous les artefacts », « plus pour le plaisir qu'autre chose » `[déclaré]` (cadrage d'agf-studio, 2026-10-20, `src-001`).

## Objectif

Partir de l'ouverture d'un vault et arriver à une vue d'ensemble : le récapitulatif du produit, ses artefacts accessibles par l'arbre et la recherche, puis le graphe global du vault.
La journey réussit quand le product owner a une idée de l'état du produit et peut ouvrir l'artefact qui retient son attention.

## Étapes

| Étape | Action de l'utilisateur | Résultat visible | Requirements | Origine |
|---|---|---|---|---|
| s1 | Ouvre l'application | L'espace s'ouvre sur le récapitulatif du produit ; l'arbre permet d'accéder aux artefacts | cap-acces, req-028#ac2, cap-navigation | [déclaré] Séance du 2026-10-29, experience#d19 et experience#d20 |
| **s2** | **Lit l'aperçu du vault** | **Comprend où en est le produit et repère un travail à reprendre ; le détail des comptes et des invitations reste à préciser** | **req-030, cap-consultation** | [déclaré] Séance du 2026-10-29, experience#d20 |
| s3 | Parcourt les artefacts dans l'arbre | Retrouve les artefacts sous Product Knowledge ou Product Delivery et peut en ouvrir un | cap-navigation, cap-consultation | [déclaré] Séance du 2026-10-29, experience#d19 ; requirements de navigation à compléter |
| s4 | Demande le graphe global | Un point par artefact et un trait par lien s'affichent | req-023#ac1 | [document] req-023 |
| s5 | Repère les points sans trait | Les artefacts sans lien apparaissent comme des points isolés | req-023#ac2 | [document] req-023 |
| s6 | Choisit un point du graphe | La page de cet artefact s'affiche | req-023#ac3, req-016#ac1 | [document] req-023, req-016 |

## Moment clé

C'est s2 : le product owner comprend où en est le produit et repère un travail concret à reprendre (`experience#d20`).
Le requirement req-030 décrit les comptes existants ; il reste à traduire la cible du récapitulatif et des invitations dans les requirements.

## Variantes et échecs

- **s3 · Retrouver un artefact par son titre ou son ID** : la recherche de sc-017 ouvre ou sélectionne l'onglet de l'artefact au centre, même si le panneau était masqué ; la saisie reste disponible quand aucun artefact ne correspond (`experience#d19`). Capability : cap-navigation ; requirement à écrire.

- **s1 · Le vault choisi ne s'ouvre pas** : le système dit quel vault ne s'ouvre pas, sans afficher les artefacts d'un autre vault ; le product owner choisit un autre vault. Requirements : req-028#ac3.
- **s1 · Le vault ne contient aucun artefact** : l'aperçu dit que le vault est vide, sans compte, la liste est vide et un message le dit ; le graphe n'a rien à montrer. Requirements : req-030#ac3, req-015#ac3, req-023#ac6.
- **s5 · Les artefacts d'un vault n'ont aucun lien** : le graphe montre des points isolés et aucun trait ; le product owner passe à s6 ou retourne à la liste. Requirements : req-023#ac2.
- **s4 · Un lien pointe vers un ID absent du vault** : le graphe montre un point marqué introuvable, relié à l'artefact qui cite l'ID, ce que `jrn-009#q1` demande de confirmer ; la journey continue avec les autres liens. Requirements : req-023#ac4.

## Questions ouvertes

- **q1** · 2026-10-20 · open · Que montre le graphe global pour un lien qui pointe vers un ID absent du vault ? req-020#ac3 marque l'ID introuvable dans la liste des liens sortants, mais req-023 ne dit rien d'un lien dont une extrémité n'existe pas [hypothèse].
  - Posée par : exécution headless
  - Responsable : business analyst
  - Bloquante : non
