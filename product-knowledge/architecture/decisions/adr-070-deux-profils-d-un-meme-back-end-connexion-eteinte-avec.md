---
id: adr-070
type: adr
title: "Deux profils d'un même back end : connexion éteinte avec des jetons donnés par la configuration du poste"
status: superseded
template_version: 1
kind: decision
supersedes: adr-065
---

# adr-070 · Deux profils d'un même back end : connexion éteinte avec des jetons donnés par la configuration du poste

## Porte sur

all

## Empêche

Deux lectures du profil local connexion éteinte : une unité qui fusionne sans push parce qu'il n'y a pas de connexion, une autre qui pousse avec un jeton du vault donné par la configuration ; une unité qui lit les jetons du poste dans un fichier du vault, une autre dans l'environnement.

## Règle

Reprend adr-065 en entier, sauf le réglage connexion éteinte, qui devient :

**Profil local, connexion éteinte** (réglage par défaut) : aucune connexion ni écran de connexion, un seul espace déclaré dans la configuration du poste avec le chemin de son clone.

- **Jetons.** Le jeton GitHub vient de la variable d'environnement `COPILOT_GITHUB_TOKEN` du back end, le jeton du vault de `AGF_STUDIO_GITLAB_VAULT_TOKEN`, le jeton du code de `AGF_STUDIO_GITLAB_CODE_TOKEN` ; jamais d'un fichier du vault ni de la configuration commitée ; aucun n'est saisi, stocké en base, renvoyé par l'API ni journalisé (req-032). Un seul port fournit les jetons GitLab, `GitLabTokenPort`, avec deux adapters : l'environnement connexion éteinte, le document espace de MongoDB déchiffré par SecretCipherPort connexion allumée (adr-052) ; aucune autre unité ne lit les jetons.
- **Démarrage.** Le back end vérifie auprès de GitLab chaque jeton GitLab donné (droit d'écriture du jeton du vault sur le repository du vault, portées de lecture seule du jeton du code, req-043) et refuse de démarrer si un jeton donné est refusé, en nommant la variable ; une variable absente ne bloque pas le démarrage. Le droit de pousser sur une branche principale protégée n'est pas vérifiable sans pousser `[hypothèse]` (architecture#q27).
- **« OK ».** Avec un jeton du vault donné, « OK » relit la branche principale distante, fusionne et pousse, exactement comme connexion allumée ; un jeton du vault donné mais devenu inutilisable (expiré, révoqué, refusé au push) refuse « OK », comme connexion allumée, pour ne jamais faire diverger le clone ; sans variable du jeton du vault, « OK » fusionne dans le clone sans push et le dit.
- **Copilot.** Le jeton GitHub est le jeton Copilot du conteneur de session, passé par son entrée standard (adr-064).
- **Guide.** L'étape « connexions » du guide (req-046#ac8) est faite quand les trois variables sont données et que leurs jetons sont acceptés ; il n'y a pas d'écran des jetons connexion éteinte : les routes `session`, `spaces` et `space-gitlab-tokens` répondent 404 `login-disabled`.
- **Identité.** L'identité des commits et le pseudonyme d'adr-050 se lisent dans la configuration git du poste.

Le reste d'adr-065 vaut tel quel : écoute sur 127.0.0.1, MongoDB en conteneur, clés de chiffrement et du pseudonyme exigées au démarrage, contrôle des secrets du diff avant chaque commit (contre tous les jetons du poste), réglage connexion allumée, profil partagé.

## Pourquoi

Le product owner veut, connexion éteinte, donner lui-même le jeton GitHub et les deux jetons GitLab pour contourner la connexion tout en gardant toutes les fonctionnalités [déclaré] (`prd#d44`, product owner d'agf-studio, 2026-10-22). Lire les jetons dans l'environnement garde la règle de la factory : les secrets passent par leur nom, jamais par un fichier commité. Remplace adr-065, dont le réglage connexion éteinte n'avait ni jeton GitLab ni push.

## Depuis

2026-10-22

## Décidé par

Architect, avec le product owner d'agf-studio
