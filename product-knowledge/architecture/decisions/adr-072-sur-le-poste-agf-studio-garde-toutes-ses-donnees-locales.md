---
id: adr-072
type: adr
title: "Sur le poste, agf-studio garde toutes ses données locales dans un seul dossier hors de tout repository, et clone le vault depuis son remote"
status: proposed
template_version: 1
kind: decision
supersedes: adr-070
---

# adr-072 · Sur le poste, agf-studio garde toutes ses données locales dans un seul dossier hors de tout repository, et clone le vault depuis son remote

## Porte sur

all

## Empêche

Une unité qui travaille dans la copie de travail VS Code de l'utilisateur pendant qu'une autre clone le vault ailleurs ; des worktrees, des clones de code ou des fichiers déposés qui finissent dans un repository ou dans le vault ; des worktrees orphelins qui s'accumulent sur le poste.

## Règle

Reprend adr-070 en entier, sauf ce qui suit, qui remplace « un seul espace déclaré dans la configuration du poste avec le chemin de son clone » et, dans la règle d'adr-065 qu'adr-070 reprend, « le chemin de leur clone ».

- **Dossier des données.** Sur le poste, agf-studio garde toutes ses données locales dans un seul dossier, `~/.agf-studio/` par défaut, ou celui que donne la variable d'environnement `AGF_STUDIO_DATA_DIR` du back end. Ce dossier est hors de tout repository : le back end refuse de démarrer s'il est dans la copie de travail d'un repository git, en le disant `[hypothèse]`.
- **Arborescence.** `vaults/<trigramme>/` est le clone du vault propre à agf-studio ; `worktrees/<conversation>/` les worktrees des conversations (adr-048, adr-067) ; `code/<repository>/` les clones en lecture seule des repositories de code déclarés par le vault (req-066). MongoDB garde son volume de conteneur, hors de ce dossier.
- **Clone du vault.** La configuration du poste déclare le remote du vault de l'espace, jamais le chemin d'un clone existant ; le back end clone ce remote dans `vaults/<trigramme>/` au premier démarrage, avec le jeton du vault quand il est donné, sinon avec les credentials git du poste `[hypothèse]`. Il ne lit ni n'écrit jamais la copie de travail VS Code de l'utilisateur. Un clone présent dont le remote n'est pas celui déclaré fait refuser le démarrage, en nommant l'espace `[hypothèse]`.
- **Nettoyage.** Un worktree est supprimé à la fin de sa conversation ou à l'expiration de sa rétention ; un clone de code quand son repository est délié (req-066#ac4) ; au démarrage, le back end supprime chaque worktree de `worktrees/` qui n'appartient à aucune conversation ouverte ou en rétention.
- **Fichiers déposés.** Un fichier ou une archive joint à une conversation vit dans `inbox/` du worktree de cette conversation jusqu'au « OK » (req-067) ; rien n'est écrit ailleurs dans le dossier des données.

## Pourquoi

Le product owner veut un seul dossier de données local, hors de tout repository, et un clone du vault propre à agf-studio, distinct de la copie de travail VS Code [déclaré] (product owner d'agf-studio, 2026-10-22). Un clone partagé avec VS Code mêlerait les changements non commités de l'utilisateur aux fusions du bot et à l'avance rapide d'adr-071. Écartés : le chemin d'un clone existant dans la configuration (adr-070, partage la copie de travail) ; des dossiers dispersés (worktrees à côté du vault, clones de code dans le repository de l'utilisateur), difficiles à nettoyer. Remplace adr-070, dont le profil local déclarait le chemin du clone.

## Depuis

2026-10-22

## Décidé par

Architect, avec le product owner d'agf-studio
</content>
</invoke>
