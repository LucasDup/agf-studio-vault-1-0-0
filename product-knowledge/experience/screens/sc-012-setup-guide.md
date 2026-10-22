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

Suivre son guide de premier usage, propre à chaque membre de l'espace : les cinq étapes (connexions, repositories liés, inbox, configuration, démarrage de la connaissance produit), que tout membre fait dans l'ordre qu'il veut et qui lui font découvrir les fonctionnalités une à une ; chaque membre peut sauter son guide pour lui seul et le reprendre depuis la navigation (`req-046`, `ftr-004#d15`, `ftr-004#d17`).
L'état de chaque étape se calcule à la lecture, sur l'état actuel de l'espace, et une étape redevient à faire quand sa cause disparaît ; quand toutes sont faites, la progression (sc-015) prend la place du guide (`ftr-004#d16`).
L'étape « lier un espace Neurones » n'apparaît qu'une fois `ftr-009` livrée (`ftr-004#d15`) ; le guide est de la tranche partagée (`prd#d41`, `ftr-004#d1`).

## Accès depuis

L'ouverture de l'espace, tant qu'une étape est à faire et que le membre n'a pas sauté son guide ; la commande de reprise du guide dans la navigation (`req-046#ac4`) ; la progression (sc-015)

## États

| ID | État | Traitement |
|---|---|---|
| st1 | Setup sauté | Remplacé par st8 : le saut vaut pour le membre seul (`ftr-004#d15`). Ancien traitement : l'espace s'ouvre sur sc-002 ; la progression reste visible et le setup peut reprendre (`jrn-012`) |
| st2 | Connexions pas faites | Remplacé par st6 : tout membre fait chaque étape, dans l'ordre qu'il veut (`ftr-004#d17`). Ancien traitement : l'étape des connexions est proposée au tech lead en premier, les autres suivent dans l'ordre |
| st3 | Étape faite par un autre membre | L'étape est montrée faite dans le guide de chaque membre tant que sa cause tient, et le guide ouvre la première étape non faite (`req-046#ac2`, `ftr-004#d16`) |
| st4 | Aucun document à déposer | Remplacé par st7 : l'étape inbox n'est faite qu'avec un document déposé (`ftr-004#d16`). Ancien traitement : l'étape inbox passe, comme faite (`ftr-004#d2`) |
| st5 | Setup sauté en cours de route | Remplacé par st8 : le saut vaut pour le membre seul (`ftr-004#d15`). Ancien traitement : l'espace s'ouvre sans le tutoriel et les étapes déjà faites restent faites (`req-046#ac3`) |
| st6 | Guide d'un membre, connexions non faites | Les cinq étapes sont montrées, la première non faite ouverte ; tout membre, tech lead ou non, fait l'étape des connexions comme n'importe quelle autre, dans sc-013 (`req-046#ac1`, `ftr-004#d17`) |
| st7 | Aucun document dans l'inbox | L'étape inbox reste à faire tant qu'aucun document n'y est déposé ; le membre peut faire une autre étape, et le démarrage de la connaissance produit part alors d'une simple description (`ftr-004#d16`, `ftr-004#d17`, `jrn-012`) |
| st8 | Guide sauté par un membre | L'espace s'ouvre pour lui sans le guide ; le guide des autres membres ne change pas ; les étapes déjà faites restent faites (`req-046#ac3`, `ftr-004#d15`) |
| st9 | Guide repris depuis la navigation | Le membre choisit la reprise du guide dans la navigation ; son guide s'ouvre sur la première étape non faite (`req-046#ac4`) |
| st10 | Étape redevenue à faire | Quand sa cause disparaît (jeton du vault expiré, repository délié), l'étape est montrée à faire dans le guide de chaque membre (`req-046#ac5`, `ftr-004#d16`) |
| st11 | Étape faite hors de l'ordre | L'étape faite est montrée faite, et le guide ouvre la première étape non faite de la liste, même placée avant elle (`req-046#ac6`, `ftr-004#d17`) |
| st12 | Toutes les étapes faites | Le guide ne s'affiche plus ; la progression de l'espace (sc-015) s'affiche à sa place (`req-046#ac7`, `ftr-004#d16`) |
| st13 | Guide indisponible | Quand le vault ou l'espace ne se lit pas ou dépasse le délai, message d'état « Le guide est indisponible pour le moment. Réessayez dans quelques instants. » `[hypothèse]` pour la phrase ; aucune étape n'est montrée à faire (`sty-043#c1`, `ftr-004#d19`) |

## Éléments et identifiants de test

| Élément | data-testid |
|---|---|
| Liste des étapes du setup | `setup-steps` |
| Une étape du setup | `setup-step` |
| Bouton Passer le setup | `setup-skip-button` |
| Marque « faite » d'une étape | `setup-step-done` |
| Étape à laquelle le setup reprend | `setup-step-current` |
| Commande de reprise du guide, dans la navigation | `setup-resume-button` |
| Marque « à faire » d'une étape | `setup-step-todo` |
| Message de guide indisponible | `setup-unavailable-message` |

## Questions ouvertes

## Décisions

- **d1** · 2026-10-22 · Quand toutes les étapes sont faites, le guide ne s'affiche plus et la progression prend sa place (sc-012#st12) ; quand le vault ou l'espace ne se lit pas, le guide dit qu'il est indisponible et ne montre aucune étape à faire (sc-012#st13).
  - Raison : ftr-004#d16 (quand toutes les étapes sont faites, le guide laisse la place à la progression ; req-046#ac7) et ftr-004#d19 (la progression indisponible, jamais « à faire »), réponses du product owner d'agf-studio du 2026-10-22 ; sty-043#c1 et le 503 du contrat space-setup portent la même règle pour le guide. La phrase du message reste une [hypothèse].
  - Décidé par : UX designer (agf-ux, séance du product owner d'agf-studio)
- **d2** · 2026-10-22 · Le guide devient propre à chaque membre : sc-012#st1, st2, st4 et st5 restent à leur place, marqués « remplacé par », et les états st6 à st12 disent le guide de req-046 (tout membre fait chaque étape dans l'ordre qu'il veut, l'étape inbox n'est faite qu'avec un document, le saut vaut pour le membre seul et se reprend depuis la navigation, une étape redevient à faire, la progression prend la place du guide).
  - Raison : ftr-004#d15, ftr-004#d16 et ftr-004#d17 (product owner d'agf-studio, 2026-10-22) ; req-046#ac1 à req-046#ac7. Les stories sty-043 à sty-045 citent st1 à st5 : aucun état n'est renuméroté ni renommé.
  - Alternatives écartées : Réécrire st1 à st5 sur place : écarté, des stories les citent.
  - Décidé par : UX designer (agf-ux, séance du product owner d'agf-studio)
