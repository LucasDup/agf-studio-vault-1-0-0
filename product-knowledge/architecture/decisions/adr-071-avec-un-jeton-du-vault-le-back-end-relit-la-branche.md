---
id: adr-071
type: adr
title: "Avec un jeton du vault, le back end relit la branche principale distante toutes les 60 s et avance le clone en avance rapide"
status: proposed
template_version: 1
kind: decision
supersedes: null
---

# adr-071 · Avec un jeton du vault, le back end relit la branche principale distante toutes les 60 s et avance le clone en avance rapide

## Porte sur

cap-administration, cap-consultation, req-046, req-047

## Empêche

Un poste qui ne voit jamais la fusion faite par un collègue sur un autre poste, chaque poste ayant son clone (adr-048, adr-070) ; une unité qui relit le distant et fusionne dans le clone pendant qu'une autre y fusionne une conversation.

## Règle

Là où un jeton du vault est donné (connexion allumée, ou connexion éteinte avec `AGF_STUDIO_GITLAB_VAULT_TOKEN`, adr-070), le back end relit la branche principale distante du vault au plus toutes les 60 secondes, par SpaceRepositoryGitPort seul (adr-037), avec le jeton du vault.
Il avance la branche principale du clone en avance rapide seulement, et seulement quand aucune fusion de conversation n'est en cours dans le clone et que la branche principale locale n'a aucun commit absent du distant ; sinon il ne touche à rien et réessaie au tour suivant.
Jamais de fusion, de rebase ni de push à cette relecture ; les worktrees des conversations ne sont pas touchés : ils ramènent la branche principale au « OK » (adr-049).
La relecture et la fusion d'une conversation passent par le même verrou par espace (une fusion à la fois, adr-048).
Le nouveau HEAD invalide le cache comme le dit adr-023 : la progression et le guide se recalculent à la lecture suivante.
Un distant injoignable ou un jeton refusé à la relecture ne change rien au clone et n'arrête pas le back end ; l'échec est journalisé sans le jeton (req-032).
Sans jeton du vault, il n'y a aucune relecture du distant.

## Pourquoi

Le product owner veut qu'une fusion d'un collègue se voie sur chaque poste dans la minute [déclaré] (product owner d'agf-studio, 2026-10-22, réponse à `ftr-004#q13`). adr-023 relit le HEAD local, qui ne change pas quand un autre poste pousse ; cette décision le complète sans le contredire : sa règle (démarrage, « actualiser », intervalle, aucun webhook) reste. L'avance rapide seule garde le clone identique au distant ou en avance sur lui, jamais divergent, comme « OK » le garantit déjà (adr-070). Écartés : un webhook (refusé par adr-023), une fusion du distant dans un clone qui a du travail local (risque de conflit hors d'une conversation), une relecture à chaque lecture de page (coût et délai sur chaque appel).

## Depuis

2026-10-22

## Décidé par

Architect, avec le product owner d'agf-studio
</content>
</invoke>
