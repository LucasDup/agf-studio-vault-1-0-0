---
id: adr-022
type: adr
title: "Chaque espace est étanche : le serveur en porte plusieurs, dix au démarrage, et l'accès d'un utilisateur suit ses droits"
status: accepted
template_version: 1
kind: decision
supersedes: null
accepted_on: 2026-11-01
decided_by: "Product owner d'agf-studio (`architecture#d92`) ; Architect"
review_before: null
---

# adr-022 · Chaque espace est étanche : le serveur en porte plusieurs, dix au démarrage, et l'accès d'un utilisateur suit ses droits

## Porte sur

all

## Empêche

Un agent, une opération ou un membre d'un trigramme qui atteint le vault, le code, les jetons, les verrous ou les conversations d'un autre trigramme ; un espace qui épuise les ressources du back end au détriment des autres ; un jeton GitLab rattaché à un utilisateur au lieu de l'espace ; deux unités qui rangent les clones d'un espace à des chemins différents.

## Règle

**Un espace est un domaine étanche**, désigné par son trigramme. Le serveur (profil partagé) en porte plusieurs, dix au démarrage `[déclaré]` (product owner d'agf-studio, `architecture#d92`). Le profil local garde les espaces que déclare la configuration du poste (adr-005, adr-025) : `architecture#d92` ne le change pas.

**Pods de session.** Un pod de session appartient à une conversation, donc à un seul espace : il ne monte que ses propres volumes, aucun volume n'est partagé entre espaces ni entre le back end et une session, et seul son conteneur git auxiliaire reçoit les jetons GitLab de cet espace (adr-024).

**Clones.** Les clones de tous les espaces sont sur le volume du back end, que seul le back end lit et écrit, sous la racine de ses clones (le dossier des données sur le poste, adr-025). Chemins : `vaults/<trigramme>/` pour le clone de lecture du vault, `code/<trigramme>/<repository>/` pour chaque repository de code lié (adr-023). Aucun clone n'est lu, avancé ni supprimé par une opération d'un autre espace. Sur le profil partagé, ce volume est un volume EBS, attaché à un seul nœud et à une seule zone de disponibilité ; plusieurs exemplaires du back end demanderaient un volume partagé (EFS).

**Jetons GitLab.** Chaque espace a deux jetons, un en lecture pour ses repositories de code, un en lecture et écriture pour son vault. Ils appartiennent à l'espace, jamais à un utilisateur. Sur le profil partagé, ils sont chiffrés (adr-019) dans l'agrégat espace (adr-018) ; sur le poste, connexion éteinte, ils viennent des variables d'environnement du back end (adr-025). Un jeton ne sert que pour les clones et les appels de son espace.

**Verrous.** Le verrou d'espace et le verrou de conversation d'adr-024, le verrou du clone de lecture du vault et celui de chaque clone de code (adr-023) sont propres à l'espace : l'opération d'un espace n'attend jamais le verrou d'un autre.

**Ressources du back end.** `AgfMethodProcessLimiter` reste une seule instance par processus serveur, commune à tous les espaces (adr-015). `architecture#d92` veut que chaque espace ait sa part des ressources du back end : le mécanisme de cette part et les valeurs des plafonds d'adr-015, mesurés avec un seul vault, sont à définir et à mesurer de nouveau avec dix espaces `[hypothèse]` ; jusqu'à cette mesure, les plafonds d'adr-015 ne changent pas.

**Données.** Une conversation, le verrou d'espace et l'espace lui-même sont désignés par le trigramme dans MongoDB (adr-018). Une route d'espace vérifie le trigramme contre MongoDB (pendant la phase locale d'adr-009, contre la liaison `agf-studio.local-spaces` de la configuration) et contre les espaces accessibles à l'utilisateur, et refuse tout autre (`req-042#ac2`). Le document du membre reste unique, clé par son identifiant GitHub, et vaut pour tous ses espaces ; il ne porte pas la liste de ses espaces (adr-018).

**Accès.** Un utilisateur peut appartenir à plusieurs espaces ; son accès à chacun est un droit, avec deux rôles, utilisateur et viewer, dont seul l'utilisateur lie (`prd#d51`). À la connexion, IdentityPort lit ses droits pour savoir quels espaces lui sont accessibles : sur le serveur par GitHub OAuth et le SSO de l'entreprise (adr-003), sur le poste connexion allumée par la liste de logins de la configuration (adr-005). Un droit retiré prend effet à la requête suivante (`req-042#ac5`) ; d'où l'habilitation se lit sur le serveur, et combien de temps la liste lue à la connexion vaut, restent ouverts (`architecture#q38`).

**Jeton Copilot.** Le jeton GitHub Copilot est celui de l'utilisateur, jamais d'un espace : lu à la connexion, il reste dans la mémoire du back end le temps de la session, n'est jamais écrit en base, dans un fichier ni dans un journal, et n'est remis qu'aux conteneurs du CLI des pods que cette session lance (adr-003, adr-005, adr-024) ; sur le poste, connexion éteinte, il vient de la variable d'environnement du back end (adr-025). Les crédits d'une session sont ceux de son utilisateur.

## Pourquoi

Le product owner veut un espace étanche : « un espace doit être étanche donc il faut `code/<trigramme>/<repository>/` », « 10 espaces pour commencer », un utilisateur dans plusieurs espaces par ses droits, des jetons GitLab liés à l'espace et non à l'utilisateur `[déclaré]` (product owner d'agf-studio, 2026-11-01, `architecture#d92`). Cette décision lève la limite d'un seul trigramme au MVP de l'ADR qu'elle remplace.

La séparation tient aux conteneurs de session, non à un confinement par dossier que le Copilot SDK ne fournit pas ; un volume EBS se limite à un nœud et à une zone, pas à un pod `[document]` (documentation AWS EBS, mode ReadWriteOnce) ; principe du moindre privilège `[document]` (`ck:7-securite#7-1-architecture-reseau/principe-du-moindre-privilege@49c6674`). Écartés : un jeton GitLab par utilisateur (délégation reportée, `architecture#q25`) ; des clones de code communs à tous les espaces, où un « délier » ou un jeton toucherait un autre espace.
