---
id: ftr-028
type: feature
title: "Comprendre et démarrer : la conversation explique son état, l'accueil guide en quelques lignes, l'interface parle le langage du métier"
status: in-progress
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

Aucune opération nouvelle (`ftr-028#d5`, `architecture#d119`). Deux évolutions compatibles : le contrat de la découverte des capacités de conversation et la lecture de l'aperçu du vault (`ftr-028#d19`, `ftr-028#d20`) :

| Interface | Fichier | Nature | Story |
|---|---|---|---|
| `conversations` | `agf-studio-back:contracts/conversations-v2.json` | compatible | sty-123, sty-124 |
| `vault-overview` | `agf-studio-back:contracts/openapi.yaml` | compatible | sty-124 |

Le fichier est celui du back end, qui reste la référence ; il n'est pas copié ici. Schéma `Capabilities` (champ `reason`) pour `conversations` ; opération `getVaultOverview`, schéma `Overview` pour `vault-overview`, dont chaque groupe annonce la liste des statuts qu'il additionne, lue dans les définitions de la méthode (`ftr-028#d19`).

- Le front lit `reason` et choisit le texte d'après sa valeur (`runtime-disabled`, `activation-incomplete`, toute autre valeur ou son absence) ; il n'affiche pas « Actualiser » pour `runtime-disabled` (`req-102`).
- `dependency-unavailable`, déclarée au contrat et jamais émise, est retirée de l'énumération (`ftr-028#d20`), par sty-124 après sty-123 ; d'ici là, le front la traite comme une cause inconnue (`req-102#ac3`).
- Une cause nouvelle (Docker absent, méthode non supportée, jeton Copilot absent) n'entre dans l'énumération qu'avec l'observation qui la produit, par évolution additive : hors de cette feature.
- La colonne « Story » porte la story qui applique chaque ligne (ftr-028#d18).

## Terminé quand

Rejouées avec une personne qui ne connaît pas la méthode, sur le profil local par défaut :

1. Le panneau de conversation dit en mots simples pourquoi elle est éteinte et ce qu'il y a à faire, et aucun bouton « Actualiser » n'est proposé tant qu'une nouvelle lecture ne peut rien changer (`req-102#ac1`, `req-102#ac2`, `req-102#ac3`, `req-102#ac4`, `req-102#ac5`, `req-102#ac6`).
2. L'accueil de la première ouverture dit en quelques lignes ce qu'est agf-studio et propose trois premiers gestes, le premier étant le prochain pas du vault, sans que la personne ait lu la méthode (`req-103#ac1`, `req-103#ac2`, `req-103#ac3`, `req-103#ac6`, `req-103#ac8`).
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
- **d7** · 2026-11-05 · Verdict global : passable — revue de ftr-028 et de req-102 à req-108 (lentilles Critique et Cas limites, grille du testeur : critères observables, rôles, transitions, répétition, refus sans effet de bord ; écrans sc-002, sc-003, sc-004, sc-010, sc-017 en contexte). Dimensions : Critique mince (un constat élevé ouvert, ftr-028#q6), Cas limites correcte après corrections. Constats élevés : 4. (1) req-102 : la lecture de la découverte qui échoue n'avait pas de critère ; corrigé, req-102#ac6. (2) req-103#ac3 et #ac5 : sans question ni PRD, ou PRD répété, le nombre de gestes n'était pas dit ; corrigé, req-103#ac3 et req-103#ac8. (3) req-105#ac3 : la transition `draft` vers `ready` n'existe pas pour une feature ; corrigé en `validated` vers `ready`, dont les conditions se lisent dans `gates_fr` de `agf-method resolve --artefact feature`. (4) req-105 et req-107 écrivent le statut en identifiant anglais alors que la méthode donne un libellé par statut ; reporté au product owner, ftr-028#q6. Constats moyens corrigés : req-102#ac2 (action « Actualiser » et répétition), req-102#ac4 (mots simples pour les deux causes), req-105#ac4 (délai dépassé). Constats moyens reportés au product owner, sans effet sur la validation : req-102 (un viewer voit-il le panneau ? aucun critère), req-103#ac6 (« première fois » : navigateur et espace, stockage indisponible), req-104#ac1 et #ac3 (pluriel, singulier et zéro de « 20 requirements au statut active »), req-107#ac3 (l'historique n'a aucun identifiant de test dans les écrans). Faibles : req-106 (ID connu au titre illisible), req-103#ac6 (rechargement après le lien Bienvenue), req-105#ac5 (pointeur seul), req-102 (le champ `reason` nommé dans l'énoncé). « Terminé quand » 1 et 2 citent désormais req-102#ac6 et req-103#ac8.
  - Raison : Revue indépendante demandée avant `validated` (agf-review, rôle reviewer) ; le skill ne corrige pas lui-même : les corrections sont faites par l'Analyst, le constat qui touche ftr-028#d2 est reporté au product owner (findings.md, « reporter »).
  - Décidé par : reviewer
- **d8** · 2026-11-05 · The feature checklist passes.
  - Raison : Structure et contenu relus contre la checklist de feature : sections et ordre, 5 contrôles « Terminé quand » qui citent chacun des critères, hors périmètre explicite, ligne d'interface compatible, aucune personne nommée. Réserve : ftr-028#q6 (libellés de statut de la méthode), question de produit non bloquante, pas un échec de la checklist. Verdict ftr-028#d7.
  - Décidé par : reviewer
- **d9** · 2026-11-05 · Every requirement that names this feature in its `features` passes the requirement checklist.
  - Raison : req-102 à req-108 relus contre la checklist de requirement après les corrections de la revue (ftr-028#d7) : un comportement chacun, EARS, critères décidables, rôles, répétition et refus sans effet de bord couverts, statuts existants, `agf-method check` à 0 erreur et 0 avertissement sur les trois requirements corrigés. Les constats moyens reportés sont au product owner.
  - Décidé par : reviewer
- **d10** · 2026-11-05 · The `edge-case-hunter` lens of `agf-review` has run on the feature and its requirements and its verdict is recorded in the decisions.
  - Raison : La lentille Cas limites a tracé la feature et req-102 à req-108 dans un contexte neuf (rôles, transitions interdites, répétitions, refus, bornes, données vides ou absentes) ; son verdict est dans ftr-028#d7 : mince avant corrections, correcte après.
  - Décidé par : reviewer
- **d11** · 2026-11-05 · Revue de l'architecte de la ligne « Évolutions d'interface » de ftr-028 : compatible. (1) L'interface `conversations` existe dans les Interfaces d'ARCHITECTURE.md, et son fichier `agf-studio-back:contracts/conversations-v2.json` existe dans le back end, qui reste la référence ; la feature ne change aucune route ni aucun schéma, donc aucun fichier de contrat n'est écrit ici (adr-004 : la source est le fichier du code dès qu'il existe) et aucune opération ne s'ajoute. (2) Le schéma `Capabilities` rend `reason` obligatoire et nullable ; le front choisit son texte d'après la valeur, ce que prévoit architecture#d119 (une cause est une observation du back end, jamais un texte du front). (3) Un point de conception pour le découpage : `runtime-model.ts` rejette aujourd'hui toute valeur de `reason` hors des trois déclarées (`requireValue(oneOf(...) || null)`), et le contrat refuse `reason` absent ; req-102#ac3 (« une valeur autre ») n'est donc pas tenu par le front actuel, et une cause ajoutée plus tard (Docker absent, par exemple) ferait échouer la lecture de la découverte au lieu d'être traitée comme inconnue. La story qui change le panneau doit relâcher cette validation (accepter toute chaîne ou null) avant que le back end n'émette une cause de plus ; sans cela, l'évolution additive d'architecture#d119 n'est compatible que pour un front à jour. (4) `dependency-unavailable` : aucune sonde réelle n'existe ; l'émettre ou la retirer est un choix du découpage, posé en ftr-028#q7 ; retirer une valeur jamais émise ne casse aucun lecteur, mais le front à jour doit d'abord ne plus la citer. (5) La cause d'un échec de préflight (Docker absent, méthode non supportée) n'atteint pas la découverte : le front voit une erreur réseau, traitée par req-102#ac6. Aucune nouvelle décision d'architecture n'est nécessaire.
  - Raison : Lecture de ftr-028 (ligne d'interface), d'architecture#d119, d'adr-004, du schéma `Capabilities` de `agf-studio-back:contracts/conversations-v2.json` et de `agf-studio-front:src/app/runtime/runtime-model.ts`, 2026-11-05.
  - Décidé par : Architect
- **d12** · 2026-11-05 · The architect has also reviewed the feature, because it touches the architecture (it changes an interface, or it or a requirement naming it cites an adr).
  - Raison : Revue de l'architecte de la ligne d'interface consignée en ftr-028#d11 : compatible, aucune opération nouvelle ; le point de validation du front et `dependency-unavailable` sont au découpage (ftr-028#q7).
  - Décidé par : Architect
- **d13** · 2026-11-05 · Les libellés des statuts, des types et des transitions sont ceux que donne la méthode installée (`agf-method resolve --artefact <type>`, champ `label`, et `gates_fr`) : agf-studio les affiche tels quels, en français donc, et montre l'identifiant technique dans le panneau d'explication, jamais une table de traduction propre au produit. Aucun feedback à agf-method n'est nécessaire. Décidé par : product owner d'agf-studio, 2026-11-05.
  - Raison : Réponse du product owner d'agf-studio à ftr-028#q6, 2026-11-05 : le libellé est lu par la commande de la méthode, donc dans le précepte prd#d54 ; elle précise ftr-028#d2, dont la phrase sur un feedback à agf-method ne s'applique plus.
  - Décidé par : product owner d'agf-studio
- **d14** · 2026-11-05 · Tranché au découpage : l'Architect choisit entre une sonde réelle et le retrait de la valeur `dependency-unavailable` ; d'ici là le front la traite comme une cause inconnue.
  - Raison : Réponse du product owner d'agf-studio à ftr-028#q7, 2026-11-05 ; le choix reste à l'Architect, au découpage de ftr-028.
  - Décidé par : product owner d'agf-studio
- **d15** · 2026-11-05 · Points moyens et faibles de la revue (ftr-028#d7, R8 à R12) : le panneau d'indisponibilité est le même pour tout membre, sans mention de rôle ; la « première fois » est mémorisée par navigateur et par espace, et un stockage bloqué revient à une première fois ; les noms accessibles des compteurs traitent le singulier et le zéro ; un identifiant de test est ajouté pour le contrôle d'explication dans l'historique ; les quatre petits écarts de R12 sont repris. Ces points sont appliqués par l'Analyst et l'UX Designer avant le découpage, sans nouvelle validation. Décidé par : product owner d'agf-studio, 2026-11-05.
  - Raison : Décision du product owner d'agf-studio, 2026-11-05, sur les constats R8 à R12 de la revue consignée en ftr-028#d7.
  - Décidé par : product owner d'agf-studio
- **d16** · 2026-11-05 · Passage au statut validated confirmé : La checklist de la feature est validée. ; Chaque requirement qui nomme cette feature dans son champ `features` passe la checklist des requirements. ; La revue cas limites (`edge-case-hunter`) du skill review a été exécutée sur la feature et ses requirements et son verdict est enregistré dans les décisions. ; L'Architect a aussi relu la feature, parce qu'elle touche l'architecture (elle change une interface, ou elle ou un requirement qui la nomme cite un adr).
  - Raison : confirmé par product-owner
  - Décidé par : product-owner
- **d17** · 2026-11-05 · Validée par le product owner d'agf-studio le 2026-11-05 : finalité, périmètre, requirements req-102 à req-108, écrans sc-002, sc-003, sc-004, sc-010, sc-017 et ligne d'interface relus ; place dans l'ordre de livraison selon prd#d55.
  - Raison : Les lignes de revue du passage à validated (ftr-028#d16) sont satisfaites par les décisions du reviewer et de l'Architect ftr-028#d8, d9, d10 et d12, sur le verdict ftr-028#d7 ; les réponses du product owner sont ftr-028#d13 à d15.
  - Décidé par : product owner d'agf-studio
- **d18** · 2026-11-05 · Découpe de la feature : huit stories de comportement du front (sty-125 balle traçante, sty-126, sty-127, sty-128, sty-129, sty-130, sty-131, sty-132) et deux stories d'interface comptées à part, sty-123 (front, conversations : le front accepte toute cause) et sty-124 (back end, vault-overview : chaque groupe annonce ses statuts). Ordre : sty-123, sty-124, sty-125, sty-126, sty-127, sty-128, sty-129, sty-130, sty-131, sty-132. Parallèle : sty-125, sty-129 et sty-132 n'ont aucun prérequis. Les libellés, les types et les explications se lisent par la route method-help (rubrique lifecycles) déjà servie par le back end : aucune story du back end pour eux. Aucune story ne cite sty-106 : le panneau d'indisponibilité tient dans le profil reading. dependency-unavailable : le front la traite comme une cause inconnue (ftr-028#d14) ; le choix de l'Architect est la question ftr-028#q8, sans effet sur le découpage. Écart de périmètre : sty-124 ajoute un champ compatible à l'interface vault-overview, que la ligne d'interface de la feature ne porte pas ; la ligne et la confirmation sont à l'Architect (sty-124#q1, bloquante pour sty-124), la feature reste validated (D93). Hypothèse [hypothèse] : le sens d'un statut est ce que la méthode donne (genre, conditions, statuts atteignables), sty-125#d1.
  - Raison : Découpage par l'analyste sur la lecture des requirements req-102 à req-108, des écrans sc-002, sc-003, sc-004, sc-010, sc-017 et du code de agf-studio-front et agf-studio-back (MethodHelpProjection, OverviewGroup, runtime-model.ts, vault-overview.component) ; ftr-028#d13 et d14.
  - Décidé par : analyste
- **d19** · 2026-11-05 · Revue de l'architecte de l'évolution de l'interface `vault-overview` portée par sty-124 : acceptée, compatible, sans retrait. Chaque groupe de l'aperçu (« en cours », « prévu », « en vigueur ») gagne un champ qui liste les identifiants des statuts qu'il additionne, dans l'ordre des groupes déjà fixé ; les champs, les comptes et l'ordre déjà lus ne changent pas, un lecteur qui ignore le champ lit l'aperçu comme avant, et un vault sans artefact garde ses groupes vides sans liste inventée. La liste est lue dans les définitions de la méthode installée (`agf-method resolve --artefact <type>`), jamais dans une table écrite dans le produit : le rattachement des statuts aux groupes (`OverviewGroup`, req-030) reste dans le back end, et le front n'écrit aucun rattachement (prd#d54). Le fichier de référence est `agf-studio-back:contracts/openapi.yaml` (opération `getVaultOverview`, schéma `Overview`) : le back end reste la référence, aucun fichier n'est copié dans `contracts/` de la feature (adr-004). La ligne `vault-overview` est ajoutée à « Évolutions d'interface » (nature compatible, story sty-124) ; l'interface existe déjà dans les Interfaces d'ARCHITECTURE.md, aucune opération ne s'ajoute (ftr-028#d5 reste vrai pour les opérations). Confirmation de la ligne par l'Architect ; celles du Developer, du UX designer et du PM restent à recueillir à l'Accept, comme pour la ligne `conversations`.
  - Raison : Lecture de sty-124 et de sa question q1, de ftr-028#d18, de prd#d54, d'architecture#d119 et d'adr-004, du schéma `Overview` et de l'opération `getVaultOverview` de `agf-studio-back:contracts/openapi.yaml`, 2026-11-05. Sans cette liste, le front devrait connaître le rattachement des statuts aux groupes pour écrire ce que compte une tuile, ce que prd#d54 interdit ; le champ est additif et sert req-104#ac2.
  - Décidé par : Architect
- **d20** · 2026-11-05 · `dependency-unavailable` est retirée de l'énumération de `Capabilities.reason` (`agf-studio-back:contracts/conversations-v2.json`) : aucune sonde réelle ne l'émet (le back end ne l'émet nulle part, `RuntimeV2Controller` renvoie `runtime-disabled` ou `activation-incomplete`), et architecture#d119 veut qu'une valeur ne soit déclarée que si le back end peut l'émettre. Retirer une valeur jamais émise ne casse aucun lecteur. Aucune sonde n'est ajoutée : une cause qui naîtrait d'une observation réelle entrerait plus tard par ajout à l'énumération, hors de cette feature (ftr-028, « Évolutions d'interface »). Le retrait est porté par sty-124, la seule story du back end de la feature : sty-123 ne touche que le front et s'interdit tout changement du contrat du back end (sty-123#c3). Il passe après sty-123 (ordre de ftr-028#d18), pour que le front à jour ait cessé de citer la valeur avant qu'elle ne quitte le contrat (ftr-028#d11, point 4). Conséquence pour le découpage, à reprendre par l'Analyst dans les stories `draft` : sty-124 gagne un critère (le contrat des conversations ne déclare plus `dependency-unavailable` et le back end n'en émet toujours aucune) et, dans ses Limites, l'exception au « contrat de l'aperçu » ; sty-123#c2 et #c3 ne citent plus `dependency-unavailable` comme valeur déclarée (le front la traite comme une cause inconnue) ; la colonne « Story » de la ligne `conversations` porte sty-123 et sty-124.
  - Raison : Réponse à ftr-028#q8, choix confié à l'Architect par ftr-028#d14 : architecture#d119 (une valeur n'est déclarée que si le back end peut l'émettre), ftr-028#d11 (point 4), lecture de `conversations-v2.json`, du back end (aucune émission) et de `runtime-model.ts`, sty-123#c3, 2026-11-05. Une sonde réelle serait une nouvelle story du back end sans besoin du product owner.
  - Décidé par : Architect
- **d21** · 2026-11-05 · Confirmation par le rôle Developer de la « Évolutions d'interface » de ftr-028 : interface `conversations` (`agf-studio-back:contracts/conversations-v2.json`, compatible, sty-123 et sty-124)
  - Raison : Lecture de la ligne contre ftr-028#d11, d19 et d20 : changement additif ou retrait d'une valeur jamais émise, réalisable par sty-123 (front) puis sty-124 (back end), sans casser de lecteur.
  - Décidé par : Developer (délégation du product owner, 2026-11-05)
- **d22** · 2026-11-05 · Confirmation par le rôle Developer de la « Évolutions d'interface » de ftr-028 : interface `vault-overview` (`agf-studio-back:contracts/openapi.yaml`, compatible, sty-124)
  - Raison : Lecture de la ligne contre ftr-028#d19 : champ additif lu dans les définitions de la méthode, réalisable par sty-124, un lecteur qui l'ignore lit l'aperçu comme avant.
  - Décidé par : Developer (délégation du product owner, 2026-11-05)
- **d23** · 2026-11-05 · Confirmation par le rôle UX designer de la « Évolutions d'interface » de ftr-028 : interface `conversations` (`agf-studio-back:contracts/conversations-v2.json`, compatible, sty-123 et sty-124)
  - Raison : Le panneau d'indisponibilité choisit son texte d'après la valeur de `reason` et traite toute autre valeur comme une cause inconnue (req-102#ac3, ftr-028#d20) : la ligne sert le parcours.
  - Décidé par : UX designer (délégation du product owner, 2026-11-05)
- **d24** · 2026-11-05 · Confirmation par le rôle UX designer de la « Évolutions d'interface » de ftr-028 : interface `vault-overview` (`agf-studio-back:contracts/openapi.yaml`, compatible, sty-124)
  - Raison : La liste des statuts de chaque groupe permet à la tuile d'écrire ce qu'elle compte (req-104#ac2, sc-002) : la ligne sert le parcours.
  - Décidé par : UX designer (délégation du product owner, 2026-11-05)
- **d25** · 2026-11-05 · Confirmation par le rôle PM de la « Évolutions d'interface » de ftr-028 : interface `conversations` (`agf-studio-back:contracts/conversations-v2.json`, compatible, sty-123 et sty-124)
  - Raison : La ligne sert req-102 et ne change aucune opération (ftr-028#d5, d20) ; le retrait de `dependency-unavailable` est dans le périmètre de la feature (ftr-028#d14, d20).
  - Décidé par : PM (délégation du product owner, 2026-11-05)
- **d26** · 2026-11-05 · Confirmation par le rôle PM de la « Évolutions d'interface » de ftr-028 : interface `vault-overview` (`agf-studio-back:contracts/openapi.yaml`, compatible, sty-124)
  - Raison : La ligne sert req-104#ac2 et reste dans le périmètre de la feature (ftr-028#d19).
  - Décidé par : PM (délégation du product owner, 2026-11-05)
- **d27** · 2026-11-05 · Verdict : acceptée — Verdict global : bon. Revue de la décision d'acceptation de ftr-028 pour le build : la feature est cohérente, découpée en dix stories couvertes, et ses interfaces sont confirmées.
  - Raison : Dimensions : Découpage solide (dix stories, couverture vérifiée par le script, ordre et prérequis de ftr-028#d18) ; Interfaces solide (lignes `conversations` et `vault-overview` confirmées par l'Architect, le Developer, le UX designer et le PM, ftr-028#d11, d19, d21 à d26) ; Stories correcte (sty-123 et sty-124 reprises sur ftr-028#d20 par l'Analyst avant l'acceptation, sty-123#d1 et sty-124#d1). Décisions relues depuis `validated` : d18 (découpe en dix stories, jugée cohérente avec les requirements req-102 à req-108), d19 (champ additif de `vault-overview`, compatible), d20 (retrait de `dependency-unavailable`, porté par sty-124 après sty-123 : l'ordre garde un front à jour avant le retrait), d21 à d26 (confirmations) et les deux décisions d'alignement de sty-123 et sty-124. Constats : [Stories] faible · Hypothèse portée par sty-125#d1 (le sens d'un statut est ce que la route des cycles de vie renvoie ; la méthode n'ajoute pas de phrase de définition) (sty-125#d1) — tagguée `[hypothèse]`, admise par le gate (D110). Correction : à confirmer par le product owner. [Feature] faible · Hypothèses du niveau feature ftr-028#d1 et d3 et deux items de « Hypothèses » restent à confirmer par le product owner (ftr-028). Correction : aucune avant le build, elles ne bloquent pas.
  - Décidé par : PM (délégation du product owner, 2026-11-05)
  - Verdict : acceptée
- **d28** · 2026-11-05 · Passage au statut ready confirmé : Le skill breakdown a découpé les stories de la feature. ; Chaque évolution d'interface de « Évolutions d'interface » est confirmée par le Developer, le UX designer, le PM et l'Architect, et chaque confirmation est enregistrée dans les décisions. ; Chaque décision enregistrée depuis que la feature est `validated`, y compris les changements de périmètre du découpage, est relue dans le verdict d'acceptation.
  - Raison : confirmé par PM (délégation du product owner, 2026-11-05)
  - Décidé par : PM (délégation du product owner, 2026-11-05)

## Questions ouvertes
