---
id: adr-065
type: adr
title: "Deux profils d'un même back end : le profil local peut activer la connexion par jeton, les jetons GitLab et le push du vault"
status: superseded
template_version: 1
kind: decision
supersedes: adr-053
---

# adr-065 · Deux profils d'un même back end : le profil local peut activer la connexion par jeton, les jetons GitLab et le push du vault

## Porte sur

all

## Empêche

Un adapter d'identité désactivé en profil local pendant qu'une autre unité sert la route `session` ; deux sources pour l'existence d'un espace ; un service de conversation qui pousse le vault pendant qu'un autre fusionne sans push, ou qui pousse sans relire la branche distante.

## Règle

Le même back end (adr-043) tourne sous deux profils ; les ports sont les mêmes, seuls les réglages des adapters d'identité et d'espace git changent. Dans les deux réglages du profil local : écoute sur 127.0.0.1 seulement, MongoDB en conteneur ; le back end refuse de démarrer sans la clé de chiffrement d'adr-052 et sans la clé du pseudonyme d'adr-050 ; le jeton Copilot passe au conteneur de session par son entrée standard, selon adr-064 ; avant chaque commit d'une conversation, le diff est contrôlé contre le jeton de la session et les motifs de secrets d'adr-051, et un diff qui en contient un est refusé, le refus dit dans la conversation.

**Profil local, connexion éteinte** (réglage par défaut, celui de `ftr-002`, `ftr-003` et `ftr-005`) : aucune connexion, un seul espace déclaré dans la configuration du poste avec le chemin de son clone, aucun jeton GitLab, l'identité des commits lue dans la configuration git du poste, la fusion faite dans ce clone sans push ; le jeton Copilot vient de la variable d'environnement `COPILOT_GITHUB_TOKEN` du back end, jamais d'un montage du dossier de configuration de `gh` ; le pseudonyme d'adr-050 se calcule sur l'adresse de la configuration git du poste ; les routes `session`, `spaces` et `space-gitlab-tokens` répondent 404 `login-disabled`.

**Profil local, connexion allumée** par la configuration du poste :
- L'identité vient du jeton GitHub collé (adr-064), qui est aussi le jeton Copilot du conteneur de session de cet utilisateur (adr-046).
- La configuration du poste fait foi pour l'existence des espaces, le chemin de leur clone et leurs logins autorisés ; un clone et un vault n'appartiennent qu'à un seul trigramme, ce que le démarrage contrôle, et l'accès aux routes `vaults` se résout par ce trigramme ; la configuration est relue à chaque contrôle d'accès, et chaque relecture crée ou met à jour un document espace MongoDB par trigramme configuré (adr-038) ; seul ce document porte les jetons GitLab chiffrés selon adr-052 ; le document d'un trigramme retiré de la configuration est gardé, fermé à tous, jusqu'à sa suppression à la main `[hypothèse]`.
- Les commits ont pour auteur le nom du compte GitHub, ou son login à défaut, avec l'adresse `<id>+<login>@users.noreply.github.com`.
- Au « OK », le back end relit la branche principale distante, fusionne selon adr-049, pousse la branche principale avec le jeton du vault, et ne déclare la fusion faite qu'après le push ; une relecture impossible ne fusionne rien ; un push refusé annule la fusion dans le clone ; un push sans réponse dans le délai relit la branche distante avant de décider ; chaque issue est dite dans la conversation. La branche de conversation n'est pas poussée `[hypothèse]`. « OK » est refusé quand l'espace n'a pas de jeton du vault utilisable (absent, expiré ou indéchiffrable), pour ne jamais faire diverger la branche principale du clone.

**Profil partagé** : adr-041 (connexion et habilitation), adr-048, adr-052 et les espaces de MongoDB (adr-038).

## Pourquoi

Le product owner veut sur le poste tout le branchement d'un espace sauf le SSO [déclaré] (`prd#d41`, 2026-10-22), avec le jeton collé comme jeton Copilot et le push du vault par le jeton du vault [déclaré] (product owner d'agf-studio, 2026-10-22). Garder la connexion comme un réglage, éteint par défaut, laisse `ftr-002` inchangée : ses stories décrivent la connexion éteinte, et `ftr-007` livre la connexion allumée après elle. Relire la branche distante avant de fusionner tient compte de plusieurs postes qui poussent le même vault. Alternative écartée : un troisième profil « démo », qui doublerait les réglages pour un seul cas. Remplace adr-053, dont le profil local sans connexion devient le réglage par défaut.

## Depuis

2026-10-22

## Décidé par

Architect, avec le product owner d'agf-studio
