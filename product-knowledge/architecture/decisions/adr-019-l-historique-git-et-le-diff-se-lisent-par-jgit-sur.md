---
id: adr-019
type: adr
title: "L'historique git et le diff se lisent par JGit sur un clone complet ou le dossier local, et le diff s'envoie au front mot à mot"
status: superseded
template_version: 1
kind: decision
supersedes: null
---

# adr-019 · L'historique git et le diff se lisent par JGit sur un clone complet ou le dossier local, et le diff s'envoie au front mot à mot

## Porte sur

cap-historique

## Empêche

Un historique tiré d'instantanés du produit ou d'un appel à l'API d'un fournisseur, qui ne dit pas ce que git enregistre.

## Règle

Le back end lit avec JGit, sans jamais écrire, les commits qui touchent le fichier d'un artefact en suivant les renommages (le nom de fichier porte le slug), le contenu du fichier à deux commits, et envoie au front le diff mot à mot du texte markdown ; il montre le nom de l'auteur et la date de git tels que git les enregistre ; un vault qui n'est pas un repository git n'a aucun historique, et l'artefact reste lisible.

## Pourquoi

Décision 3 du cadrage [déclaré] (qui a modifié et quand) ; proposition du coordinateur à partir du rapport d'analyse 03, sur la décision 5 du cadrage ; à confirmer par le product owner. Le clone en profondeur 1 du code hérité ne voit aucun historique [observé] (rapport 03 partie A2), donc un clone complet. Rendre l'auteur sous pseudonyme est une question ouverte (architecture#q15). JGit 6.10.0 est dans le code [observé] ; FollowFilter est documenté jusqu'à JGit 6.0 sur le web, pas pour 6.10 : non vérifié ; le diff mot à mot est à écrire, JGit donne des lignes.

## Depuis

2026-10-20

## Décidé par

exécution headless
