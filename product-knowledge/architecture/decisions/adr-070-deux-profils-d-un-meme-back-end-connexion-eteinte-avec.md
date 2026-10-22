---
id: adr-070
type: adr
title: "Deux profils d'un même back end : connexion éteinte avec des jetons donnés par la configuration du poste"
status: proposed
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

**Profil local, connexion éteinte** (réglage par défaut) : aucune connexion ni écran de connexion, un seul espace déclaré dans la configuration du poste avec le chemin de son clone. Le jeton GitHub vient de la variable d'environnement `COPILOT_GITHUB_TOKEN` du back end ; le jeton du vault et le jeton du code viennent de deux variables d'environnement nommées du back end `[hypothèse]` pour les noms, jamais d'un fichier du vault ni de la configuration commitée ; aucun n'est saisi, stocké en base, renvoyé par l'API ni journalisé (req-032). Ces jetons ouvrent toutes les fonctionnalités : le jeton GitHub est le jeton Copilot du conteneur de session, passé par son entrée standard (adr-064) ; avec un jeton du vault, « OK » relit la branche principale distante, fusionne et pousse, exactement comme connexion allumée ; sans jeton du vault, « OK » fusionne dans le clone sans push, comme avant. Au démarrage, le back end vérifie auprès de GitLab les deux jetons donnés (droit d'écriture du jeton du vault sur le repository du vault, portées de lecture seule du jeton du code, req-043) et refuse de démarrer si l'un est refusé, en nommant la variable. L'étape « connexions » du guide (req-046) est faite quand ces jetons sont donnés et valides. L'identité des commits et le pseudonyme d'adr-050 se lisent dans la configuration git du poste. Les routes `session`, `spaces` et `space-gitlab-tokens` répondent 404 `login-disabled` ; l'écran des jetons GitLab montre leur état et leur expiration, sans saisie.

Le reste d'adr-065 vaut tel quel : écoute sur 127.0.0.1, MongoDB en conteneur, clés de chiffrement et du pseudonyme exigées au démarrage, contrôle des secrets du diff avant chaque commit (contre tous les jetons du poste), réglage connexion allumée, profil partagé.

## Pourquoi

Le product owner veut, connexion éteinte, donner lui-même le jeton GitHub et les deux jetons GitLab pour contourner la connexion tout en gardant toutes les fonctionnalités [déclaré] (`prd#d44`, product owner d'agf-studio, 2026-10-22). Lire les jetons dans l'environnement garde la règle de la factory : les secrets passent par leur nom, jamais par un fichier commité. Remplace adr-065, dont le réglage connexion éteinte n'avait ni jeton GitLab ni push.

## Depuis

2026-10-22

## Décidé par

Architect, avec le product owner d'agf-studio
