---
id: adr-073
type: adr
title: "Le back end peut déposer lui-même les fichiers joints dans inbox/ du worktree de la conversation, après ses contrôles ; les artefacts, entrées et statuts ne changent que par les skills d'agf-method"
status: accepted
template_version: 1
kind: decision
supersedes: null
---

# adr-073 · Le back end peut déposer lui-même les fichiers joints dans inbox/ du worktree de la conversation, après ses contrôles ; les artefacts, entrées et statuts ne changent que par les skills d'agf-method

## Porte sur

all ; req-067

## Empêche

Deux chemins d'écriture d'un artefact, l'un par un écran d'agf-studio, l'autre par un skill, qui feraient diverger le vault des règles de la méthode ; une unité qui fait copier un fichier joint par l'agent, une autre qui le dépose par le back end, avec des contrôles différents ; un fichier joint qui entre dans le vault sans son résumé relu.

## Règle

Reprend un ADR antérieur : le code propre d'agf-studio n'écrit jamais un fichier d'artefact, une entrée ou un statut ; toute écriture d'un artefact dans le vault vient d'un agent qui exécute un skill d'agf-method dans le worktree de sa conversation ; agf-studio orchestre (sessions, relecture, fusion) et lit le vault par les scripts d'agf-method (adr-093).

Une seule exception : le back end dépose lui-même un fichier joint à une conversation (req-067), et seulement sous `inbox/` du worktree de cette conversation (adr-087), jamais ailleurs, après ces contrôles, tous faits par le back end avant toute écriture :

- **Nom.** Le nom du fichier joint est un nom simple, sans `/`, `\`, `..`, caractère de contrôle ni point initial ; sinon le fichier est refusé.
- **Format et taille.** L'extension fait partie des formats admis et le contenu correspond à son extension ; 20 Mo au plus par fichier joint.
- **Archive ZIP.** Lue sans être extraite d'abord : une entrée qui sort de son dossier (« ../ », chemin absolu, lien symbolique), une archive chiffrée ou illisible, plus de 100 Mo décompressés ou plus de 500 fichiers refusent toute l'archive ; une entrée d'un format refusé est sautée et nommée, les autres sont décompressées dans `inbox/<nom de l'archive>/`, ou `inbox/<nom de l'archive>-2/` (puis `-3`…) quand ce dossier existe déjà.
- **Secrets.** Le texte de chaque fichier, ou le texte extrait d'un `.docx`, `.xlsx`, `.pptx` ou `.pdf`, est contrôlé contre les secrets comme le diff (adr-087) ; un secret refuse le fichier, ou toute l'archive, sans le montrer. Une image n'a pas de texte contrôlé. L'outil d'extraction reste à choisir et à vérifier `[hypothèse]`.
- **Retrait.** Avant le « OK », retirer un fichier joint supprime du worktree ce que le back end y a déposé pour lui et le résumé `<fichier>.md` écrit à côté ; rien d'autre.

Après le dépôt, le back end demande à l'agent de la conversation de lancer `agf-inbox` dans le worktree : le résumé est écrit avant le « OK », et la relecture montre ensemble le fichier et son résumé. « OK » fait le commit, contrôle le diff contre les secrets et fusionne comme pour tout autre changement (adr-084, adr-086). Le back end n'écrit ni le résumé, ni une entrée, ni un statut.

## Pourquoi

Le product owner veut joindre un fichier ou une archive à une conversation pour le déposer dans l'inbox [déclaré] (product owner d'agf-studio, 2026-10-22, `ftr-004#d25`). Un fichier joint n'est pas un artefact : le déposer ne touche pas au format du vault qu'agf-method possède (prd#d5), et le résumé reste écrit par le skill. Les contrôles d'un fichier venu de l'extérieur (zip-slip, archive piégée, secrets) doivent être déterministes et faits hors du conteneur de l'agent, qui ne doit pas manipuler une archive non contrôlée. Écartés : faire copier le fichier par l'agent (des octets binaires passés par les appels d'outils, des contrôles laissés au modèle) ; un script d'agf-method qui dépose le fichier (agf-method ne reçoit pas de fichier par HTTP) ; lancer `agf-inbox` après le « OK », sur la branche principale (le résumé entrerait sans relecture). Remplace un ADR antérieur, qui n'admettait aucune écriture du back end dans le worktree.

## Depuis

2026-10-22

## Décidé par

Architect (agf-architecture, séance du product owner d'agf-studio), avec le product owner d'agf-studio
