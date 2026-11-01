---
id: adr-101
type: adr
title: "Le back end garde un clone de lecture du vault par espace et un clone en lecture seule de chaque repository de code lié, relus à intervalle fixe et avancés en avance rapide seule sous leur propre verrou, sans webhook"
status: superseded
template_version: 1
kind: decision
supersedes: adr-095
---

# adr-101 · Le back end garde un clone de lecture du vault par espace et un clone en lecture seule de chaque repository de code lié, relus à intervalle fixe et avancés en avance rapide seule sous leur propre verrou, sans webhook

## Porte sur

cap-administration, cap-consultation, req-046, req-047, req-066, agf-studio-back

## Empêche

Un poste qui ne voit jamais la fusion d'un collègue poussée depuis un autre poste ; une unité qui avance la seule référence de `main` pendant qu'une autre lit la copie de travail ; deux unités qui avancent ou créent le même clone en même temps ; un clone qui diverge du remote ; un clone de code partiel présenté comme lié, écrit par le back end ou qui porte un jeton.

## Règle

**Quand.** Pour chaque espace dont le remote du vault se lit avec le jeton du vault (adr-087), le back end relit la branche principale distante au démarrage, à chaque action « actualiser » et à intervalle fixe, par SpaceRepositoryGitPort seul (adr-090). L'intervalle est une valeur de configuration d'au plus 30 s ; avec la relecture toutes les 30 s des contrats `space-setup` et `space-progress` par le front, une fusion poussée depuis un autre poste se voit dans les 60 s qui suivent (req-046#ac2, req-047#ac7). Sans jeton du vault, aucune relecture. Le back end n'expose ni webhook ni route qui déclenche une relecture sans action de l'utilisateur.

**Comment.** Il avance le clone de lecture en avance rapide, branche et copie de travail ensemble (`git fetch` puis `git merge --ff-only`, jamais la seule référence), sans fusion, rebase ni push, le jeton n'étant passé à git qu'au moment de l'appel (adr-087). Il n'avance que si la branche principale locale n'a aucun commit absent du distant et si la copie de travail n'a aucun changement ; sinon il ne touche à rien et réessaie au tour suivant : le clone est identique au distant ou en retard, jamais divergent.

**Verrou.** Le clone a son propre verrou, local au back end, par espace : exclusif pour l'avance rapide, partagé pour les lectures des scripts d'agf-method (adr-093) `[hypothèse]`, si bien qu'une lecture ne voit jamais une copie de travail à moitié avancée. Il n'a aucun lien avec le verrou d'espace d'adr-085 et ne dépend d'aucune fusion de conversation en cours.

**Après une fusion.** L'avance de l'étape 5 d'adr-084 est cette même avance, sous ce même verrou ; `fusionnee` n'est annoncé qu'une fois le clone avancé (adr-085), l'avance refusée étant réessayée, et elle ne fait rien si l'intervalle l'a déjà faite.

**Cache et échec.** Un HEAD différent invalide ce que le back end a calculé dessus : progression et guide se recalculent à la lecture suivante. Un remote injoignable ou un jeton refusé ne change rien au clone et n'arrête pas le back end ; l'échec est journalisé sans le jeton (req-032).

**Clones du code.** Le back end clone aussi, en lecture seule, chaque repository de code lié de l'espace (req-066, architecture#d89), dans `code/<repository>/` du dossier des données du poste (req-066, adr-087) ; sur le profil partagé, leur volume reste à décider `[hypothèse]` (architecture#q45, sur l'effet des pods éphémères). Ces clones ne servent qu'à la lecture par le back end ; ils ne sont jamais montés dans une session, qui reçoit son propre clone de l'auxiliaire git (adr-083).
- *Lier et délier.* « Lier » vérifie que le vault déclare le repository, que le jeton du code est donné et accepté et que la branche déclarée existe sur le remote, puis clone sur cette branche, avec le jeton du code, et ajoute le repository à la liste des repositories liés (adr-097) ; sinon il refuse sans rien écrire, en disant laquelle des causes s'applique : repository non déclaré, jeton du code absent, jeton refusé par GitLab, remote muet, branche absente. « Délier » retire le repository de la liste et supprime son clone. Un repository n'est montré lié que dans la liste et avec un clone complet. Tout membre de l'espace peut lier.
- *Aucun clone partiel.* Un clone qui échoue ne laisse rien dans le dossier des données ; au démarrage, le back end supprime les clones partiels et les clones absents de la liste des repositories liés, et reclone, avec le jeton du code, chaque repository lié sans clone complet.
- *Jeton.* Le jeton du code n'est passé à git qu'au moment de l'appel et n'est écrit nulle part dans le clone (adresse du remote, `.git/config`, fichier), comme pour le vault ; le back end contrôle après chaque clone que `.git/config` n'en contient aucun (adr-087). Une adresse rendue ou journalisée passe par le retrait de credential d'adr-088.
- *Relecture.* Au démarrage, à chaque action « actualiser » et à chaque intervalle, comme pour le vault, le back end relit, par SpaceRepositoryGitPort (adr-090), la branche déclarée du remote de chaque repository lié et avance son clone en avance rapide seule, sous un verrou par repository `[hypothèse]`, sur les mêmes conditions que pour le vault ; il n'y a aucune relecture sans jeton du code. Un jeton refusé ou un remote injoignable laissent le clone à sa dernière révision, la ligne du repository dit laquelle des deux causes s'applique, l'échec est journalisé sans le jeton et l'étape des repositories liés ne change pas d'état (req-066#ac11).
- *Retrait par le vault.* Quand une relecture du vault ne déclare plus un repository lié, le back end le délie et supprime son clone (req-066#ac12). Deux « Lier » simultanés du même repository font un seul clone, sans erreur pour aucun (req-066#ac14).
- *Verrou.* Le verrou par repository `[hypothèse]` couvre aussi la création et la suppression du clone : un « Délier » ou un retrait par le vault n'a pas lieu pendant une avance, et deux « Lier » du même repository font un seul clone.
- *Lecture seule.* Le back end ne fait aucun commit, branch ni push sur le remote d'un repository de code ; dans son clone il ne fait que cloner, avancer en avance rapide et supprimer ; il ne lit ni n'écrit jamais la copie de travail de l'utilisateur.

**Entrée en vigueur sur le poste.** Sur le poste, la règle s'applique avec le profil local d'adr-087 ; jusqu'à sa livraison, la version locale continue de relire le vault comme elle le fait, dans les limites d'adr-081.

## Pourquoi

Le product owner veut qu'une fusion d'un collègue se voie sur chaque poste dans la minute [déclaré] (product owner d'agf-studio, 2026-10-22, réponse à `ftr-004#q13`) ; le HEAD local ne change pas quand un autre poste pousse. Écartés : un webhook, une fusion du distant dans un clone qui a du travail local, une relecture à chaque lecture de page, l'avance de la seule référence. Le product owner a choisi, pour le verrou du clone de lecture, la solution la plus simple : un verrou propre au back end, sans lien avec le verrou d'espace d'adr-085 ni condition sur une fusion en cours [déclaré] (product owner d'agf-studio, `architecture#d56`, 2026-10-31).

Le product owner veut aussi que le back end clone les repositories de code liés, en lecture seule [déclaré] (product owner d'agf-studio, 2026-11-01, « ce sera avec clone », `architecture#d89`, qui corrige `architecture#d88`) : le back end y lit, par exemple, les branches principales d'un repository lié (`ftr-004#d30`, `[hypothèse]` : lues dans le clone une fois l'évolution d'agf-method livrée). Les clones du back end et ceux des pods se distinguent : l'auxiliaire git continue de cloner le code pour l'agent de chaque pod, à chaque création (adr-083). Écartés : un clone du code partagé avec les sessions (adr-083 interdit un volume partagé entre le back end et les sessions) et l'absence de clone dans le back end (`architecture#d88`, corrigée par `architecture#d89`).

## Depuis

2026-11-01

## Décidé par

product owner d'agf-studio (architecture#d89) ; Architect
