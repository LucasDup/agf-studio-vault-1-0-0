---
id: sc-014
type: screen
title: "Relecture des changements"
status: draft
template_version: 2
journeys: [jrn-013, jrn-014]
prototype: null
---

# sc-014 · Relecture des changements

## Rôle

Relire le diff natif de l’index avant tout commit, approuver cet instantané puis, séparément, terminer explicitement le workflow pour synchroniser main, fusionner et pousser (adr-024, req-088). Consulter les commits déjà approuvés et leur cumul reste possible. Les profils local éphémère et durable conservent leurs contrats propres ; les raffinements visuels ne modifient ni l’authentification ni les gardes d’approbation.

## Accès depuis

« Relire les changements » dans sc-010 prépare l’index et ouvre sa relecture au centre ; une carte de commit approuvé ouvre son diff historique. Ces accès rouvrent le panneau central sans perdre la conversation. Le cumul des commits de l’évolution reste consultable avant « Terminer et publier ».

## États

| ID | État | Traitement |
|---|---|---|
| st1 | Conflit de synchronisation ou fusion | Arrêt sans résolution automatique ; tentative possédée abandonnée sans perte des commits ; erreur affichée et vrai point produit via PM/agf-prd, ou échec explicite de sa création (adr-024) |
| st2 | Contrôle en échec avant la fusion, ID en double compris | Message d'état qui dit ce qui bloque ; rien n'est fusionné ; l'agent corrige avant un nouvel « OK » (`adr-024`) |
| st3 | Fusion en cours de push | Après « Terminer et publier », la phrase « Publication en cours… » `[hypothèse]` pour la phrase ; la fusion n'est dite faite qu'une fois le push accepté (`req-059#ac3`) |
| st4 | Push refusé par GitLab | En local courant, le résultat Git local est conservé, jamais reset silencieux ; message non publié avec raison et opération réessayable explicitement selon adr-024. Le comportement historique des autres profils reste distinct. |
| st5 | Aucun jeton du vault utilisable | Rien n'est fusionné ; message d'état qui demande de saisir le jeton du vault, absent, expiré ou à saisir de nouveau, avec un accès direct à sa saisie dans sc-013 ; les changements restent à relire (`req-059#ac5`) |
| st6 | Branche distante illisible | GitLab injoignable ou qui refuse le jeton du vault à la relecture : rien n'est fusionné ; message d'état qui donne la raison ; les changements restent à relire (`req-059#ac8`) |
| st7 | Push sans réponse | En local courant, état inconnu tant que la relecture distante n’a pas établi le résultat ; aucune annulation ou réussite présumée, aucun retry destructeur (adr-024). |
| st8 | Compte retiré de la liste du trigramme | Rien n'est fusionné ; message d'état qui dit qu'il faut demander l'accès à l'espace (`req-059#ac10`) |
| st9 | Conflit traité après décision explicite | Aucune résolution automatique. Après traitement séparément décidé, tout changement exige relecture indexée et approbation ; aucune ancienne autorisation n’est réutilisée (adr-024) |
| st10 | Page Neurones liée entre-temps | Au « OK » d'un lien vers une page qu'un autre membre vient de lier, « OK » est refusé par un message d'état qui dit que la page est déjà liée ; la configuration ne la déclare qu'une fois (`req-060#ac9`) |
| st11 | Import d'une page que d'autres membres ne peuvent pas lire | La description du changement proposé dit que le contenu importé sera lisible dans le vault par des membres qui ne peuvent pas lire la page dans Neurones (`req-063#ac11`) |
| st12 | Diff d'un commit | Le commit sélectionné est identifié ; ses fichiers sources sont comparés à son parent. Cette vue permet de comprendre un changement ; elle donne accès à la relecture du cumul avant « Terminer et publier » (`experience#d22`). |
| st13 | Diff cumulé à intégrer | Tous les fichiers concernés par l'intégration sont listés et accessibles ; la portée globale de « OK » est explicite, quel que soit le fichier consulté (`req-049`, `experience#d22`). |
| st14 | Correction ajoutée | La correction de l’agent produit des fichiers non committés ; elle invalide l’ancienne relecture et demande un nouvel accord avant commit. Le cumul tient ensuite compte du commit approuvé. Un lien vers un ancien commit reste une consultation de ce commit, pas une validation des seuls changements de ce commit (`experience#d22`). |
| st15 | Index prêt à relire | Diff natif complet de l’index, branche et portée avant commit ; « Valider et enregistrer le commit » disponible seulement si inchangé. |
| st16 | Index relu devenu périmé | Accord refusé sans commit ; demander une nouvelle relecture. |
| st17 | Commit approuvé | SHA confirmé sur la branche d’évolution ; conversation continuable, aucune publication implicite. |
| st18 | Publication bloquée ou inconnue | Phase et erreur explicites ; conflit : point produit créé avec référence réelle ou échec de création. Jamais succès local-only. |

## Éléments et identifiants de test

| Élément | data-testid |
|---|---|
| Liste des artefacts touchés | `change-review-artifacts` |
| Diff d'un artefact | `change-review-diff` |
| Terminer et publier (ancien bouton OK) | `change-review-ok-button` |
| Message de conflit | `change-review-conflict-message` |
| Message de contrôle en échec | `change-review-check-error-message` |
| Message de fusion en cours ou faite | `change-review-merge-status-message` |
| Message de vault non poussé | `change-review-push-error-message` |
| Message de jeton du vault à saisir | `change-review-vault-token-message` |
| Accès direct à la saisie du jeton du vault | `change-review-vault-token-link` |
| Message de branche distante illisible | `change-review-remote-error-message` |
| Message d'accès retiré à l'espace | `change-review-access-denied-message` |
| Description du changement proposé | `change-review-description` |
| Portée du diff affiché (proposé) | `change-review-scope` |
| Commit consulté (proposé) | `change-review-commit` |
| Ouvrir le diff cumulé (proposé) | `change-review-cumulative-button` |
| Fichier du diff sélectionné (proposé) | `change-review-file` |
| Préparer la relecture indexée (proposé) | `change-review-stage-button` |
| Approuver le commit indexé (proposé) | `change-review-commit-button` |
| Message de révision périmée (proposé) | `change-review-stale-message` |
| Point produit du conflit (proposé) | `change-review-conflict-point` |
| Centre durable de lecture/relecture (présent dans le code) | `durable-center` |
| Cartes de diff durable (présent dans le code) | `durable-review-diff` |
| Source brute complète (présent dans le code) | `durable-review-raw` |
| Confirmation de lecture complète (présent dans le code) | `durable-review-confirm` |
| Approbation de l’instantané (présent dans le code) | `durable-approve` |
| Confirmation de publication (présent dans le code) | `durable-publication-confirm` |
| Terminer et publier en durable (présent dans le code) | `durable-publish` |
| Publication prouvée (présent dans le code) | `durable-publication-success` |

## Interactions

[observé] Front `4140e0b`, `runtime-workspace-center` et `runtime-review-diff`. La relecture durable est au centre, conversation et brouillon toujours accessibles. Chaque fichier reconnu a une carte dépliable avec nom, lignes et gouttières +/− ; ajouts et retraits utilisent les fonds vert/rouge de la maquette, sans barrer les lignes sources. Les noms de la liste restent ceux du manifeste reçu, même si une partie du diff source ne peut être structurée. Préambules, binaires et contenu non reconnu ne sont pas perdus : le diff source complet est consultable et conserve ses octets.

La confirmation de lecture porte sur tous les fichiers, pas seulement la carte ouverte. « Valider et enregistrer » approuve l’instantané exact ; « Terminer et publier » reste séparé. Une publication prouvée n’est pas présentée comme échouée parce que le nettoyage est encore incomplet. Les vérifications sur fixtures ne prouvent pas à elles seules une publication réelle.


La première relecture porte sur l’index Git natif, pas sur un commit créé avant l’accord. Le bouton d’approbation cite reviewId/revision ; HEAD, index ou worktree modifié invalide l’accord. État vide complet, diff incomplet et erreur restent distincts ; ni faux commit ni autorisation en cas de limite atteinte. Les fichiers sources entiers, renommages, suppressions et binaires sont identifiés, avec diff original accessible et rendu échappé selon adr-017. Le focus revient à la commande d’ouverture quand le lecteur est fermé.

Après commit approuvé, l’utilisateur peut poursuivre la conversation sur la même branche. « Terminer et publier » n’est pas ce bouton : il requiert les changements approuvés et aucun travail restant non committé, synchronise main en fast-forward propre, fusionne sans résolution automatique puis pousse. Le succès n’est annoncé qu’après vérification distante. Conflit ou erreur : afficher la phase et conserver le travail ; ouvrir un point produit réel sur le conflit par la méthode, sans nouvel écran de résolution. Aucun retry automatique après redémarrage. Identifiants historiques conservés ; les contrôles de la surface durable constatés dans le code sont distingués des propositions.

## Décisions

- **d1** · 2026-10-29 · La relecture suit adr-024 et adr-017 : un commit est comparé à son parent, le cumul aux deux têtes et à sa génération. Liste native des fichiers et portée au-dessus du diff unifié ; texte source original échappé et téléchargement accessibles. Création, suppression, renommage pur et binaire ont des libellés explicites. Erreur, chargement, incomplet ou finalisation empêchent OK ; aucun changement complet est distinct. Une révision périmée invite à relire puis confirmer le cumul. Retour à la lecture par l’onglet canonique, focus rendu à la commande d’ouverture ; conversation conservée.
  - Raison : Évite de valider un diff incomplet ou un seul commit.
  - Décidé par : UX designer
- **d2** · 2026-10-29 · Cycle local mission47 : revue indexée avant commit, approbation exacte avec refus de révision périmée, consultation de commits approuvés et fin distincte Terminer et publier. États st15–st18 ajoutés, anciens identifiants conservés ; nouveaux IDs stage-button, commit-button, stale-message et conflict-point sous change-review proposés. Conflit sans résolution automatique et vrai point produit ; push rejeté/inconnu jamais déclaré publié.
  - Raison : Adr-082 et req-088, but utilisateur prioritaire ; le delta ne prétend pas satisfaire les anciennes revues ou les preuves d’exécution.
  - Décidé par : UX designer, auteur mission47
- **d3** · 2026-11-03 · [observé] La relecture durable montre les cartes de fichiers et leurs lignes sources +/− avec une liste fidèle au manifeste et un accès au diff source complet, y compris ses parties non structurées. La conversation reste visible. La confirmation porte sur toute la revue et l’instantané exact ; publication et nettoyage conservent des résultats distincts.
  - Raison : Alignement demandé sur la maquette puis tests de reconstruction exacte du diff au front 4140e0b. Changement de présentation seulement : aucune approbation, preuve distante ou correction automatique inventée.
  - Décidé par : UX designer, réconciliation des demandes du product owner

## Questions ouvertes
