---
id: adr-080
type: adr
title: "Le diff source utilise le cœur diff2html avec le patch original et des contrôles natifs"
status: superseded
template_version: 1
kind: decision
supersedes: null
---

# adr-080 · Le diff source utilise le cœur diff2html avec le patch original et des contrôles natifs

## Porte sur

ftr-011, req-084, req-085, sc-014, agf-studio-front

## Empêche

Un rendu HTML pris pour preuve de complétude, un renommage masqué, ou une bibliothèque écrivant directement du HTML hors des protections Angular.

## Règle

Le visualiseur emploie le cœur diff2html 3.4.56 (MIT), fonctions parse et html ; pas Diff2HtmlUI ni écriture DOM directe. Options : outputFormat line-by-line, drawFileList false, matching none, renderNothingWhenEmpty false. Le HTML passe par la sanitisation Angular normale via innerHTML, jamais bypassSecurityTrustHtml. La feuille de style du paquet est globale. La liste des fichiers, libellés de création/suppression/renommage/binaire, portée, SHA, commandes clavier, focus et états sont des contrôles Angular natifs accessibles ; ils ne dépendent pas des IDs, attributs ou SVG supprimés par le sanitiseur.

Le manifeste et complete fournis par le backend sont l'autorité. Un échec de parse ou une divergence entre manifeste et fichiers rendus affiche l'erreur et interdit OK ; parse peut accepter un hunk tronqué ou rendre une liste vide sur du texte invalide. Un fichier binaire ou un renommage pur a un état explicite, même sans lignes. Le patch source original reste consultable en texte échappé et téléchargeable ; le rendu de la bibliothèque perd notamment les marqueurs « No newline at end of file » et normalise CRLF. Il ne remplace donc jamais cette preuve. Aucun patch n'est reconstruit depuis les segments de l'historique ; sc-006 reste inchangé.

La sélection d'un ancien commit ouvre sa seule comparaison parent–commit. Préparer OK ouvre le cumul frais, affiche sa portée entière et lie le bouton à sa révision. Erreur, chargement, résultat incomplet ou finalisation en cours désactivent OK. Les preuves avant livraison incluent clavier et lecteur d'écran, sanitisation de contenu hostile, frontmatter, renommage pur, binaire et marqueur de fin de ligne.

## Pourquoi

Le rapport source 18 du 2026-10-29 a inspecté et exécuté le paquet publié 3.4.56, sans installation dans le produit ; ses essais établissent les limites ci-dessus. Source officielle : https://github.com/rtfpessoa/diff2html ; tarball https://registry.npmjs.org/diff2html/-/diff2html-3.4.56.tgz ; intégrité sha512-u9gfn+BlbHcyO7vItCIC4z49LJDUt31tODzOfAuJ5R1E7IdlRL6KjugcB9zOpejD+XiR+dDZbsnHSQ3g6A/u8A==. Réutiliser le cœur évite un parseur de diff propre au produit ; les contrôles natifs compensent la sanitisation sans l'affaiblir. Cette proposition précède toute installation.

## Depuis

2026-10-29

## Décidé par

Architecte, choix courants délégués par le product owner
