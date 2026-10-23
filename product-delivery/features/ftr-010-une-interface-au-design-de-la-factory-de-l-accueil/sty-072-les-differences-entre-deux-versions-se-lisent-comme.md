---
id: sty-072
type: story
title: "Les différences entre deux versions se lisent comme du texte rendu, sous une phrase qui date les changements"
status: done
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
- **d7** · 2026-10-23 · Le blocage de l'étape devops de sty-072 (« EgressProxyUnavailable : docker network create a échoué : network with name agf-ci-ci-2 already exists ») vient d'un réseau Docker laissé par l'exécution qui s'est arrêtée quand le disque était plein (sty-072#d6). Le nom du réseau du CI est construit à partir du nom de l'étape (`ci-2`), donc il n'est pas unique d'une exécution à l'autre, et `ci/build` n'a jamais démarré. Le réseau n'existe plus : `docker network ls` ne liste aucun réseau `agf-`. La fabrique nommera le réseau par exécution (agf-orchestrator G-098). Rien n'est en cause dans la story ni dans son code ; l'audit du contrat `ci/*` et des fichiers `.agf/` par l'étape devops n'a trouvé aucun écart, et ce qu'elle n'a pas pu vérifier (shellcheck, exécution des scripts, construction des images) revient à l'étape CI de la relance, qui reprend le build de sty-072.
  - Raison : Le blocage vient d'un réseau Docker résiduel d'une exécution interrompue, supprimé ; aucun défaut de la story, de son code ou des scénarios.
  - Décidé par : coordinateur
- **d8** · 2026-10-23 · Le plafond de 2 corrections rapides venait de trois défauts empilés, dont le premier cachait les deux autres ; le coordinateur les a corrigés directement sur les branches de la story, avec les trailers `AGF-Story: sty-072` et `AGF-Feature: ftr-010`. (1) La fixture des scénarios dépassait le budget de comparaison mot à mot du back end (`WordDiff.MAX_CELLS`, 4 millions de cases) : le back renvoyait alors toute la zone comme un seul bloc retiré et un seul bloc ajouté, et le front dessinait à juste titre 83 marques au lieu de 3 ; ni le front ni le back n'étaient en cause, et les deux durcissements de `diff-render.ts` des builders ne touchaient pas la cause. (2) La règle de focus du test était trop étroite : un passage changé est un passage retiré suivi du passage ajouté qui le touche, le front donne le focus au retiré, le test n'acceptait que l'ajouté. (3) Un vrai défaut du front : après le premier « Passage suivant », le contrôle sort de la fenêtre ; en y revenant, le défilement ramène le premier passage dans la fenêtre et `next()`, qui repart de la visibilité, retournait au passage 2 sans jamais atteindre le 3 ni se désactiver. Correctifs : agf-studio-acceptance, branche `sty-072`, commit `90abc2a` (fixture à lignes courtes, dans le budget du back, et focus accepté sur le passage retiré ou ajouté, sans affaiblir les assertions) ; agf-studio-front, branche `sty-072`, commit `450784f` (« Passage suivant » garde sa place quand la page défile en arrière, avec une spec). En réel : `@sty-072` 10 sur 10 et `@sty-066` 5 sur 5, `ci/unit` 135 sur 135. Une limite du produit reste, hors de cette story : au-delà d'environ 2 000 mots entre la première et la dernière modification, le back marque toute la zone comme retirée puis ajoutée ; c'est à l'architecte d'en décider. La relance reprend le build de sty-072.
  - Raison : Trois défauts de la fixture, du test et du front, corrigés à la main en deux commits ; plus aucun échec en acceptation réelle.
  - Décidé par : coordinateur
- **d9** · 2026-10-23 · Verdict global : bon (revue du code, tour 2, run code-reviewer-43487412) : Réussi : aucun blocker ni major. Retours du tour 1 : F1 corrigé (la bordure de .next est en line-strong et le focus est navy, avec des jetons qui existent), F2 non traité, F3 non traité, F4 non traité, F5 non traité, F6 hors périmètre (ce sont des minors déjà enregistrés). Le delta n'apporte aucun nouveau retour.
  - Raison : Every cited criterion and every story-only check has been verified, or an accepted exception is recorded as a decision. | The story is never reshaped to a newer template once `done`.
  - Décidé par : reviewer
- **d10** · 2026-10-23 · Passage au statut done confirmé : Chaque critère cité et chaque vérification propre à la story a été vérifié, ou une exception acceptée est enregistrée dans une décision. ; La story n'est jamais remise au goût d'un template plus récent une fois `done`.
  - Raison : confirmé par reviewer
  - Décidé par : reviewer

## Questions ouvertes

## Trace

- 2026-10-23 · sandbox-product-20261023t073215z-ftr-010-build-sty-072/build-3 · agf-studio-front@00ac9e95be00d212ee2613a2524d126209baf5b7 · build error, unit skipped, contract skipped, accessibility skipped, acceptance skipped
- 2026-10-23 · sandbox-product-20261023t092721z-ftr-010-build-sty-072/build-10 · agf-studio-acceptance@23097651437ef042d7653f6fdecea6a3d1cf2a29, agf-studio-front@c4b1bcca7b245a984ab46b3d2bf8a0e03d23988c · build passed, unit passed, contract skipped, accessibility passed, acceptance failed
- 2026-10-23 · sandbox-product-20261023t104212z-ftr-010-build-sty-072/build-8 · agf-studio-acceptance@b04d2eb50644301da4b64d0105bd69ee0b8091ad, agf-studio-front@eacb516c3cf29efc06a11529bb0d4bac4dc8c869 · build passed, unit passed, contract skipped, accessibility passed, acceptance passed
