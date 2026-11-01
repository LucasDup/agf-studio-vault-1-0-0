---
id: req-101
type: requirement
title: Bloquer les erreurs de cohérence introduites par une fusion
status: proposed
template_version: 4
kind: non-functional
provenance: null
slice: null
opportunities: []
features: [ftr-015]
replaces: req-036
adrs: [adr-024]
---

# req-101 · Bloquer les erreurs de cohérence introduites par une fusion

## Requirement

Le système doit empêcher une fusion qui introduit une erreur bloquante de cohérence dans la branche principale du vault, sans bloquer pour les erreurs préexistantes ni pour les règles explicitement exclues du blocage.

## Catégorie

conformité

## Seuil

0 fusion présentant une erreur bloquante nouvelle sur l'arbre exact à publier, comparé à la tête de la branche principale sur laquelle il est construit ; 100 % des erreurs préexistantes, des erreurs exclues du blocage et des avertissements restent visibles dans le résultat du contrôle.
La comparaison et la liste des exclusions suivent adr-024, « Le contrôle de cohérence avant la fusion » [document].

## Vérification

Le développeur exécute sur des remotes de recette jetables : deux conversations créant le même identifiant, une branche introduisant une erreur nouvelle, une branche ne portant qu'une erreur déjà présente dans la branche principale, une erreur d'une règle exclue, un avertissement, un contrôle interrompu et une branche principale avancée après contrôle.
Les deux premiers cas bloquent sans mutation de la branche principale ; les trois suivants affichent les constats sans blocage indu ; un résultat absent ou périmé n'autorise aucune fusion et impose un contrôle valide du résultat courant.
Les SHA contrôlés et publiés et les résultats des deux contrôles sont conservés dans le rapport de chaque version.

## Sources

- adr-024, acceptée le 2026-11-01 : bloque les erreurs nouvelles comparées par règle, fichier et message, hors exclusions explicites [document].
- req-036, exigence remplacée : son interdiction de toute erreur contredit cette règle acceptée ; ce remplacement n'atteste pas encore la livraison du comportement.

## Décisions

- **d1** · 2026-11-01 · Réconciliation de req-036 avec adr-024 : le contrôle bloque les seules erreurs nouvelles non exclues et conserve visibles les autres constats. Un nouveau requirement proposed remplace req-036, car la réussite du cas avec erreur préexistante change.
  - Raison : Constat de revue d’architecture : req-036 interdit toute erreur, tandis que la décision acceptée adr-024 fixe une comparaison au résultat de main. Aucune nouvelle décision produit ni livraison n’est revendiquée.
  - Décidé par : exécution headless
