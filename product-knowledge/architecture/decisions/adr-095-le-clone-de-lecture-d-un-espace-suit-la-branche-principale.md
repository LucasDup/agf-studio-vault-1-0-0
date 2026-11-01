---
id: adr-095
type: adr
title: "Le clone de lecture d'un espace suit la branche principale du remote : relu au démarrage, sur « actualiser » et à intervalle fixe, avancé en avance rapide seule sous son propre verrou, sans webhook"
status: superseded
template_version: 1
kind: decision
supersedes: adr-071
---

# adr-095 · Le clone de lecture d'un espace suit la branche principale du remote : relu au démarrage, sur « actualiser » et à intervalle fixe, avancé en avance rapide seule sous son propre verrou, sans webhook

## Porte sur

cap-administration, cap-consultation, req-046, req-047, agf-studio-back

## Empêche

Un poste qui ne voit jamais la fusion d'un collègue poussée depuis un autre poste ; une unité qui avance la seule référence de `main` pendant qu'une autre lit la copie de travail ; deux unités qui avancent le clone en même temps ; un clone qui diverge du remote.

## Règle

**Quand.** Pour chaque espace dont le remote du vault se lit avec le jeton du vault (adr-087), le back end relit la branche principale distante au démarrage, à chaque action « actualiser » et à intervalle fixe, par SpaceRepositoryGitPort seul (adr-090). L'intervalle est une valeur de configuration d'au plus 30 s ; avec la relecture toutes les 30 s des contrats `space-setup` et `space-progress` par le front, une fusion poussée depuis un autre poste se voit dans les 60 s qui suivent (req-046#ac2, req-047#ac7). Sans jeton du vault, aucune relecture. Le back end n'expose ni webhook ni route qui déclenche une relecture sans action de l'utilisateur.

**Comment.** Il avance le clone de lecture en avance rapide, branche et copie de travail ensemble (`git fetch` puis `git merge --ff-only`, jamais la seule référence), sans fusion, rebase ni push, le jeton n'étant passé à git qu'au moment de l'appel (adr-087). Il n'avance que si la branche principale locale n'a aucun commit absent du distant et si la copie de travail n'a aucun changement ; sinon il ne touche à rien et réessaie au tour suivant : le clone est identique au distant ou en retard, jamais divergent.

**Verrou.** Le clone a son propre verrou, local au back end, par espace : exclusif pour l'avance rapide, partagé pour les lectures des scripts d'agf-method (adr-093) `[hypothèse]`, si bien qu'une lecture ne voit jamais une copie de travail à moitié avancée. Il n'a aucun lien avec le verrou d'espace d'adr-085 et ne dépend d'aucune fusion de conversation en cours.

**Après une fusion.** L'avance de l'étape 5 d'adr-084 est cette même avance, sous ce même verrou ; `fusionnee` n'est annoncé qu'une fois le clone avancé (adr-085), l'avance refusée étant réessayée, et elle ne fait rien si l'intervalle l'a déjà faite.

**Cache et échec.** Un HEAD différent invalide ce que le back end a calculé dessus : progression et guide se recalculent à la lecture suivante. Un remote injoignable ou un jeton refusé ne change rien au clone et n'arrête pas le back end ; l'échec est journalisé sans le jeton (req-032).

Le back end ne garde aucun clone de repository de code (adr-087) : cette règle ne relit que le vault.

**Entrée en vigueur sur le poste.** Sur le poste, la règle s'applique avec le profil local d'adr-087 ; jusqu'à sa livraison, la version locale continue de relire le vault comme elle le fait, dans les limites d'adr-081.

## Pourquoi

Le product owner veut qu'une fusion d'un collègue se voie sur chaque poste dans la minute [déclaré] (product owner d'agf-studio, 2026-10-22, réponse à `ftr-004#q13`) ; le HEAD local ne change pas quand un autre poste pousse. Écartés : un webhook, une fusion du distant dans un clone qui a du travail local, une relecture à chaque lecture de page, l'avance de la seule référence. Le product owner a choisi, pour le verrou du clone de lecture, la solution la plus simple : un verrou propre au back end, sans lien avec le verrou d'espace d'adr-085 ni condition sur une fusion en cours [déclaré] (product owner d'agf-studio, `architecture#d56`, 2026-10-31).

## Depuis

2026-11-01

## Décidé par

Architect (agf-architecture), avec le product owner d'agf-studio
