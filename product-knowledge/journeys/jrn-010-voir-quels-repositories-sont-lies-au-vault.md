---
id: jrn-010
type: journey
title: "Voir quels repositories sont liés au vault"
status: draft
template_version: 4
capabilities: [cap-acces, cap-administration]
---

# jrn-010 · Voir quels repositories sont liés au vault

## Protagoniste et contexte

Un product owner veut contrôler quels repositories de code sont liés au vault de son produit, avec leur remote et leur branche, sans ouvrir le fichier de configuration du vault `[hypothèse]`.
Le cadrage dit : « on a la possibilité de lier des repositories ; il faudrait un affichage qui montre les repositories qui ont été liés », et le marque comme un point « très important » `[déclaré]` (cadrage d'agf-studio, 2026-10-20, `src-001`).

## Objectif

Partir de l'ouverture de l'application et arriver à la liste des repositories liés du vault choisi.
La journey réussit quand le product owner lit, pour chaque repository lié, son nom, son remote et sa branche.

## Étapes

| Étape | Action de l'utilisateur | Résultat visible | Requirements | Origine |
|---|---|---|---|---|
| s1 | Ouvre l'application | L'aperçu de l'espace déclaré dans la configuration s'affiche (le choix entre plusieurs espaces est celui de la tranche partagée) | cap-acces, req-028#ac2 | [document] req-028 |
| s2 | Parcourt son vault | Le vault s'ouvre sur son aperçu, avec la liste de ses artefacts dessous | req-028#ac2, req-030#ac1 | [document] req-028, req-030 |
| **s3** | **Ouvre l'affichage des repositories** | **Chaque repository lié est listé avec son nom, son remote et sa branche** | **req-027#ac1** | [document] req-027 |

## Moment clé

C'est s3 : le product owner lit d'un coup tous les repositories que le vault déclare, avec leur remote et leur branche.
Il n'a plus à ouvrir `agf-method/config.toml` pour savoir où est le code du produit.

## Variantes et échecs

- **s2 · Le vault choisi ne s'ouvre pas** : le système dit quel vault ne s'ouvre pas, sans afficher les artefacts d'un autre vault ; le product owner choisit un autre vault. Requirements : req-028#ac3.
- **s3 · Aucun repository n'est lié** : le système dit qu'aucun repository n'est lié à ce vault ; la journey se termine là. Requirements : req-027#ac2.
- **s3 · Un repository est déclaré après coup** : l'affichage ne le montre pas tant que le vault ne le déclare pas, hors produit ; le product owner ouvre de nouveau l'affichage, et la liste contient les deux repositories. Requirements : req-027#ac3.
