---
id: sc-011
type: screen
title: "Connexion"
status: draft
template_version: 1
journeys: [jrn-011, jrn-012]
prototype: null
---

# sc-011 · Connexion

## Rôle

Se connecter avec son compte GitHub d'entreprise, par le SSO de l'entreprise (`prd#d30`)

## Accès depuis

L'adresse d'agf-studio, sans session

## États

| ID | État | Traitement |
|---|---|---|
| st1 | Compte hors de l'organisation de l'entreprise | Message d'état qui dit que ce compte GitHub n'a pas accès à agf-studio ; aucun espace n'est montré (`adr-041`) |

## Éléments et identifiants de test

| Élément | data-testid |
|---|---|
| Bouton Se connecter avec GitHub | `login-github-button` |
| Message de compte refusé | `login-denied-message` |
