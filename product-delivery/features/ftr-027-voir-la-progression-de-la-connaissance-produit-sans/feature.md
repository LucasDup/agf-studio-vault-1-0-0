---
id: ftr-027
type: feature
title: Voir la progression de la connaissance produit sans bloquer le travail
status: validated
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
| `space-progress` | `space-progress.yaml` | compatible | sty-092 |

## Terminé quand

1. L'accueil et la navigation affichent les dix types de connaissance dans l'ordre de la méthode ; les documents vivants et les types comptés présentent les formes définies par `req-047#ac1`, `req-047#ac8` et `req-047#ac9`.
2. « Documentation complète » apparaît seulement quand chaque ligne est au vert ; un type absent et un artefact retiré ou abandonné suivent `req-047#ac2`, `req-047#ac3` et `req-047#ac5`.
3. Depuis une progression incomplète, une conversation peut être ouverte et la création d'une feature reste disponible (`req-047#ac4`).
4. Un vault illisible est signalé comme indisponible sans faux compte vide, et une fusion distante est visible dans les 60 s lorsque la relecture par jeton du vault est active (`req-047#ac6`, `req-047#ac7`).

## Décisions

- **d1** · 2026-11-01 · Le coordinateur approuve [déclaré] la séparation de la progression dans ftr-027 : req-047 et les stories existantes sty-039 à sty-042 changent de feature, sans abandon d'aucun critère ; le guide, les clones et les documents restent dans ftr-004. Les calculs et l'interface peuvent être construits en parallèle des fondations, mais req-047#ac7 exige une preuve réelle de relecture distante dans les 60 s avant la livraison complète.
  - Raison : Décision explicite du coordinateur pendant la préparation autonome ; la reprise de ftr-004 et la décision sur les pièces jointes ne doivent pas immobiliser la préparation indépendante de la progression.
  - Décidé par : exécution headless
- **d2** · 2026-11-01 · Verdict global : excellent — structure, valeur, périmètre et architecture solides. Revue indépendante adversarial et edge-case-hunter exécutée sur ftr-027 et req-047 : absences et exclusions, lecture impossible, répétitions/304, accès refusé ou révoqué, révision concurrente et fusion distante tracés. Le contrat propre à ftr-027 corrige le garde-fou de lancement et la validation conditionnelle avant découpage. La preuve de 60 s reste une mesure de bout en bout après livraison du clone relu, pas une simulation de réponses.
  - Raison : Décision de validation du coordinateur [déclaré] après revue et corrections autorisées. Checklist feature et requirement passent, aucun constat critique ou élevé, check ciblé sans erreur ni avertissement. Revue d'architecture : frontières agf-method/ports, lecture sans mutation, autorisation existante et dépendance ADR-023/025 conservées.
  - Décidé par : reviewer
- **d3** · 2026-11-01 · The feature checklist passes.
  - Raison : Revue indépendante consignée dans ftr-027#d2 et req-047#d3 ; acceptation de validation explicite du coordinateur, sans prétention d'approbation humaine.
  - Décidé par : reviewer
- **d4** · 2026-11-01 · Every requirement that names this feature in its `features` passes the requirement checklist.
  - Raison : Revue indépendante consignée dans ftr-027#d2 et req-047#d3 ; acceptation de validation explicite du coordinateur, sans prétention d'approbation humaine.
  - Décidé par : reviewer
- **d5** · 2026-11-01 · The `edge-case-hunter` lens of `agf-review` has run on the feature and its requirements and its verdict is recorded in the decisions.
  - Raison : Revue indépendante consignée dans ftr-027#d2 et req-047#d3 ; acceptation de validation explicite du coordinateur, sans prétention d'approbation humaine.
  - Décidé par : reviewer
- **d6** · 2026-11-01 · The architect has also reviewed the feature, because it touches the architecture (it changes an interface, or it or a requirement naming it cites an adr).
  - Raison : Revue indépendante consignée dans ftr-027#d2 et req-047#d3 ; acceptation de validation explicite du coordinateur, sans prétention d'approbation humaine.
  - Décidé par : reviewer
- **d7** · 2026-11-01 · Passage au statut validated confirmé : La checklist de la feature est validée. ; Chaque requirement qui nomme cette feature dans son champ `features` passe la checklist des requirements. ; La revue cas limites (`edge-case-hunter`) du skill review a été exécutée sur la feature et ses requirements et son verdict est enregistré dans les décisions. ; L'Architect a aussi relu la feature, parce qu'elle touche l'architecture (elle change une interface, ou elle ou un requirement qui la nomme cite un adr).
  - Raison : confirmé par reviewer
  - Décidé par : reviewer
- **d8** · 2026-11-01 · Le découpage conserve toutes les obligations : sty-092 applique le contrat, sty-039 est le traceur front/API/lecture de la méthode, sty-040 affiche la complétude, sty-041 garde les commandes ouvertes et sty-042 partage l'état relu entre accueil et navigation ; sty-093 porte seule la preuve réelle de fraîcheur distante de req-047#ac7. Le back end et le front de sty-039 peuvent se construire en parallèle sur le contrat validé, puis s'intégrer avant clôture. La fondation visuelle existe déjà et n'est pas recréée.
  - Raison : Préparation explicitement autorisée par le coordinateur après validation de ftr-027 [déclaré] ; séparer le test de fusion distante évite qu'une simulation de réponse ou une simple minuterie soit prise pour une livraison du besoin. L'ID du préalable runtime manque encore pour sty-093, qui reste draft avec sa question bloquante. Une nouvelle lecture indépendante du découpage et l'acceptation produit restent requises.
  - Décidé par : exécution headless
