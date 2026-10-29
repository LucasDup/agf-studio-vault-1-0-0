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

Relire très simplement les changements proposés, puis cliquer sur « OK » (`cap-super-agent#d4`) ; connexion allumée, « OK » relit la branche principale distante, fusionne et pousse le vault avec le jeton du vault, et la fusion n'est dite faite qu'après le push (`req-059#ac3`, `adr-065`)
La cible de ftr-011 montre un diff Git unifié des fichiers sources au centre : le diff d'un commit pour comprendre un changement, ou le cumul à relire avant « OK » (`experience#d22`). Aucun de ces comportements n'est annoncé livré par ftr-012.

## Accès depuis

Le lien du résumé d'un changement dans sc-010 ouvre son commit ; l'action de relecture de la conversation ouvre le cumul avant « OK » (`experience#d22`).
Ces accès rouvrent le panneau central s'il est masqué, en gardant la conversation disponible à droite.

## États

| ID | État | Traitement |
|---|---|---|
| st1 | Conflit que l'agent ne sait pas résoudre | Message d'état du conflit ; rien n'est fusionné ; la conversation reste ouverte (`prd#d30`) |
| st2 | Contrôle en échec avant la fusion, ID en double compris | Message d'état qui dit ce qui bloque ; rien n'est fusionné ; l'agent corrige avant un nouvel « OK » (`adr-049`) |
| st3 | Fusion en cours de push | Après « OK », la phrase « Enregistrement en cours… » `[hypothèse]` pour la phrase ; la fusion n'est dite faite qu'une fois le push accepté (`req-059#ac3`) |
| st4 | Push refusé par GitLab | La fusion est annulée dans le clone du poste ; message d'état qui dit que le vault n'a pas été poussé, avec la raison donnée par GitLab ; les changements restent à relire (`req-059#ac4`) |
| st5 | Aucun jeton du vault utilisable | Rien n'est fusionné ; message d'état qui demande de saisir le jeton du vault, absent, expiré ou à saisir de nouveau, avec un accès direct à sa saisie dans sc-013 ; les changements restent à relire (`req-059#ac5`) |
| st6 | Branche distante illisible | GitLab injoignable ou qui refuse le jeton du vault à la relecture : rien n'est fusionné ; message d'état qui donne la raison ; les changements restent à relire (`req-059#ac8`) |
| st7 | Push sans réponse | Après le délai, la branche distante est relue : le message d'état dit la fusion faite si elle la contient, annulée sinon (`req-059#ac9`) |
| st8 | Compte retiré de la liste du trigramme | Rien n'est fusionné ; message d'état qui dit qu'il faut demander l'accès à l'espace (`req-059#ac10`) |
| st9 | Conflit résolu par l'agent | Après « OK », quand l'agent a résolu un conflit, rien n'est encore fusionné : la relecture montre de nouveau le contenu résolu, et un nouveau « OK » sur ce contenu fusionne (`req-050#ac4`, `ftr-002#d10`) |
| st10 | Page Neurones liée entre-temps | Au « OK » d'un lien vers une page qu'un autre membre vient de lier, « OK » est refusé par un message d'état qui dit que la page est déjà liée ; la configuration ne la déclare qu'une fois (`req-060#ac9`) |
| st11 | Import d'une page que d'autres membres ne peuvent pas lire | La description du changement proposé dit que le contenu importé sera lisible dans le vault par des membres qui ne peuvent pas lire la page dans Neurones (`req-063#ac11`) |
| st12 | Diff d'un commit | Le commit sélectionné est identifié ; ses fichiers sources sont comparés à son parent. Cette vue permet de comprendre un changement ; elle donne accès à la relecture du cumul, qui seule porte « OK » (`experience#d22`). |
| st13 | Diff cumulé à intégrer | Tous les fichiers concernés par l'intégration sont listés et accessibles ; la portée globale de « OK » est explicite, quel que soit le fichier consulté (`req-049`, `experience#d22`). |
| st14 | Correction ajoutée | La correction de l'agent produit un nouveau commit ; son résumé mène à ce nouveau diff et le cumul tient compte de la correction. Un lien vers un ancien commit reste une consultation de ce commit, pas une validation des seuls changements de ce commit (`experience#d22`). |

## Éléments et identifiants de test

| Élément | data-testid |
|---|---|
| Liste des artefacts touchés | `change-review-artifacts` |
| Diff d'un artefact | `change-review-diff` |
| Bouton OK | `change-review-ok-button` |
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

## Interactions

La relecture se fonde sur les commits et les différences Git existants, sans modèle de proposition propre au produit (`experience#d22`).
Une correction se demande à l'agent ; elle est sauvegardée dans un nouveau commit à la fin du tour qui modifie les fichiers (`adr-048`).
Le commit sauvegarde le travail de la conversation ; « OK » conserve l'intégration globale de req-049, jamais l'intégration du seul fichier affiché.
La relecture suit adr-078 et adr-080 : un commit est comparé à son parent, le cumul aux deux têtes et à sa génération. Liste native des fichiers et portée au-dessus du diff unifié ; texte source original échappé et téléchargement accessibles. Création, suppression, renommage pur et binaire ont des libellés explicites. Erreur, chargement, incomplet ou finalisation empêchent OK ; aucun changement complet est distinct. Une révision périmée invite à relire puis confirmer le cumul. Retour à la lecture par l’onglet canonique, focus rendu à la commande d’ouverture ; conversation conservée.
Le comportement du profil connexion éteinte suit adr-072 sous ses conditions d’activation avec ftr-004 ; les états existants sur le push décrivent les cas où celui-ci est requis.

## Décisions

- **d1** · 2026-10-29 · La relecture suit adr-078 et adr-080 : un commit est comparé à son parent, le cumul aux deux têtes et à sa génération. Liste native des fichiers et portée au-dessus du diff unifié ; texte source original échappé et téléchargement accessibles. Création, suppression, renommage pur et binaire ont des libellés explicites. Erreur, chargement, incomplet ou finalisation empêchent OK ; aucun changement complet est distinct. Une révision périmée invite à relire puis confirmer le cumul. Retour à la lecture par l’onglet canonique, focus rendu à la commande d’ouverture ; conversation conservée.
  - Raison : Évite de valider un diff incomplet ou un seul commit.
  - Décidé par : UX designer

## Questions ouvertes
