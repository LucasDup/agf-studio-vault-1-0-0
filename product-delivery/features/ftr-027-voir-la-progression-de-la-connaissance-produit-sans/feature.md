---
id: ftr-027
type: feature
title: Voir la progression de la connaissance produit sans bloquer le travail
status: draft
template_version: 7
slice: progression-documentation
kpis: []
depends_on: [ftr-002, ftr-005, ftr-015]
---

# ftr-027 · Voir la progression de la connaissance produit sans bloquer le travail

## Pourquoi

Les membres de l'espace doivent voir ce qui reste à documenter sans attendre la mise en route complète. La progression déjà spécifiée dans `req-047` peut être livrée séparément du guide, des jetons et du dépôt de documents, dont les contrats sont repris (`ftr-004`). Le coordinateur a approuvé cette séparation sans retirer ces besoins du produit [déclaré].

## Résultat attendu

Les membres lisent l'état réel de la documentation de leur espace, puis ouvrent une conversation ou une feature même quand cette documentation est incomplète.

## Périmètre

**Dans le périmètre**

- La progression de la connaissance produit sur l'accueil et dans la navigation, dans l'ordre de la méthode, jusqu'à « Documentation complète ».
- La distinction entre un document vivant complet et le compte des artefacts faits parmi ceux qui comptent ; les opportunities promues suivent la méthode.
- La mise à jour après une fusion, l'état indisponible et l'absence de blocage des conversations et des features.

**Hors périmètre**

- Le guide de premier usage, les connexions, les clones de code et le dépôt de documents restent dans `ftr-004`.
- L'activation du profil runtime et la synchronisation de son clone de lecture : fondations de `ftr-015` ; calcul et affichage peuvent être construits en parallèle, mais la feature complète ne se livre pas avant la preuve de fraîcheur distante.
- Les artefacts de livraison dans le calcul de la progression.

**Contraintes**

- Le calcul suit les statuts et les données d'agf-method, jamais une seconde interprétation de ses règles.
- Un vault illisible n'est pas affiché comme une documentation vide (`req-047#ac6`).
- La progression ne modifie ni les droits d'accès existants ni les limites des conversations (`req-047#ac4`).
- La relecture distante périodique n'existe pas encore dans le back end observé ; la dépendance `ftr-015` est réelle. Un test qui ne fait que modifier le clone local ou simuler une réponse HTTP ne prouve pas `req-047#ac7`.

## Évolutions d'interface

| Interface | Fichier | Nature | Story |
|---|---|---|---|
| `space-progress` | `ftr-004:space-progress.yaml` | compatible |  |

## Terminé quand

1. L'accueil et la navigation affichent les dix types de connaissance dans l'ordre de la méthode ; les documents vivants et les types comptés présentent les formes définies par `req-047#ac1`, `req-047#ac8` et `req-047#ac9`.
2. « Documentation complète » apparaît seulement quand chaque ligne est au vert ; un type absent et un artefact retiré ou abandonné suivent `req-047#ac2`, `req-047#ac3` et `req-047#ac5`.
3. Depuis une progression incomplète, une conversation peut être ouverte et la création d'une feature reste disponible (`req-047#ac4`).
4. Un vault illisible est signalé comme indisponible sans faux compte vide, et une fusion distante est visible dans les 60 s lorsque la relecture par jeton du vault est active (`req-047#ac6`, `req-047#ac7`).

## Décisions

- **d1** · 2026-11-01 · Le coordinateur approuve [déclaré] la séparation de la progression dans ftr-027 : req-047 et les stories existantes sty-039 à sty-042 changent de feature, sans abandon d'aucun critère ; le guide, les clones et les documents restent dans ftr-004. Les calculs et l'interface peuvent être construits en parallèle des fondations, mais req-047#ac7 exige une preuve réelle de relecture distante dans les 60 s avant la livraison complète.
  - Raison : Décision explicite du coordinateur pendant la préparation autonome ; la reprise de ftr-004 et la décision sur les pièces jointes ne doivent pas immobiliser la préparation indépendante de la progression.
  - Décidé par : exécution headless
