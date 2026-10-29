---
id: adr-048
type: adr
title: "Seul le back end fait les commits, pousse et fusionne ; la fusion se fait dans le clone de l'espace puis est poussée"
status: superseded
template_version: 1
kind: decision
supersedes: adr-044
---

# adr-048 · Seul le back end fait les commits, pousse et fusionne ; la fusion se fait dans le clone de l'espace puis est poussée

## Porte sur

cap-super-agent, cap-administration, cap-consultation

## Empêche

Deux auteurs de commits (l'agent par agf-git et le back end), un commit sans l'identité de l'utilisateur, ou une page qui montre l'ancien artefact juste après « OK ».

## Règle

L'agent écrit des fichiers dans son worktree et ne fait ni commit ni push : agf-git est désactivé dans la configuration d'agf-method de l'espace ; à la fin de chaque tour de l'agent, SpaceRepositoryGitPort fait le commit, avec l'utilisateur comme auteur, et pousse la branche agf-studio/conv-<id> dans GitLab avec le jeton du vault ; au clic sur « OK », le back end fusionne la branche dans la branche principale du clone de l'espace, une fusion à la fois par espace, pousse la branche principale, puis supprime la branche de la conversation ; une branche abandonnée est supprimée à la fin de sa rétention (jrn-013#q1) ; l'API lit la branche principale du clone, avec un cache dont la clé est le commit de cette branche ; la vue d'une conversation lit son worktree ; les repositories de code ne sont jamais écrits ; le volume n'est qu'un cache, recréé depuis GitLab. Le rôle et la portée du jeton qui pousse sur la branche principale protégée restent à fixer avec l'équipe GitLab (architecture#q27).

## Pourquoi

Revue de l'architecture du 2026-10-20 (lecture critique : deux auteurs de commits, lecture après fusion ambiguë) ; décisions du product owner d'agf-studio [déclaré] : prd#d30, cap-super-agent#d4. Fusionner dans une branche protégée demande le rôle Maintainer ou une autorisation nommée, et les jetons de projet expirent obligatoirement [document] (docs.gitlab.com, project access tokens). Remplace adr-044, qui ne disait ni qui fait les commits ni où se fait la fusion.

## Depuis

2026-10-20

## Décidé par

Architect, avec le product owner d'agf-studio
