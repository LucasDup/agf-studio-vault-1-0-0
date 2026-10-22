---
id: sc-014
type: screen
title: "Relecture des changements"
status: draft
template_version: 1
journeys: [jrn-013, jrn-014]
prototype: null
---

# sc-014 · Relecture des changements

## Rôle

Relire très simplement les changements proposés, puis cliquer sur « OK » (`cap-super-agent#d4`) ; connexion allumée, « OK » relit la branche principale distante, fusionne et pousse le vault avec le jeton du vault, et la fusion n'est dite faite qu'après le push (`req-059#ac3`, `adr-065`)

## Accès depuis

La conversation (sc-010), quand l'agent propose des changements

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
