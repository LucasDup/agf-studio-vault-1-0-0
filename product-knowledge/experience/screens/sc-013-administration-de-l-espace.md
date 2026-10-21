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
| st3 | Jeton qui expire bientôt | Message d'état qui donne la date d'expiration et mène au remplacement (`adr-052`) ; le délai d'alerte n'est pas fixé (`experience#q28` à venir) |
| st4 | Aucun repository de code lié | La phrase « Aucun repository de code n'est lié. » ; le setup continue (`jrn-011`) `[hypothèse]` pour la phrase |

## Éléments et identifiants de test

| Élément | data-testid |
|---|---|
| Champ du jeton du vault | `space-admin-vault-token-input` |
| Champ du jeton du code | `space-admin-code-token-input` |
| Date d'expiration d'un jeton | `space-admin-token-expiry` |
| Message de jeton refusé | `space-admin-token-error-message` |
| Liste des repositories à lier | `space-admin-repository-choice` |
| Case d'un repository | `space-admin-repository-checkbox` |
