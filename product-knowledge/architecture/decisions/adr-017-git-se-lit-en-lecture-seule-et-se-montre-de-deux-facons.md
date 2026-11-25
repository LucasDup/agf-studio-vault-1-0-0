---
id: adr-017
type: adr
title: "Git se lit en lecture seule et se montre de deux façons : l'historique d'un artefact en diff mot à mot, la relecture d'une conversation par le patch git original et son manifeste, rendus par le cœur de diff2html"
status: accepted
template_version: 1
kind: decision
supersedes: null
accepted_on: 2026-11-01
decided_by: "Coordinateur, par délégation du product owner d'agf-studio (historique) ; Architect, choix courants délégués par le product owner (relecture)"
review_before: null
---

# adr-017 · Git se lit en lecture seule et se montre de deux façons : l'historique d'un artefact en diff mot à mot, la relecture d'une conversation par le patch git original et son manifeste, rendus par le cœur de diff2html

## Porte sur

cap-historique, ftr-011, req-024, req-025, req-084, req-085, sc-014, agf-studio-back, agf-studio-front

## Empêche

Un historique tiré d'instantanés du produit ou de l'API d'un fournisseur, un auteur pseudonymisé ou remplacé par un rôle ; un rendu HTML pris pour preuve de complétude, un renommage masqué, du HTML écrit hors des protections Angular ; un patch de relecture reconstruit depuis l'historique.

## Règle

Le back end lit git avec JGit, sans jamais écrire. Un vault hors git n'a aucun historique ; l'artefact reste lisible.

**Historique d'un artefact.** Le back end lit les commits qui touchent son fichier en suivant les renommages (le nom de fichier porte le slug), et son contenu à deux commits, puis envoie au front le diff mot à mot du texte markdown. Il montre l'auteur et la date tels que git les enregistre, sans pseudonyme ni rôle de remplacement : auteur et committer d'un commit de conversation sont l'utilisateur qui a demandé (adr-024 ; profil local dès que l'auxiliaire git y est livré).

**Relecture d'une conversation.** Le patch git original et le manifeste du back end, avec son indicateur de complétude, font autorité ; aucun patch n'est reconstruit depuis les segments de l'historique.
- Le rendu emploie le cœur de diff2html (`parse` et `html`), jamais `Diff2HtmlUI` ni une écriture directe dans le DOM ; il est en lignes (diff unifié) et le paquet ne dessine pas la liste des fichiers. Le HTML passe par la sanitisation d'Angular (`innerHTML`), jamais par `bypassSecurityTrustHtml`.
- Liste des fichiers, libellés (création, suppression, renommage, binaire), portée, SHA, clavier, focus et états sont des contrôles Angular natifs et accessibles, indépendants des identifiants, attributs et SVG que le sanitiseur supprime.
- Un échec de `parse` ou une divergence entre manifeste et fichiers rendus affiche l'erreur et interdit « OK ». Un binaire ou un renommage pur a un état explicite, même sans ligne.
- Le patch original reste consultable en texte échappé et téléchargeable : le rendu perd « No newline at end of file » et normalise CRLF, il ne remplace jamais cette preuve.
- Choisir un ancien commit ouvre sa seule comparaison parent–commit. Préparer « OK » ouvre le cumul frais, affiche sa portée entière et lie le bouton à sa révision. Erreur, chargement, résultat incomplet ou finalisation en cours désactivent « OK ».
- Preuves avant livraison : clavier, lecteur d'écran, contenu hostile, frontmatter, renommage pur, binaire, fin de ligne.

## Pourquoi

[déclaré] (product owner d'agf-studio, 2026-10-21, architecture#q15) : l'auteur s'affiche tel que git l'enregistre, car les commits d'un espace portent l'identité de l'utilisateur qui a demandé (prd#d30). [observé] JGit et son adapter de lecture sont dans le code ; le suivi des renommages n'est pas vérifié. Deux représentations pour deux besoins : l'historique se lit sans syntaxe de diff (req-025), la relecture avant approbation doit être exacte.
[document] Les essais du 2026-10-29 sur le paquet publié (hunk tronqué accepté, texte invalide rendu vide, binaire et renommage pur sans ligne, fin de ligne perdue) fondent le manifeste et le patch original comme autorité. Réutiliser le cœur évite un parseur propre au produit ; les contrôles natifs compensent la sanitisation sans l'affaiblir.
