---
id: adr-011
type: adr
title: "Porter à vingt secondes la borne des deux lectures locales de reprise, en attendant un appel unique de la méthode"
status: accepted
template_version: 1
kind: exception
supersedes: null
accepted_on: 2026-11-01
decided_by: "product owner d'agf-studio"
review_before: 2026-12-01
---

# adr-011 · Porter à vingt secondes la borne des deux lectures locales de reprise, en attendant un appel unique de la méthode

## Porte sur

ftr-013, req-082, vault-overview, artifact ; uniquement `getVaultResumption` et `getArtifactQuestion` en profil local ; agf-studio-back (échéance absolue d'une opération de reprise).

## Empêche

Que la lecture d'accueil échoue sur un poste dont la méthode installée démarre plus lentement, alors que ses données sont lisibles, et que la borne soit relevée ailleurs que dans cette exception.

## Règle

L'échéance monotone absolue d'une opération de reprise, que fixent adr-015 (« dix secondes, admission, attente, inventaire, lectures et nettoyage compris ») et adr-008 (« jusqu'à dix secondes »), est de vingt secondes pour ces deux lectures locales. Tout le reste d'adr-015 et d'adr-008 est inchangé : quatre places de processus actifs, file de seize, huit agrégations de vaults, seize clients par agrégation, issue indisponible (503 avec Retry-After, sans résultat partiel) au-delà de la borne, aucune écriture. Les marges internes gardent leur rapport avec l'échéance (arrêt des lectures avant l'échéance, nettoyage compris). Une seule constante porte la borne dans le back end.

## Pourquoi

[mesuré] Rapport 59 : avec agf-method 0.12.0, la lecture d'accueil du vault du product owner (186 artefacts à questions) lance environ 190 appels et dure de 9,8 s à 11,3 s (rapports 59 et 62), contre 5,6 s à 5,7 s en 0.11.0, pour une borne de 10 s ; le coût est le démarrage de chaque appel (0,17 s contre 0,09 s), pas l'analyse. [mesuré] Rapport 61 : aucune commande de la méthode ne rend les questions de plusieurs artefacts en un appel, et `links overview` ne rend que les questions bloquantes, sans date. [déclaré] Le product owner choisit de relever la borne à vingt secondes (2026-11-01), mesure transitoire. Écartés : se limiter à la commande 0.11.0 (marche, mais fige le poste sur une ancienne méthode), un cache (contredit « pas de cache entre agrégations » d'adr-015) et relever le plafond de processus (touche toutes les routes). La solution de fond est un appel unique de la méthode (`entries list --all`, rapport 61) : la borne revient alors à dix secondes et cette exception est remplacée.

## Portée de l'exception

Écart à la borne de dix secondes d'adr-015 (échéance absolue) et d'adr-008 (réponse synchrone jusqu'à dix secondes), et donc un écart de plus à `ck:2-architecture#2-3-conception-d-api-rest@a02aa42` qui attend une réponse en moins d'une seconde : uniquement GET `/api/v1/vaults/{vault}/overview/resumption` et GET `/api/v1/vaults/{vault}/questions/{questionId}?artifactKey={key}`, en profil local. Aucune autre route, aucune écriture, aucun profil partagé.

## Risque et parades

Attente perceptible jusqu'à vingt secondes et contention plus longue sur le plafond de quatre processus : progression honnête affichée par le front, comptes indépendants, admission bornée, mutualisation par vault, destruction et récolte des enfants (adr-015). Une borne qui masque un vault qui grossit : la parade est l'appel unique de la méthode ; sans lui, la lecture dépasse vingt secondes vers 400 artefacts à questions en 0.12.0 (extrapolation linéaire des mesures du rapport 59 [hypothèse]). Mesurer le parcours complet sur le vault réel avant livraison.

## À revoir avant le

2026-12-01
