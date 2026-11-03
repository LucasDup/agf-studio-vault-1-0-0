---
id: jrn-007
type: journey
title: "Lire une feature avec ses requirements et ses stories"
status: draft
template_version: 4
capabilities: [cap-acces, cap-administration, cap-consultation, cap-navigation]
---

# jrn-007 · Lire une feature avec ses requirements et ses stories

## Protagoniste et contexte

Un product owner, avant un point d'avancement sur son produit, veut relire une feature et voir sur quels requirements et quelles stories elle repose, sans ouvrir de fichier markdown ni de terminal `[hypothèse]`.
Il veut « voir la connaissance du produit, ce qui est en cours, ce qui est prévu » `[déclaré]` (cadrage d'agf-studio, 2026-10-20, `src-001`).
Le vault de son produit est configuré dans l'application ; on suppose qu'il l'ouvre sans connexion propre au produit, ce que `cap-acces#q4` tient ouvert `[hypothèse]`.

## Objectif

Partir de l'ouverture de l'application, arriver sur la page d'une feature, la lire avec son statut et ses tags, voir la liste des requirements et des stories qui la citent, et ouvrir l'un d'eux.
La journey réussit quand le product owner a lu la feature et en a ouvert un artefact relié sans avoir cherché un ID à la main.

## Étapes

| Étape | Action de l'utilisateur | Résultat visible | Requirements | Origine |
|---|---|---|---|---|
| s1 | Ouvre l'application | L'aperçu de l'espace déclaré dans la configuration s'affiche (le choix entre plusieurs espaces est celui de la tranche partagée) | cap-acces, req-028#ac2 | [document] req-028 |
| s2 | Parcourt son vault | Le vault s'ouvre sur son aperçu, et la liste des artefacts s'affiche dessous, chaque ligne montrant le type, le titre, la pastille de statut et le chemin du fichier source | req-028#ac2, req-030#ac1, req-015#ac1, req-019#ac1 | [document] req-028, req-030, req-015, req-019 |
| s3 | Repère une feature dans la liste et la choisit | La page de la feature s'affiche avec son titre et son type | req-016#ac1 | [document] req-016 |
| s4 | Lit le haut de la page | Le statut est une pastille, le type et les ID liés sont des tags, et aucun YAML n'est visible | req-017#ac1, req-017#ac2 | [document] req-017 |
| s5 | Lit le corps de la feature | Le texte de la feature est rendu, et le chemin de son fichier source est indiqué | req-018, req-019 | [document] req-018, req-019 |
| **s6** | **Consulte les liens entrants de la feature** | **Les requirements et les stories qui la citent sont listés, chacun avec son ID, son titre et son statut** | **req-021#ac1** | [document] req-021 |
| s7 | Choisit un requirement dans le graphe local à côté de la feature | La page de ce requirement s'affiche | req-022#ac1, req-022#ac2 | [document] req-022 |

## Moment clé

C'est s6 : le product owner voit d'un coup, sur la page de la feature, les requirements et les stories qui en dépendent, avec leur statut, sans parcourir les dossiers du vault ni chercher leurs ID.
Les liens ne sont écrits que du côté qui dépend : sans calcul des liens entrants, la feature ne les montrerait pas.

## Variantes et échecs

- **s2 · Le vault choisi ne s'ouvre pas** : le système dit quel vault ne s'ouvre pas et n'affiche aucun artefact d'un autre vault ; le product owner choisit un autre vault ou prévient la personne qui configure les vaults (`cap-administration#q4`). Requirements : req-028#ac3.
- **s2 · Le vault ne contient aucun artefact** : la liste est vide et un message le dit ; la journey s'arrête là. Requirements : req-015#ac3.
- **s3 · L'artefact choisi n'existe plus dans le vault** : le système indique qu'aucun artefact ne correspond au titre choisi, sans page vide ; le product owner revient à la liste. Requirements : req-016#ac2.
- **s6 · Aucun artefact ne cite la feature** : la page dit qu'aucun artefact ne pointe vers elle ; le product owner garde la lecture de la feature seule. Requirements : req-021#ac3.
- **s6 · Un lien de la feature pointe vers un ID absent** : l'ID apparaît marqué comme introuvable à côté des liens qui se résolvent ; le product owner lit les autres liens. Requirements : req-020#ac3.
- **s7 · Variante** : le product owner choisit un requirement dans la liste des liens plutôt que dans le graphe ; la liste ne dit pas qu'un lien s'ouvre en un geste (`jrn-007#q1`). Requirements : req-020, req-021.

## Questions ouvertes

- **q1** · 2026-10-20 · open · Un lien de la liste des liens entrants s'ouvre-t-il d'un geste vers la page de l'artefact visé ? req-021 liste l'ID, le titre et le statut sans dire que la ligne s'ouvre ; seul le graphe local ouvre un voisin (req-022#ac2) [hypothèse].
  - Posée par : exécution headless
  - Responsable : business analyst
  - Bloquante : non
