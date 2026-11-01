---
id: adr-060
type: adr
title: "L'historique git et le diff se lisent par JGit ; l'auteur s'affiche tel que git l'enregistre, l'identité du commit étant celle de l'utilisateur qui a demandé"
status: superseded
template_version: 1
kind: decision
supersedes: adr-019
---

# adr-060 · L'historique git et le diff se lisent par JGit ; l'auteur s'affiche tel que git l'enregistre, l'identité du commit étant celle de l'utilisateur qui a demandé

## Porte sur

cap-historique

## Empêche

Un historique tiré d'instantanés du produit ou d'un appel à l'API d'un fournisseur, qui ne dit pas ce que git enregistre, ou un nom d'auteur pseudonymisé ou remplacé par un rôle qui ne dit plus qui a demandé la modification.

## Règle

Le back end lit avec JGit, sans jamais écrire, les commits qui touchent le fichier d'un artefact en suivant les renommages (le nom de fichier porte le slug), le contenu du fichier à deux commits, et envoie au front le diff mot à mot du texte markdown ; il montre le nom de l'auteur et la date de git tels que git les enregistre, sans pseudonyme ni rôle de remplacement, puisque les commits d'un espace portent l'identité de l'utilisateur qui a demandé (adr-048) ; un vault qui n'est pas un repository git n'a aucun historique, et l'artefact reste lisible.

## Pourquoi

[déclaré] (product owner d'agf-studio, 2026-10-21) : réponse à architecture#q15, l'auteur s'affiche tel que git l'enregistre, car les commits d'un espace portent l'identité de l'utilisateur qui a demandé (prd#d30). Reprend la règle d'adr-019 (décision 3 du cadrage [déclaré], qui modifié et quand) en levant la question de l'auteur. [observé] JGit 6.10.1 est dans le code (agf-studio-back:pom.xml) et l'adapter de lecture existe (agf-studio-back:src/main/java/fr/bpifrance/agfstudio/infrastructure/out/vault/JGitArtifactHistoryAdapter.java) ; le suivi des renommages par FollowFilter reste non vérifié pour 6.10 ; le diff mot à mot est à écrire, JGit donne des lignes. Remplace adr-019.

## Depuis

2026-10-21

## Décidé par

coordinateur (délégation du product owner, 2026-10-21)
