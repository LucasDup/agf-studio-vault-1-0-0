---
id: adr-044
type: adr
title: "Le back end cible la méthode 1.0.0, épinglée au commit b661842 tant qu'aucune étiquette n'existe"
status: proposed
template_version: 1
kind: decision
supersedes: null
accepted_on: null
decided_by: "Product owner d'agf-studio, décision du 2026-11-26 ; texte rédigé par exécution headless, à accepter après revue indépendante"
review_before: null
---

# adr-044 · Le back end cible la méthode 1.0.0, épinglée au commit b661842 tant qu'aucune étiquette n'existe

## Porte sur

agf-studio-back (épingle de la méthode dans les images auxiliaire et de session, tests sur les sorties de la méthode), cap-consultation, cap-navigation, cap-historique, req-082 ; adr-031

## Empêche

Un back end dont la branche construit la méthode 1.0.0 alors que l'adr accepté fixe la cible à `v0.14.0` : un relecteur ne peut plus dire quelle version est la cible. Deux builders qui épinglent chacun une référence différente de la méthode (une étiquette qui n'existe pas, une branche qui bouge). Un changement de cible écrit comme un remplacement entier d'adr-031, qui retirerait aussi la règle d'acceptation, le registre et les clés, que personne n'a décidé de changer.

## Règle

**Une décision du product owner d'agf-studio, prise en session le 2026-11-26** : « ok » à la demande, faite à la revue de la branche `build/method-1.0.0` du back end, d'un adr qui remplace la version cible avant sa fusion. [déclaré]

- **Version cible** : la méthode 1.0.0, épinglée au commit `b66184288e99d971687976550a77e9532ddbfcf6` (« chore(release): 1.0.0 ») du dépôt agf-method. Ni la branche `main` de la méthode, ni un autre commit. Aucune étiquette `v1.0.0` n'existe dans ce dépôt ; [hypothèse] quand elle existera, elle remplacera le commit comme épingle (défaut pris à la question 5 de la coordination du 2026-11-26, que le product owner peut corriger). Cet adr ne vaut que pour le commit.
- **Sorties enregistrées** : celles qui servent aux tests du back end sont celles de la version cible, la 1.0.0.

### Ce que cet adr change dans `adr-031`, qui reste `accepted` pour le reste

Selon architecture#d122 :

- `adr-031`, « Règle », puce « Version cible » : « `v0.14.0` » (ni la branche `main` de la méthode, ni l'attente de la 1.0.0) » devient la règle « Version cible » ci-dessus ; l'attente de la 1.0.0 est terminée.
- `adr-031`, même puce, seconde phrase : « Les sorties enregistrées qui servent aux tests du back end sont celles de la 0.14.0 » devient la règle « Sorties enregistrées ».
- `adr-031`, « Pourquoi », « Les tests du back end gardent la forme des sorties enregistrées de la 0.14.0 » se lit avec la version cible ; les constats datés de la 0.14.0 qui précèdent restent des constats.

Restent en vigueur, tels qu'écrits : la puce « Versions prises en charge ensuite » (« Seule la cible »), le plancher de la 0.13.0 et la règle d'acceptation par la forme, le registre par vault, les clés, « Provisoire », et ce qu'adr-031 change dans `adr-015` et `adr-016`.

## Pourquoi

[déclaré] Product owner d'agf-studio, 2026-11-26. La branche `build/method-1.0.0` du back end cible la 1.0.0 et sa revue a demandé cet adr avant la fusion [document] (coordination d'agf-studio, brief 12 ; rapports 26-review et 33-review). Les images construites depuis le commit sont `agf-studio-auxiliary:method1.0.0` et `agf-studio-session:cli1.0.102-method1.0.0-continuity1` [observé] (rapport 26-review : étiquette `method-source` de la première, `agf-method` 1.0.0 dans les deux). Le commit est celui de la publication « chore(release): 1.0.0 » du 2026-11-20 [observé] (dépôt agf-method).

[observé] La sortie de `agf-method ids patterns` de la 1.0.0, lancée sur ce vault le 2026-11-26, passe les conditions 2 de la règle d'acceptation d'adr-031 : `version` 1, `types` objet de 16 types, chacun avec un `id_rule` et un `pattern` chaînes, tous les motifs se compilent ; les documents vivants y sont `architecture`, `design`, `experience`, `glossary` et `prd`. La condition 3 (les deux ensembles de noms de types, lus dans le paquet Python) n'a pas été vérifiée pour cet adr.

Alternatives écartées : remplacer adr-031 en entier (`supersedes`, relation 0..1 de la méthode : adr-031 deviendrait `superseded` à l'acceptation, et la règle d'acceptation, le registre et les clés devraient être récrits ici) ; la forme d'architecture#d122, déjà celle d'adr-038, adr-042 et adr-043, laisse adr-031 `accepted` ; attendre l'étiquette, que la revue du back end ne veut pas attendre ; la branche `main` de la méthode, déjà écartée par adr-031.

**Non prouvé.** Aucune conversation connectée n'a tourné sur une pile 1.0.0 (mesure 33 de la coordination) : la cible est celle des images et des tests, pas d'un parcours de bout en bout. **Non tranché ici** : adr-031 garde « Seule la cible » et le plancher de la 0.13.0 ; avec la cible à 1.0.0, un vault en 0.14.0 est plus ancien que la cible mais reste accepté par la règle d'acceptation. Laquelle des deux lectures l'emporte n'est pas décidée par cet adr ; le product owner peut la dire.
