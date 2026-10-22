---
id: sc-013
type: screen
title: "Administration de l'espace"
status: draft
template_version: 1
journeys: [jrn-011]
prototype: null
---

# sc-013 · Administration de l'espace

## Rôle

Saisir, remplacer et suivre l'expiration des deux jetons GitLab, choisir les repositories de code à lier (`cap-administration`)

## Accès depuis

La navigation de l'espace ; l'étape des connexions de sc-012

## États

| ID | État | Traitement |
|---|---|---|
| st1 | Jeton des repositories de code avec un droit d'écriture | Message d'état « Ce jeton donne un droit d'écriture sur le code. Utilisez un jeton en lecture seule. » ; rien n'est enregistré (`jrn-011#s4`) |
| st2 | Jeton refusé par GitLab | Message d'état qui dit lequel des deux jetons est refusé et pourquoi (expiré, droits insuffisants, mauvais repository) (`jrn-011`) |
| st3 | Jeton qui expire bientôt | Message d'état qui donne la date d'expiration et mène au remplacement (`adr-052`) ; délai d'alerte de 14 jours `[hypothèse]` en attendant `experience#q28` (`ftr-007`) |
| st4 | Aucun repository de code lié | La phrase « Aucun repository de code n'est lié. » ; le setup continue (`jrn-011`) `[hypothèse]` pour la phrase |
| st5 | Jeton expiré | Message d'état qui dit que le jeton a expiré, avec sa date, et mène au remplacement (`req-045#ac4`) |
| st6 | Jeton à saisir de nouveau | Le jeton qui ne se déchiffre plus avec la clé du poste est montré à saisir de nouveau, jamais présent (`req-043#ac8`) |
| st7 | Jetons changés par un autre membre | Message d'état qui dit que les jetons ont changé depuis l'ouverture de l'écran ; rien n'est enregistré (`req-043#ac7`) |
| st8 | Jeton sans date d'expiration | « Sans expiration » à la place de la date ; aucun avertissement (`req-045#ac5`) |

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
