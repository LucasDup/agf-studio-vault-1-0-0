---
id: adr-072
type: adr
title: "Sur le poste, agf-studio garde toutes ses données locales dans un seul dossier hors du vault et des repositories déclarés, et clone le vault depuis son remote"
status: superseded
template_version: 1
kind: decision
supersedes: adr-070
---

# adr-072 · Sur le poste, agf-studio garde toutes ses données locales dans un seul dossier hors du vault et des repositories déclarés, et clone le vault depuis son remote

## Porte sur

all

## Empêche

Une unité qui travaille dans la copie de travail VS Code de l'utilisateur pendant qu'une autre clone le vault ailleurs ; des worktrees ou des clones de code qui finissent dans le vault ou dans un repository déclaré ; un fichier joint écrit ailleurs que dans `inbox/` du worktree de sa conversation avant le « OK » (adr-073) ; des worktrees orphelins qui s'accumulent sur le poste, ou un worktree supprimé avec des commits que rien d'autre ne garde ; deux sources de ce qui est lié ; une unité qui répond 404 sur toute route sous `/api/v1/spaces` connexion éteinte pendant qu'une autre y sert l'espace déclaré.

## Règle

Reprend adr-070 en entier, sauf ce qui suit, qui remplace « un seul espace déclaré dans la configuration du poste avec le chemin de son clone », toute la puce « Guide » (sa phrase sur l'étape des connexions et celle des routes), et, dans « « OK » », « sans variable du jeton du vault, « OK » fusionne dans le clone sans push ».

**Entrée en vigueur.** Cette règle s'applique avec `ftr-004`, qui porte ses stories (le clone depuis le remote, `AGF_STUDIO_DATA_DIR`, le nettoyage) et la mise à jour de `req-028` ; jusqu'à la livraison de `ftr-004`, le chemin déclaré du clone d'adr-070 vaut, et `ftr-005` se construit comme elle a été remise (`ftr-004#d26`).

- **Dossier des données.** Sur le poste, agf-studio garde toutes ses données locales dans un seul dossier, `~/.agf-studio/` par défaut, ou celui que donne la variable d'environnement `AGF_STUDIO_DATA_DIR` du back end. Le back end refuse de démarrer, en le disant, seulement quand ce dossier est dans la copie de travail d'un repository git dont le remote est celui du vault ou celui d'un repository de code que le vault déclare ; un autre repository parent, par exemple un repository de dotfiles du dossier personnel, ne bloque pas.
- **Arborescence.** `vaults/<trigramme>/` est le clone du vault propre à agf-studio ; `worktrees/<conversation>/` les worktrees des conversations (adr-048, adr-067) ; `code/<repository>/` les clones en lecture seule des repositories de code liés (req-066). MongoDB garde son volume de conteneur, hors de ce dossier.
- **Clone du vault et credentials.** La configuration du poste déclare le remote du vault de l'espace, jamais le chemin d'un clone existant ; le back end clone ce remote dans `vaults/<trigramme>/`. Il clone, relit (adr-071) et pousse avec le jeton du vault quand il est donné ; connexion éteinte sans jeton du vault, avec les credentials git du poste (clé SSH ou credential helper de la configuration git du poste), que git lit lui-même et qu'agf-studio ne copie, ne stocke ni ne passe jamais à un conteneur de session. Le jeton du vault n'est nécessaire que quand ces credentials manquent. Il ne lit ni n'écrit jamais la copie de travail VS Code de l'utilisateur. Un clone présent dont le remote n'est pas celui déclaré fait refuser le démarrage, en nommant l'espace.
- **Premier clone qui échoue.** Un remote injoignable, aucun credential qui l'ouvre, ou, connexion allumée, un jeton du vault saisi seulement après le démarrage n'empêchent jamais le démarrage : le back end réessaie le clone à chaque relecture (adr-071) et dès qu'un jeton du vault est saisi, et la route `vaults` le dit : `503` `vault-cloning` avec `Retry-After` tant qu'un clone est en cours ou que le remote ne répond pas, `404` `vault-not-cloned` quand aucun credential n'ouvre le remote, en disant lequel donner, `422` (`req-028#ac4`) quand le remote cloné n'est pas un vault.
- **« OK ».** Connexion éteinte sans jeton du vault, « OK » relit, fusionne et pousse avec les credentials git du poste quand ils ont ouvert le remote à la dernière relecture ; un push qu'ils se voient refuser refuse « OK », comme un jeton du vault inutilisable (adr-070) ; sans aucun credential qui ouvre le remote, « OK » fusionne dans le clone sans push et le dit.
- **Étape des connexions.** Connexion éteinte, l'étape est faite quand le jeton GitHub et le jeton du code sont donnés et acceptés et que le remote du vault s'ouvre, avec le jeton du vault ou avec les credentials git du poste (req-046#ac8, req-046#ac11) ; le back end revérifie les jetons de l'environnement à une lecture du guide quand la dernière vérification date de plus de 15 minutes `[hypothèse]`, et un jeton refusé rend l'étape à faire sans arrêter le back end (req-046#ac5).
- **Espace connexion éteinte.** L'espace déclaré se désigne dans l'API par le trigramme que donne la configuration du poste (adr-069) ; au démarrage, le back end crée son document espace dans MongoDB depuis cette configuration s'il manque (adr-068), et le saut du guide y est rangé. Les routes `space-setup`, `space-progress`, `space-code-repositories`, `conversation-attachments`, `conversations` et celles des vaults servent cet espace ; seules `session`, la liste `GET /api/v1/spaces` et `space-gitlab-tokens` (lecture et saisie des jetons) répondent `404` `login-disabled`.
- **Repositories liés.** La liste des repositories liés de l'agrégat espace fait foi (adr-069) ; le clone `code/<repository>/` n'en est que la matérialisation. « Lier » ajoute le repository à la liste puis le clone ; « délier » l'en retire puis supprime le clone (req-066#ac4). Au démarrage et à chaque relecture, le back end réconcilie : un repository de la liste sans clone complet est recloné, un clone partiel supprimé d'abord (req-066#ac10) ; un clone absent de la liste, ou d'un repository que le vault ne déclare plus, est supprimé, et le repository retiré de la liste (req-066#ac12). Un repository est montré lié quand il est dans la liste et que son clone est complet.
- **Clones du code dans le conteneur de session.** Les clones `code/<repository>/` des repositories liés sont montés en lecture seule dans le conteneur de session de chaque conversation de l'espace, pour que l'agent lise le code ; jamais `vaults/` ni un autre worktree. Cette règle étend les montages d'adr-067, encore proposed, qui le dit dans sa règle. Aucun jeton n'est écrit dans un clone : ni dans l'adresse du remote, ni dans `.git/config`, ni dans un fichier du clone ; le back end passe le jeton du code ou du vault à git au seul moment de l'appel, par un credential helper en mémoire ou `-c http.extraHeader`, et contrôle après chaque clone que `.git/config` ne contient aucun jeton.
- **Nettoyage.** Un worktree est supprimé à la fin de sa conversation ou à l'expiration de sa rétention ; un clone de code quand son repository est délié (req-066#ac4). Au démarrage, le back end supprime chaque worktree de `worktrees/` qui n'appartient à aucune conversation ouverte ou en rétention, sauf un worktree dont la branche a des commits absents de la branche principale et du remote : celui-là est gardé jusqu'à la fin de la rétention comptée depuis son dernier commit, et journalisé.
- **Fichiers joints.** Un fichier ou une archive joint à une conversation est déposé par le back end dans `inbox/` du worktree de cette conversation (adr-073) et n'entre dans le vault que par « OK » (req-067) ; rien n'est écrit ailleurs dans le dossier des données.

## Pourquoi

Le product owner veut un seul dossier de données local, hors de tout repository, et un clone du vault propre à agf-studio, distinct de la copie de travail VS Code [déclaré] (product owner d'agf-studio, 2026-10-22). Il veut aussi, connexion éteinte sans jeton du vault, qu'agf-studio relise et pousse son clone avec les credentials git du poste, le jeton du vault n'étant nécessaire que quand ils manquent, et que cette règle vienne avec `ftr-004`, pas avec `ftr-005` [déclaré] (product owner d'agf-studio, 2026-10-22). Un clone partagé avec VS Code mêlerait les changements non commités de l'utilisateur aux fusions du bot et à l'avance rapide d'adr-071. Ne refuser que le vault et les repositories déclarés évite de bloquer un dossier personnel versionné. Un premier clone qui échoue se réessaie au lieu de bloquer le démarrage, pour que l'utilisateur puisse saisir son jeton ou rétablir le réseau sans relancer. Une seule source de ce qui est lié évite qu'un clone présent et une liste vide se contredisent. Écartés : le chemin d'un clone existant dans la configuration (adr-070, partage la copie de travail) ; des dossiers dispersés, difficiles à nettoyer ; un refus de démarrer dans tout repository git (bloque les dotfiles) ; supprimer au démarrage tout worktree orphelin (perd des commits non poussés). Remplace adr-070, dont le profil local déclarait le chemin du clone.

## Depuis

2026-10-22

## Décidé par

Architect (agf-architecture, séance du product owner d'agf-studio), avec le product owner d'agf-studio
