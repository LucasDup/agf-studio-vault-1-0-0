---
id: sc-012
type: screen
title: "Setup guidé"
status: draft
template_version: 1
journeys: [jrn-011, jrn-012]
prototype: null
---

# sc-012 · Setup guidé

## Rôle

Suivre pas à pas le setup de l'espace : le temps du tech lead (jetons, repositories), puis le temps collectif (repositories liés, inbox, configuration, démarrage de la connaissance produit)

## Accès depuis

L'ouverture d'un espace dont le setup n'est pas fini ; la progression (sc-015)

## États

| ID | État | Traitement |
|---|---|---|
| st1 | Setup sauté | L'espace s'ouvre sur sc-002 ; la progression reste visible et le setup peut reprendre (`jrn-012`) |

## Éléments et identifiants de test

| Élément | data-testid |
|---|---|
| Liste des étapes du setup | `setup-steps` |
| Une étape du setup | `setup-step` |
| Bouton Passer le setup | `setup-skip-button` |
