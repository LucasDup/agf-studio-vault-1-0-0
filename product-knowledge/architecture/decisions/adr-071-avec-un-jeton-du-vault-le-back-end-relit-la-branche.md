---
id: adr-071
type: adr
title: "Là où le remote du vault se lit, le back end le relit au moins toutes les 30 s et à chaque « actualiser », et avance le clone et sa copie de travail en avance rapide"
status: superseded
template_version: 1
kind: decision
supersedes: null
---

# adr-071 · Là où le remote du vault se lit, le back end le relit au moins toutes les 30 s et à chaque « actualiser », et avance le clone et sa copie de travail en avance rapide

## Porte sur

cap-administration, cap-consultation, req-046, req-047, req-066

## Empêche

Un poste qui ne voit jamais la fusion faite par un collègue sur un autre poste, chaque poste ayant son clone (adr-048, adr-072) ; une unité qui avance la seule référence de la branche principale pendant qu'une autre lit la copie de travail par les scripts d'agf-method ; une unité qui relit le distant et fusionne dans le clone pendant qu'une autre y fusionne une conversation.

## Règle

Là où le remote du vault se lit, avec le jeton du vault (connexion allumée, ou connexion éteinte avec `AGF_STUDIO_GITLAB_VAULT_TOKEN`, adr-070) ou, connexion éteinte sans jeton du vault, avec les credentials git du poste (adr-072), le back end relit la branche principale distante du vault au moins toutes les 30 secondes, et aussi à chaque action « actualiser » (adr-023), par SpaceRepositoryGitPort seul (adr-037).

Il avance alors le clone du vault en avance rapide, branche et copie de travail ensemble (`git fetch` puis `git merge --ff-only` de la branche principale distante, jamais la seule référence), sous le verrou par espace (adr-048) et seulement quand toutes ces conditions tiennent : aucune fusion de conversation n'est en cours, aucun script d'agf-method ne lit le clone, la branche principale locale n'a aucun commit absent du distant, la copie de travail du clone n'a aucun changement.
Le verrou par espace est exclusif pour une fusion de conversation et pour l'avance rapide, partagé pour les lectures des scripts d'agf-method (adr-018, adr-043) `[hypothèse]` : une lecture ne voit jamais une copie de travail à moitié avancée.
Si une condition ne tient pas, il ne touche à rien et réessaie au tour suivant.

Jamais de fusion, de rebase ni de push à cette relecture ; les worktrees des conversations ne sont pas touchés : ils ramènent la branche principale au « OK » (adr-049).
Le nouveau HEAD invalide le cache comme le dit adr-023 : la progression et le guide se recalculent à la lecture suivante.
Avec la relecture du front toutes les 30 secondes (contrats `space-setup` et `space-progress`), une fusion poussée sur le remote depuis un autre poste se voit dans les 60 s qui suivent (req-046#ac2, req-047#ac7).
Le même tour relit le remote de chaque repository de code lié et avance son clone en avance rapide de la même façon (req-066#ac3).
Un remote injoignable ou un jeton refusé à la relecture ne change rien au clone et n'arrête pas le back end ; l'échec est journalisé sans le jeton (req-032) et dit sur la ligne concernée (req-066#ac11).
Là où le remote du vault ne se lit pas (ni jeton du vault, ni credentials git du poste), il n'y a aucune relecture du distant du vault.

## Pourquoi

Le product owner veut qu'une fusion d'un collègue se voie sur chaque poste dans la minute [déclaré] (product owner d'agf-studio, 2026-10-22, réponse à `ftr-004#q13`). adr-023 relit le HEAD local, qui ne change pas quand un autre poste pousse ; cette décision le complète sans le contredire : sa règle (démarrage, « actualiser », intervalle, aucun webhook) reste, et « actualiser » relit aussi le distant. Relire au moins toutes les 30 s, et non au plus toutes les 60 s, laisse au front 30 s de relecture dans la borne de 60 s. Avancer la copie de travail avec la branche, et non la seule référence, garde ce que lisent les scripts d'agf-method égal au HEAD. L'avance rapide seule garde le clone identique au distant ou en avance sur lui, jamais divergent, comme « OK » le garantit déjà (adr-070). Écartés : un webhook (refusé par adr-023), une fusion du distant dans un clone qui a du travail local (risque de conflit hors d'une conversation), une relecture à chaque lecture de page (coût et délai sur chaque appel), l'avance de la seule référence (`update-ref`, la copie de travail lue par les scripts resterait en arrière).

## Depuis

2026-10-22

## Décidé par

Architect (agf-architecture, séance du product owner d'agf-studio), avec le product owner d'agf-studio
