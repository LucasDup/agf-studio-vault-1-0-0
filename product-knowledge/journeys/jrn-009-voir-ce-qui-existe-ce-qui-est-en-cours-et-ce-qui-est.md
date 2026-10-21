---
id: jrn-009
type: journey
title: "Voir ce qui existe, ce qui est en cours et ce qui est prévu"
status: draft
template_version: 3
capabilities: [cap-acces, cap-consultation, cap-navigation, cap-administration]
---

# jrn-009 · Voir ce qui existe, ce qui est en cours et ce qui est prévu

## Protagoniste et contexte

Un product owner veut, au début d'une semaine de travail, savoir ce qui existe dans le vault de son produit, ce qui est en cours et ce qui est prévu, sans lire les artefacts un par un `[hypothèse]`.
Le cadrage dit qu'il se connecte pour « voir la connaissance du produit, ce qui est en cours, ce qui est prévu » et qu'il veut voir « le graphe global de tous les artefacts », « plus pour le plaisir qu'autre chose » `[déclaré]` (cadrage d'agf-studio, 2026-10-20, `inbox/cadrage-agf-studio-2026-10-20.md`).

## Objectif

Partir de l'ouverture d'un vault et arriver à une vue d'ensemble : les comptes par type et par statut, la liste des artefacts avec leurs pastilles de statut, puis le graphe global du vault.
La journey réussit quand le product owner a une idée de l'état du produit et peut ouvrir l'artefact qui retient son attention.

## Étapes

| Étape | Action de l'utilisateur | Résultat visible | Requirements |
|---|---|---|---|
| s1 | Ouvre l'application | L'espace déclaré dans la configuration s'ouvre sur son aperçu, avec la liste de ses artefacts dessous (le choix entre plusieurs espaces est celui de la tranche partagée) | cap-acces, req-028#ac2 |
| **s2** | **Lit l'aperçu du vault** | **Les artefacts sont comptés par type et par statut, regroupés en cours, prévu et en vigueur : ce qui existe, ce qui est en cours, ce qui est prévu** | **req-030#ac1, req-030#ac4** |
| s3 | Parcourt la liste des artefacts | Chaque ligne montre son type, son titre et sa pastille de statut, et deux statuts différents ont deux couleurs différentes | req-015#ac1, req-017#ac3, req-017#ac4 |
| s4 | Demande le graphe global | Un point par artefact et un trait par lien s'affichent | req-023#ac1 |
| s5 | Repère les points sans trait | Les artefacts sans lien apparaissent comme des points isolés | req-023#ac2 |
| s6 | Choisit un point du graphe | La page de cet artefact s'affiche | req-023#ac3, req-016#ac1 |

## Moment clé

C'est s2 : le product owner voit d'un coup, par type et par statut, ce qui existe, ce qui est en cours et ce qui est prévu.
Le requirement `req-030` écrit cet aperçu ; ses groupes en cours, prévu et en vigueur sont une `[hypothèse]` que le product owner confirme.

## Variantes et échecs

- **s1 · Le vault choisi ne s'ouvre pas** : le système dit quel vault ne s'ouvre pas, sans afficher les artefacts d'un autre vault ; le product owner choisit un autre vault. Requirements : req-028#ac3.
- **s1 · Le vault ne contient aucun artefact** : l'aperçu dit que le vault est vide, sans compte, la liste est vide et un message le dit ; le graphe n'a rien à montrer. Requirements : req-030#ac3, req-015#ac3, req-023#ac6.
- **s5 · Les artefacts d'un vault n'ont aucun lien** : le graphe montre des points isolés et aucun trait ; le product owner passe à s6 ou retourne à la liste. Requirements : req-023#ac2.
- **s4 · Un lien pointe vers un ID absent du vault** : le graphe montre un point marqué introuvable, relié à l'artefact qui cite l'ID, ce que `jrn-009#q1` demande de confirmer ; la journey continue avec les autres liens. Requirements : req-023#ac4.

## Questions ouvertes

- **q1** · 2026-10-20 · open · Que montre le graphe global pour un lien qui pointe vers un ID absent du vault ? req-020#ac3 marque l'ID introuvable dans la liste des liens sortants, mais req-023 ne dit rien d'un lien dont une extrémité n'existe pas [hypothèse].
  - Posée par : exécution headless
  - Responsable : business analyst
  - Bloquante : non
