---
id: ftr-028
type: feature
title: "Comprendre et démarrer : la conversation explique son état, l'accueil guide en quelques lignes, l'interface parle le langage du métier"
status: draft
template_version: 7
slice: premier-usage
kpis: []
depends_on: [ftr-010, ftr-011, ftr-013]
---

# ftr-028 · Comprendre et démarrer : la conversation explique son état, l'accueil guide en quelques lignes, l'interface parle le langage du métier

## Pourquoi

Le product owner veut, après les travaux Kubernetes, « continuer à travailler vers la meilleure UI / UX » `[déclaré]` (2026-11-05), et le PRD donne pour vision une interface fluide, claire, soignée et vraiment moderne (`prd#d37`).
La preuve la plus directe de l'écart est la revue du premier usage par un product owner novice, qui dit une application calme et soignée mais « une armoire bien rangée », pas un endroit où commencer `[observé]` (`src-014`).
Trois demandes en sortent, que les features livrées ne couvrent pas : comprendre pourquoi la conversation est éteinte et comment l'activer (opp-031), être accueilli en quelques lignes (opp-030), lire l'interface avec les mots du métier (opp-032).
Les product owners et les business analysts qui découvrent agf-studio sont concernés ; aujourd'hui leur première expérience est privée de la conversation, le cœur du produit `[observé]`.

## Résultat attendu

Une personne qui ne connaît pas la méthode ouvre agf-studio pour la première fois, comprend ce que c'est, sait par quoi commencer, lit l'écran sans traduire son jargon, et sait dire pourquoi la conversation est éteinte quand elle l'est.

Aucun KPI n'est proposé : kpi-001 mesure l'usage hebdomadaire avec un agent, trop loin de ce premier contact pour que cette feature le déplace seule `[hypothèse]`.
Le résultat se démontre en rejouant la revue du premier usage avec une personne qui ne connaît pas la méthode.

## Périmètre

La frontière suivie est le premier contact : l'accueil du vault (sc-002), le panneau de conversation (sc-010) et les composants partagés qui disent un statut, un type ou un compteur (sc-017, sc-003, sc-004) ; la feature n'ajoute aucun écran `[hypothèse]`.

**Dans le périmètre**

- Le panneau de conversation éteinte dit en une phrase pourquoi elle l'est et ce qu'il y a à faire, en mots simples, et ne propose pas « Actualiser » quand une nouvelle lecture ne peut rien changer (opp-031).
- L'accueil d'une personne qui ouvre l'application pour la première fois dit en quelques lignes ce qu'est agf-studio, ce que contient son vault et trois premiers gestes, puis laisse place à la reprise du travail (opp-030).
- L'interface emploie des mots du métier : chaque compteur dit ce qu'il compte, chaque ID cité est accompagné de son titre, la livraison montre les titres des features, types et statuts s'affichent avec les mots de la méthode installée et leurs explications, lus par les commandes de la méthode, sans dictionnaire propre à agf-studio (opp-032, `prd#d54`, `ftr-028#d2`).

**Hors périmètre**

- Le guide de mise en route en quatre étapes (connexions, repositories liés, inbox, démarrage), qui reste dans `ftr-004` ; cette feature écrit l'accueil qui précède ou remplace ce guide pour qui n'en a pas besoin, sans le refaire.
- Le bouton « Répondre » sur une question (opp-034) et les onglets retrouvés après un rechargement (opp-033) : deux demandes distinctes, laissées à des features suivantes.
- Les huit décisions de la revue de la maquette (`src-013`, § 5) : elles sont au product owner ; cette feature en dépend pour les statuts (décision 7) et ne les tranche pas.
- La réécriture des artefacts eux-mêmes, par exemple une première question à poursuivre écrite en jetons GitLab : c'est le contenu du vault, pas l'interface.
- L'activation technique de la conversation : cette feature dit comment l'activer, elle ne la simplifie pas (`ftr-015`).

**Contraintes**

- Les mots du vault (types, statuts, IDs, chemins) sont écrits tels quels par le design (`design#cp1`), avec leur explication à la demande lue dans la méthode installée (`prd#d54`) ; tout autre affichage suit une décision du product owner et corrige le design, il ne le contourne pas.
- Le profil local par défaut est celui de la revue : la conversation y est éteinte, et le panneau doit y être juste sans rien supposer du réglage `[observé]`.
- La feature se place dans l'ordre de `prd#d47` : proposition, juste après les travaux Kubernetes et ftr-015, comme première feature d'interface ; `prd#d47` y met en attente ftr-004, ftr-013 et ftr-010 ; ftr-013 et ftr-010 sont `done` aujourd'hui, ftr-004 reste `draft` `[document]`.

## Évolutions d'interface

Aucune opération nouvelle (`ftr-028#d5`, `architecture#d119`). Une évolution du contrat de la découverte des capacités de conversation :

| Interface | Fichier | Nature | Story |
|---|---|---|---|
| `conversations` | `agf-studio-back:contracts/conversations-v2.json` | compatible | |

Le fichier est celui du back end, qui reste la référence ; il n'est pas copié ici. Schéma `Capabilities` (champ `reason`).

- Le front lit `reason` et choisit le texte d'après sa valeur (`runtime-disabled`, `activation-incomplete`, toute autre valeur ou son absence) ; il n'affiche pas « Actualiser » pour `runtime-disabled` (`req-102`).
- `dependency-unavailable`, déclarée au contrat et jamais émise, est soit émise par une sonde réelle, soit retirée de l'énumération : le choix est de l'architecte au moment du découpage ; tant qu'elle n'est pas émise, le front la traite comme une cause inconnue (`req-102#ac3`).
- Une cause nouvelle (Docker absent, méthode non supportée, jeton Copilot absent) n'entre dans l'énumération qu'avec l'observation qui la produit, par évolution additive : hors de cette feature.
- La colonne « Story » reste vide jusqu'au découpage.

## Terminé quand

Rejouées avec une personne qui ne connaît pas la méthode, sur le profil local par défaut :

1. Le panneau de conversation dit en mots simples pourquoi elle est éteinte et ce qu'il y a à faire, et aucun bouton « Actualiser » n'est proposé tant qu'une nouvelle lecture ne peut rien changer (`req-102#ac1`, `req-102#ac2`, `req-102#ac3`, `req-102#ac4`, `req-102#ac5`).
2. L'accueil de la première ouverture dit en quelques lignes ce qu'est agf-studio et propose trois premiers gestes, le premier étant le prochain pas du vault, sans que la personne ait lu la méthode (`req-103#ac1`, `req-103#ac2`, `req-103#ac3`, `req-103#ac6`).
3. Chaque compteur de l'accueil dit ce qu'il compte, et chaque ID cité sur l'accueil est accompagné de son titre (`req-104#ac1`, `req-104#ac2`, `req-104#ac3`, `req-106#ac1`, `req-106#ac2`).
4. Les types et les statuts s'affichent avec les mots de la méthode installée, de la même façon sur l'accueil, la liste, la page d'un artefact et l'historique, et leur explication à la demande vient de la méthode (`req-105#ac1`, `req-105#ac2`, `req-105#ac3`, `req-107#ac1`, `req-107#ac2`, `req-107#ac3`, `prd#d54`).
5. La navigation de la livraison montre le titre de chaque feature avant son nom de dossier (`req-108#ac1`, `req-108#ac2`).

## Hypothèses

- Les trois demandes se livrent ensemble parce qu'elles se jouent dans le même premier contact ; livrées séparément, la personne novice buterait encore sur les deux autres `[hypothèse]`.
- L'accueil guidé se montre à la première ouverture seulement, et se retrouve depuis la navigation ensuite, comme le guide de `ftr-004` (`ftr-004#d25`) `[hypothèse]`.

## Décisions

- **d1** · 2026-11-05 · La feature regroupe les opportunities opp-030, opp-031 et opp-032 ; opp-033 (onglets après rechargement) et opp-034 (répondre à une question) n'y entrent pas [hypothèse]. Raison : les trois premières se jouent dans le premier contact et ne demandent pas de décision d'architecture, hors la cause d'extinction (ftr-028#q4) ; opp-033 lève une limite décidée (req-086, req-087) et opp-034 dépend de la conversation disponible (opp-031).
  - Raison : Les trois premières se jouent dans le premier contact et demandent aucune décision d'architecture avant le contrat de la cause d'extinction ; opp-033 lève une limite décidée (req-086, req-087) et opp-034 dépend de la conversation disponible (opp-031). Revue du premier usage (src-014) lue le 2026-11-05.
  - Décidé par : PM
- **d2** · 2026-11-05 · Les types, les statuts et les transitions s'affichent avec les mots de la méthode installée, tels qu'elle les définit, et tout libellé ou toute explication qui les accompagne est lu dans ses définitions, son glossaire et son aide par les commandes `agf-method` ; agf-studio n'écrit aucun dictionnaire ni aucune traduction. « L'interface parle le langage du métier » veut donc dire : l'interface montre les mots de la méthode installée et leurs explications, lus par les commandes de la méthode. Si des libellés français sont voulus, le besoin est un feedback à agf-method (un libellé dans ses définitions), pas une couche de traduction dans le produit. Cela tranche la décision 7 de src-013 § 5 et lève la proposition « traduire à l'écran » de ftr-028#q1.
  - Raison : Précepte du product owner d'agf-studio du 2026-11-05 : « agf-studio is a viewer on top of agf-method, it should not include or add any extra logic. » Consigné dans prd#d54, qui étend prd#d5 et prd#d48.
  - Décidé par : product owner d'agf-studio
- **d3** · 2026-11-05 · ftr-028 vient juste après les travaux Kubernetes et ftr-015, comme première feature d'interface, avant ftr-004 (qui reste, plus tard) et le reste du travail d'interface (prd#d55, qui étend prd#d47). L'accueil du premier usage suit la décision 8.4.1 de src-013 (« Un accueil qui part du produit ») et précède le guide de ftr-004 [hypothèse] : le product owner a répondu « oui » à une question composée (suivre 8.4.1 ou la précéder ; précéder ou remplacer le guide de ftr-004) ; seule la précédence est lue ici, à confirmer quand l'analyste écrit les requirements.
  - Raison : Réponses « ok » (q2) et « oui » (q3) du product owner d'agf-studio, 2026-11-05 ; le PRD porte l'ordre de livraison dans prd#d55.
  - Décidé par : product owner d'agf-studio
- **d4** · 2026-11-05 · Le panneau d'une conversation indisponible s'adresse à un product owner seul : il est écrit en mots simples, compréhensible par n'importe qui, sans supposer de prérequis technique ni de tech lead à qui s'adresser.
  - Raison : Réponse du product owner d'agf-studio, 2026-11-05 : « lone PO, it has to be understandable by anyone ». Consigné aussi dans prd#d55.
  - Décidé par : product owner d'agf-studio
- **d5** · 2026-11-05 · Le front peut dire pourquoi la conversation est éteinte sans nouveau champ pour les cas que le back end observe aujourd'hui : la découverte `GET /api/v2/conversation-capabilities` renvoie `mode` (`reading`, `local-ephemeral`, `local-full`), `activation` (`unavailable` ou `ready`) et `reason` (`runtime-disabled` quand le runtime est éteint, `activation-incomplete` quand `local-full` n'est pas prêt). Le front valide déjà `reason` (`runtime-model.ts`) mais le jette : le panneau dit seulement « Les conversations ne sont pas disponibles dans ce profil. ». Le profil local par défaut (`reading`) renvoie `runtime-disabled`, donc la cause du premier usage est déjà dite. En revanche, Docker absent, images ou version de la méthode non supportées font échouer le démarrage du back end (préflight), sans réponse de découverte, et l'absence de jeton Copilot est propre à l'utilisateur et n'est pas observée à la découverte : le panneau ne peut pas les distinguer, et ne doit pas les deviner. À écrire dans « Évolutions d'interface » quand l'analyste écrit les requirements : (1) aucune opération nouvelle ; (2) le front lit `reason` et choisit le texte à partir de sa valeur, et n'affiche pas « Actualiser » pour `runtime-disabled` ; (3) `dependency-unavailable`, déclarée au contrat mais jamais émise, est soit émise par une sonde réelle soit retirée ; (4) une cause nouvelle (par exemple `docker-unavailable`, `provider-token-missing`, `method-version-unsupported`) n'entre au contrat qu'avec l'observation qui la produit, par ajout à l'énumération de `reason`. Règle de contrat : architecture#d119. Le texte de « comment l'activer » est un texte de produit (réglage du serveur), pas un mot de la méthode : prd#d54 ne s'y applique pas.
  - Raison : Lecture de `agf-studio-back` `main` (`RuntimeV2Controller`, `RuntimeSliceConfiguration`, `RuntimeProductionConfiguration`, `conversations-v2.json`) et du front (`workspace.component.ts`, `runtime-model.ts`, `side-chat.component`) par l'architecte, 2026-11-05.
  - Décidé par : Architect
- **d6** · 2026-11-05 · Les requirements de la feature sont écrits : req-102 (cap-super-agent), req-103 (cap-administration), req-104, req-105 et req-106 (cap-interface), req-107 et req-108 (cap-consultation), tous proposed et rangés dans la feature. « Terminé quand » cite leurs critères ; « Évolutions d'interface » porte la ligne de la découverte des capacités de conversation (interface conversations, conversations-v2.json, compatible, aucune opération nouvelle, reason lu par le front, dependency-unavailable émise ou retirée au découpage). Le périmètre dit « ce qu'il y a à faire » et non « qui peut l'activer », par ftr-028#d4 ; les trois gestes du bloc de bienvenue concilient « trois premiers gestes » et « un prochain pas » : le premier est le prochain pas. Le comportement de cap-interface est écrit en trois requirements (compteurs, explication à la demande, ID avec titre) parce qu'un requirement porte un seul comportement.
  - Raison : ftr-028#d2 à d5 ; req-102 à req-108 ; architecture#d119 ; écrans sc-002, sc-010, sc-017 mis à jour (sc-010#d7, sc-002#d6, sc-017#d10).
  - Décidé par : PM, sur la lecture de l'Analyst et de l'UX Designer

## Questions ouvertes
