---
id: sty-072
type: story
title: "Les différences entre deux versions se lisent comme du texte rendu, sous une phrase qui date les changements"
status: in-progress
template_version: 4
requirements: [req-075]
depends_on: [sty-065, sty-066, sty-067]
role: builder
repositories: [agf-studio-front]
---

# sty-072 · Les différences entre deux versions se lisent comme du texte rendu, sous une phrase qui date les changements

## Description

Le product owner lit les différences entre deux versions d'un artefact comme le texte rendu, avec les passages changés marqués en place, et retrouve la frise des modifications au design de la factory.

## Critères d'acceptation

- `req-075#ac1` « La phrase qui date les changements »
- `req-075#ac2` « Du texte rendu, sans syntaxe »
- `req-075#ac3` « Les passages changés sont marqués en place »
- `req-075#ac4` « Aller au passage changé suivant »
- `req-075#ac5` « La frise garde le design »

## Limites

- À ne pas modifier : le diff en ligne, ses pastilles de changement de statut et le cas sans différence (`req-025`) ; les dates de la frise en JJ/MM/AAAA (`req-064`) ; les identifiants de test de `sc-003`.

## Références

- ftr-010 — « Terminé quand » 6 ; ftr-010#d2
- design#cp6, design#cp7, design#cp14, design#cp22, design#d8
- contrat artifact-diff (`openapi.yaml`) — segments au mot lus tels quels ; aucune évolution de contrat dans cette feature

## Décisions

_2 décisions remplacées, voir l'historique._

- **d3** · 2026-10-23 · [hypothèse] Le front peut rendre req-075#ac2 et req-075#ac3 sur les segments au mot que renvoie le contrat artifact-diff, même quand un segment coupe un « ** » ou une clôture de bloc de code ; le contrat artifact-diff reste inchangé.
  - Raison : Hypothèse retenue par la question sty-072#q1, gardée comme décision étiquetée (D110) : le front reconstruit le texte rendu en recollant les segments avant de le rendre, ce que ftr-010#d2 envisage. Ce qui la renverserait : si les segments au mot ne suffisent pas, le back doit envoyer des limites de bloc, une évolution du contrat artifact-diff que l'Architect écrit alors, hors de ftr-010.
  - Décidé par : Architect
- **d4** · 2026-10-23 · Passage au statut ready confirmé pour les stories de ftr-010 : Le titre dit ce qui existe ou fonctionne une fois la story terminée, et la description tient en une phrase. ; Le champ `requirements` n'est pas vide, ou la description dit pourquoi la story ne concerne que la livraison (migration, drapeau, mise en place). ; Les critères d'acceptation sont cités sous la forme `req-<nnn>#acN` (ils se résolvent dans les requirements liés, aucun n'est copié) ou sont des vérifications propres à la story écrites en Gherkin français ; l'un des deux au moins existe. ; La story est une tranche qu'une seule session peut planifier et terminer, et chaque critère est vérifiable sans avoir écrit le code. ; Chaque hypothèse est tranchée avec l'utilisateur ou gardée comme une décision étiquetée `[hypothèse]`. ; La checklist est validée.
  - Raison : confirmé par coordinateur
  - Décidé par : coordinateur
- **d5** · 2026-10-23 · Verdict global : bon. Troisième revue de spécification : critères req-075#ac1 à ac5 cités et décidables, dépendances justes ; sty-072#q1 est tranchée en hypothèse (sty-072#d3). Constats moyens toujours ouverts : le rendu sur les segments au mot reste une hypothèse sans spike, dont le repli serait une évolution du contrat artifact-diff hors de ftr-010 ; le passage ajouté de req-075#ac3 n'est marqué que par la couleur, cas reporté par ftr-010#d3 et repris par aucun critère (accepté avec risque par ftr-010#d10).
  - Raison : Aucun constat élevé ; un risque technique porté par une hypothèse étiquetée et une lacune d'accessibilité.
  - Remplace : sty-072#d2
  - Décidé par : reviewer
- **d6** · 2026-10-23 · L'étape devops de sty-072 a échoué pour une raison d'infrastructure, pas à cause de la story ni de son code : le disque de l'hôte était plein (290 Mio libres, les dossiers d'exécution de la fabrique avaient atteint 58 Gio), si bien que le système de fichiers de Docker est passé en lecture seule (`docker network create` : `write /var/lib/docker/network/files/local-kv.db: read-only file system`, d'où `EgressProxyUnavailable`). Le coordinateur a libéré le disque avec l'accord du mainteneur (42 Gio libres), redémarré Docker Desktop et vérifié qu'un réseau Docker se crée de nouveau. La fabrique cessera de garder les dépendances du CI dans ses dossiers d'exécution (agf-orchestrator G-097). Rien ne change dans la story, son code ni ses critères ; la relance reprend le build de sty-072.
  - Raison : Le blocage vient d'un disque plein sur l'hôte, réparé ; aucun défaut de la story, de son code ou des scénarios.
  - Décidé par : coordinateur

## Questions ouvertes

- **q3** · 2026-10-23 · open · the devops step reported blocked: L'échec de l'étape build n'est pas un défaut du dépôt agf-studio-front, c'est une panne de l'orchestrateur. Le log dit « EgressProxyUnavailable : docker network create a échoué : network with name agf-ci-ci-2 already exists ». Le réseau Docker `agf-ci-ci-2` d'un run précédent n'a pas été nettoyé, et le script `ci/build` n'a jamais démarré. Je n'ai rien modifié dans le dépôt. J'ai audité les fichiers du contrat D17 et ils sont conformes. Je n'ai pas pu exécuter `ci/*` ni construire les images : il n'y a pas de Docker ici et le proxy refuse l'installation de shellcheck. | Cause de l'échec : le réseau Docker `agf-ci-ci-2` existe déjà sur l'hôte. Il faut le supprimer (`docker network rm agf-ci-ci-2`) ou rendre la création idempotente côté orchestrateur, puis relancer l'étape. Devops n'a pas Docker et ne peut pas le faire. | Fichiers du contrat présents et audités, sans écart à corriger : `ci/build`, `ci/unit` et `ci/accessibility` (100755, garde `AGF_REPORTS_DIR` avec sortie 2, distinction 1/2, rapports JUnit sous `$AGF_REPORTS_DIR/junit`). `ci/accessibility` lance un vrai contrôle axe avec puppeteer-core sur `dist/`. Vérifié par `bash -n` seulement. | `.agf/runner.Dockerfile` : un seul `FROM ${AGF_BASE_IMAGE}` après `ARG AGF_BASE_IMAGE`. Node 22.20.0 vient de nodejs.org avec contrôle de la somme SHA256, Chromium est installé et `CHROME_BIN` exporté, le Dockerfile repasse à `USER agf` et ne contient aucun cache ni secret. Il n'y a pas de JDK ni de Maven, ce qui est normal pour un front. | `.agf/app.Dockerfile` : nginx:1.27-alpine (image Docker Hub), copie de `dist/` et du gabarit `nginx-default.conf.template` vers le back `agf-studio-back`. Aucune correction nécessaire. | `package.json` : pas de `@axe-core/cli` ni de chromedriver (`axe-core` et `puppeteer-core` seulement). `.gitignore` liste `node_modules/` et `.npm/`. Aucun paquet `@bpifrance/*`, donc pas de `.npmrc` Artifactory. | Aucun `.gitlab-ci.yml`, workflow GitHub ni Jenkinsfile dans le dépôt, et aucun script hérité à supprimer. `origin` est sur github.com. Pas de `ci/contract` : un front ne fournit pas de contrat. | Non vérifié : `shellcheck` (installation refusée par le proxy, 403), exécution des scripts, build des images et `hadolint`. Ils restent à valider par l'étape CI une fois le réseau Docker libéré.
  - Posée par : exécution headless
  - Responsable : pilote métier
  - Bloquante : oui

## Trace

- 2026-10-23 · sandbox-product-20261023t073215z-ftr-010-build-sty-072/build-3 · agf-studio-front@00ac9e95be00d212ee2613a2524d126209baf5b7 · build error, unit skipped, contract skipped, accessibility skipped, acceptance skipped
