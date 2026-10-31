---
id: adr-067
type: adr
title: "Chaque session d'agent tourne dans son propre conteneur, avec le jeton GitHub et le token Neurones de son seul utilisateur et le seul worktree de sa conversation"
status: superseded
template_version: 1
kind: decision
supersedes: adr-046
---

# adr-067 · Chaque session d'agent tourne dans son propre conteneur, avec le jeton GitHub et le token Neurones de son seul utilisateur et le seul worktree de sa conversation

## Porte sur

cap-super-agent, req-062, req-063, req-066, profil local connexion allumée (adr-065)

## Empêche

Le shell d'un agent qui lit le jeton GitHub ou le token Neurones d'un autre utilisateur, la clé de chiffrement du back end ou les fichiers d'une autre conversation, ou qui écrit dans un clone du code ; deux unités qui passent le token Neurones au conteneur par deux canaux différents.

## Règle

Le back end pilote, par le Copilot SDK Java, un Copilot CLI lancé dans un conteneur dédié à chaque conversation ; ce conteneur ne monte que le worktree de la conversation, en écriture, et, en lecture seule, les clones `code/<repository>/` des repositories liés de l'espace, pour que l'agent lise le code (adr-072) ; jamais le clone du vault ni un autre worktree ; il ne reçoit que deux secrets, tous deux de l'utilisateur de la conversation : son jeton GitHub, et son token Neurones quand il en a un (adr-066) ; il ne reçoit ni la clé de chiffrement, ni un jeton GitLab, ni l'accès à MongoDB, ni le secret d'un autre utilisateur ; il est détruit à la fin de la conversation ou à l'expiration de sa rétention. Le confinement ne repose jamais sur les règles de permission du SDK seules, qui ne bornent pas un shell.

Les deux secrets passent par le même canal : écrits sur l'entrée standard du conteneur à son lancement, l'entrypoint les exporte dans le seul environnement du processus du CLI, en `COPILOT_GITHUB_TOKEN` et en `NEURONE_AT`, jamais dans la configuration du conteneur, qui s'écrit sur le disque du poste (adr-064). Connexion éteinte (adr-065), aucun token Neurones n'est passé.

Les clones de code montés ne contiennent aucun jeton : le jeton du code n'est jamais écrit dans un clone (adr-072).

## Pourquoi

Revue de l'architecture du 2026-10-20 : tous les Copilot CLI d'un même pod partagent l'utilisateur système, et le SDK n'offre aucun bac à sable par dossier, seulement des points d'accroche par appel d'outil [document] (docs.github.com, Copilot SDK, hooks) ; principe du moindre privilège [document] (ck:7-securite#7-1-architecture-reseau/principe-du-moindre-privilege@49c6674). Le product owner veut que le super agent lise les pages Neurones liées avec le token de chaque membre [déclaré] (product owner d'agf-studio, 2026-10-22, `ftr-009`) ; le lecteur d'agf-method lit ce token dans `NEURONE_AT` [observé] (`agf-method/scripts/fetch_confluence.py`). Alternative écartée : un appel de Neurones par le back end pour le compte de l'agent, qui demanderait un outil propre à agf-studio à côté du lecteur d'agf-method. Le product owner veut que l'agent lise le code des repositories liés, sans pouvoir l'écrire [déclaré] (product owner d'agf-studio, 2026-10-22, `adr-072`) : un montage en lecture seule le borne sans dépendre des permissions du SDK. Remplace adr-046, dont le conteneur ne recevait que le jeton GitHub et ne montait que le worktree ; le reste de sa règle est repris sans changement.

## Depuis

2026-10-22

## Décidé par

Architect, avec le product owner d'agf-studio
