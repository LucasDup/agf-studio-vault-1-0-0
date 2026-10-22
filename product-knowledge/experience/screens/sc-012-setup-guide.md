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
| st2 | Connexions pas faites | L'étape des connexions est proposée au tech lead en premier ; les étapes repositories liés, inbox, configuration et démarrage suivent, dans cet ordre (`req-046#ac1`) |
| st3 | Étape faite par un autre membre | L'étape est montrée comme faite, et le setup reprend à la première étape non faite (`req-046#ac2`) |
| st4 | Aucun document à déposer | L'étape inbox passe, comme faite `[hypothèse]` (`ftr-004#d2`) ; l'agent démarre la connaissance du produit à partir d'une simple description (`jrn-012`, variante « Aucun document à déposer ») |
| st5 | Setup sauté en cours de route | L'espace s'ouvre sans le tutoriel et les étapes déjà faites restent faites (`req-046#ac3`) |

## Éléments et identifiants de test

| Élément | data-testid |
|---|---|
| Liste des étapes du setup | `setup-steps` |
| Une étape du setup | `setup-step` |
| Bouton Passer le setup | `setup-skip-button` |
| Marque « faite » d'une étape | `setup-step-done` |
| Étape à laquelle le setup reprend | `setup-step-current` |

## Questions ouvertes

- **q1** · 2026-10-22 · open · Que montrent le setup (sc-012) et la progression (sc-015) quand le vault ne peut pas être lu ou joindre, et quand le setup est terminé : le setup disparaît-il, que voit un membre qui l ouvre ensuite ? Aucun requirement ni aucune source ne le décrit (ftr-004#q3, ftr-004#q6) ; aucun état n est inventé ici.
  - Posée par : exécution headless
  - Responsable : product owner d agf-studio
  - Bloquante : non
