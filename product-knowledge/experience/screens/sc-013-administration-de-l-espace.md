---
id: sc-013
type: screen
title: "Administration de l'espace"
status: draft
template_version: 2
journeys: [jrn-011, jrn-012]
prototype: null
---

# sc-013 · Administration de l'espace

## Rôle

Saisir, remplacer et suivre l'expiration des deux jetons GitLab de l'espace, et choisir les repositories de code à lier (`req-043`, `req-044`, `req-045`) ; l'utilisateur de l'espace le fait (`ftr-004#d32`), et les jetons GitLab sont de la tranche locale, connexion allumée (`prd#d41`, `adr-025`).
Une fois `ftr-009` livrée : lier ou délier des pages racines Neurones et voir leur lisibilité pour soi, saisir, remplacer ou retirer son propre token Neurones, importer une page liée dans l'inbox ; lier, délier et importer passent par une conversation et « OK » (`req-060`, `req-061`, `req-063`, `adr-006`)

## Accès depuis

La navigation de l'espace ; l'étape des connexions de sc-012 ; l'accès direct au remplacement d'un jeton depuis un avertissement d'expiration (`req-045#ac2`) ; l'accès direct à la saisie du jeton du vault (sc-014#st5) ou du token Neurones (sc-010#st6)

## États

| ID | État | Traitement |
|---|---|---|
| st1 | Jeton des repositories de code avec un droit d'écriture | Message d'état « Ce jeton donne un droit d'écriture sur le code. Utilisez un jeton en lecture seule. » ; rien n'est enregistré (`jrn-011#s4`) |
| st2 | Jeton refusé par GitLab | Message d'état qui dit lequel des deux jetons est refusé et pourquoi (expiré, droits insuffisants, mauvais repository) (`jrn-011`) |
| st3 | Jeton qui expire bientôt | Dès que l'échéance d'un jeton est à 14 jours ou moins, message d'état qui donne la date d'expiration et mène au remplacement de ce jeton ; à 15 jours, aucun avertissement (`req-045#ac2`, `req-045#ac6`, `adr-019`) |
| st4 | Aucun repository de code lié | La phrase « Aucun repository de code n'est lié. » ; le setup continue (`jrn-011`) `[hypothèse]` pour la phrase |
| st5 | Jeton expiré | Message d'état qui dit que le jeton a expiré, avec sa date, et mène au remplacement (`req-045#ac4`) |
| st6 | Jeton à saisir de nouveau | Le jeton qui ne se déchiffre plus avec la clé du poste est montré à saisir de nouveau, jamais présent (`req-043#ac8`) |
| st7 | Jetons changés par un autre membre | Message d'état qui dit que les jetons ont changé depuis l'ouverture de l'écran ; rien n'est enregistré (`req-043#ac7`) |
| st8 | Jeton sans date d'expiration | « Sans expiration » à la place de la date ; aucun avertissement (`req-045#ac5`) |
| st9 | Aucune page Neurones liée | La phrase « Aucune page Neurones n'est liée à l'espace. » et le champ pour en lier une (`req-060`) `[hypothèse]` pour la phrase |
| st10 | Page liée illisible pour le membre | La page est listée avec son titre et marquée illisible avec son token, ou sans token, avec un accès direct à la saisie du token (`req-060#ac7`, `req-061#ac5`) |
| st11 | Aucun token Neurones | Le champ du token Neurones et la phrase qui dit qu'il sert à faire lire et importer les pages liées (`req-061`) |
| st12 | Lier, délier ou importer | Le bouton ouvre une conversation avec le super agent sur la page choisie ; le changement se relit et se valide par « OK » (`req-060#ac1`, `req-063#ac1`, `adr-006`) |
| st13 | Jeton du vault sans droit d'écriture | Message d'état « Ce jeton ne permet pas d'écrire dans le vault. Utilisez un jeton en lecture et écriture. » `[hypothèse]` pour la phrase ; aucun des deux jetons n'est enregistré (`req-043#ac4`) |
| st14 | Jeton du vault qui n'ouvre pas le repository du vault | Message d'état qui nomme le repository du vault auquel le jeton ne donne pas accès ; aucun des deux jetons n'est enregistré (`req-043#ac5`) |
| st15 | Jeton vide | Message d'état qui demande un jeton, sans appel à GitLab ; rien n'est enregistré (`req-043#ac9`) |
| st16 | Jeton qui expire aujourd'hui | Message d'état qui dit que le jeton expire aujourd'hui, avec sa date, et mène au remplacement ; le jeton n'est pas montré expiré (`req-045#ac7`) |
| st17 | Adresse hors de Neurones | Message d'état « Seule une page de Neurones peut être liée. » `[hypothèse]` pour la phrase ; rien n'est déclaré (`req-060#ac2`) |
| st18 | Page que le membre ne peut pas lire | Message d'état « Votre token Neurones n'a pas le droit de lire cette page. » `[hypothèse]` pour la phrase ; rien n'est déclaré (`req-060#ac3`) |
| st19 | Page déjà liée | Message d'état « Cette page est déjà liée à l'espace. » `[hypothèse]` pour la phrase ; la configuration ne change pas (`req-060#ac4`) |
| st20 | Neurones injoignable | Message d'état « Neurones ne répond pas. Réessayez dans quelques instants. » `[hypothèse]` pour la phrase, qui ne dit pas que le membre n'a pas le droit de lire la page ; rien n'est déclaré ni enregistré (`req-060#ac6`, `req-061#ac7`) |
| st21 | Token Neurones refusé | Message d'état « Neurones a refusé ce token : il est absent, expiré ou invalide. » `[hypothèse]` pour la phrase ; rien n'est enregistré (`req-061#ac2`) |
| st22 | Token Neurones vide | Message d'état qui demande un token, sans appel à Neurones ; rien n'est enregistré (`req-061#ac3`) |
| st23 | Token Neurones enregistré | La mention « Un token est enregistré. » `[hypothèse]` pour la phrase, jamais sa valeur ; un nouveau token saisi puis enregistré remplace l'ancien, et « Retirer mon token » le retire : l'ancien n'est plus nulle part (`req-061#ac1`, `req-061#ac4`) |
| st24 | Token Neurones à saisir de nouveau | Le token qui ne se déchiffre plus avec la clé du poste est montré à saisir de nouveau, jamais enregistré (`req-061#ac6`) |
| st25 | Page déjà importée | « Importer » reste proposé ; après « OK », la copie de la page dans l'inbox est remplacée par sa version actuelle, avec la nouvelle date d'import, et l'ancienne reste dans l'historique du vault (`req-063#ac3`) |
| st26 | Import impossible | La conversation ouverte par « Importer » dit la cause, comme pour une lecture (sc-010#st6, sc-010#st7, sc-010#st11) ; rien n'est écrit dans le vault (`req-063#ac6`) |
| st27 | Page introuvable | Message d'état qui dit que la page est introuvable ou que son token n'a pas le droit de la lire ; rien n'est déclaré (`req-060#ac8`) |
| st28 | Page fille d'une page liée | Message d'état qui dit que la page est déjà lue avec la page racine liée, qu'il nomme ; rien n'est déclaré (`req-060#ac10`) |
| st29 | Page parente d'une page liée | Message d'état qui dit que la page contient la page racine liée, qu'il nomme, et qu'il faut la délier d'abord ; rien n'est déclaré (`req-060#ac11`) |
| st30 | Adresse sans « https:// » | L'adresse est acceptée comme l'adresse complète, sans message (`req-060#ac12`) |
| st31 | Identifiant mal formé | Message d'état qui dit qu'un identifiant de page Neurones est un nombre, sans appel à Neurones ; rien n'est déclaré (`req-060#ac13`) |
| st32 | Page renommée dans Neurones | Un membre qui peut lire la page la voit sous son titre actuel ; un membre qui ne le peut pas la voit sous le titre lu au moment du lien (`req-060#ac14`) |
| st33 | Token Neurones changé pendant une conversation ouverte | Après l'enregistrement, message d'état qui dit que le nouveau token s'applique aux conversations ouvertes après le redémarrage de leurs conteneurs de session (`req-061#ac8`) |
| st34 | Connexion éteinte | Ni le champ du token Neurones ni le lien d'une page ne sont proposés ; message d'état qui dit qu'agf-studio ne lit pas Neurones sans connexion, et que les pages se lisent depuis VS Code avec le token rangé dans « agf-method/.env » ; rien n'est déclaré (`req-060#ac15`, `req-061#ac9`) |

## Éléments et identifiants de test

| Élément | data-testid |
|---|---|
| Champ du jeton du vault | `space-admin-vault-token-input` |
| Champ du jeton du code | `space-admin-code-token-input` |
| Date d'expiration d'un jeton | `space-admin-token-expiry` |
| Message de jeton refusé | `space-admin-token-error-message` |
| Liste des repositories à lier | `space-admin-repository-choice` |
| Case d'un repository | `space-admin-repository-checkbox` |
| Avertissement d'expiration d'un jeton | `space-admin-token-expiry-warning` |
| Message de jetons changés | `space-admin-tokens-changed-message` |
| Champ du token Neurones | `space-admin-neurones-token-input` |
| Liste des pages Neurones liées | `space-admin-neurones-links` |
| Une page Neurones liée | `space-admin-neurones-link-item` |
| Champ de l'adresse d'une page à lier | `space-admin-neurones-link-input` |
| Bouton Lier une page | `space-admin-neurones-link-submit` |
| Bouton Délier une page | `space-admin-neurones-unlink-button` |
| Bouton Importer une page dans l'inbox | `space-admin-neurones-import-button` |
| Bouton Enregistrer les jetons GitLab | `space-admin-tokens-save-button` |
| Mention illisible d'une page liée | `space-admin-neurones-link-unreadable` |
| Message d'une page qui ne peut pas être liée | `space-admin-neurones-link-error-message` |
| Message de Neurones injoignable | `space-admin-neurones-unavailable-message` |
| Bouton Enregistrer le token Neurones | `space-admin-neurones-token-submit` |
| Message de token Neurones refusé ou vide | `space-admin-neurones-token-error-message` |
| Mention d'un token Neurones enregistré ou à saisir de nouveau | `space-admin-neurones-token-status` |
| Bouton Retirer mon token Neurones | `space-admin-neurones-token-remove-button` |
| Message de nouveau token appliqué au redémarrage des conversations | `space-admin-neurones-token-restart-message` |
| Message de Neurones sans connexion | `space-admin-neurones-login-off-message` |
