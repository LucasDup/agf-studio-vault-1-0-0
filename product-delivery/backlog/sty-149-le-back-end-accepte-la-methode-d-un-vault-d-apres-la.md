---
id: sty-149
type: story
title: "Le back end accepte la méthode d'un vault d'après la forme de ses sorties et garde son registre par vault"
status: draft
template_version: 4
requirements: [req-082, req-026]
depends_on: []
role: builder
repositories: [agf-studio-back]
---

# sty-149 · Le back end accepte la méthode d'un vault d'après la forme de ses sorties et garde son registre par vault

## Description

Le back end accepte la méthode d'un vault à partir de la 0.13.0 quand ses sorties ont la forme attendue, sans liste de versions, de types ni de motifs écrite chez lui, et garde ce registre par vault, sans rien changer à la reprise du travail ni au journal des décisions (req-082, req-026, adr-031).

## Critères d'acceptation

- `req-082#ac1` « Reprendre une question ouverte »
  Comportement conservé tel quel : la sélection de la reprise lit ses types dans la méthode.
- `req-082#ac6` « Distinguer aucune question et indisponibilité »
  Une méthode refusée par la règle d'acceptation compte comme une lecture indisponible.
- `req-026#ac8` « Un journal indisponible »
  Même chose pour le journal : une méthode refusée le rend indisponible, jamais vide.

1. **Une méthode de la ligne 0.13.0 est acceptée d'après la forme** (`sty-149#c1`)
   **Étant donné** un vault dont `agf-method/manifest.toml` annonce la version `0.14.0` et dont la méthode lancée annonce aussi la version `0.14.0`, dont `ids patterns` répond `version` 1 avec des types qui ont chacun un `id_rule` parmi `numbered`, `named` et `living` et un `pattern` qui se compile, et dont les ensembles de noms de types des questions et des décisions ne nomment que des types de `types`
   **Quand** une lecture qui a besoin du registre est demandée pour ce vault
   **Alors** la lecture est servie
   **Et** il en va de même pour la version `0.13.0` et pour une version plus récente que la `0.14.0` de même forme, au vault comme à la méthode lancée
   **Et** un type que le back end ne connaissait pas (par exemple `outcome`, qui remplace `kpi`) est accepté sans autre changement
2. **Un paquet de la méthode plus ancien que la 0.13.0 est indisponible, avec sa cause** (`sty-149#c2`)
   **Étant donné** un vault migré en `0.14.0` et une méthode lancée qui annonce la version `0.12.0`
   **Quand** une lecture qui a besoin du registre est demandée
   **Alors** la réponse est « indisponible » et sa cause dit que le paquet de la méthode est trop ancien, avec la version lue
   **Et** aucune lecture n'est servie par un repli permissif
   **Et** la liste des artefacts du même vault répond, car elle n'a pas besoin du registre
3. **Une forme refusée est indisponible, avec sa cause** (`sty-149#c3`)
   **Étant donné** une méthode de version `0.14.0` dont une sortie n'a pas la forme attendue : `ids patterns` sans `version` 1, un `id_rule` inconnu, un `pattern` qui ne se compile pas, ou un type de questions absent de `types`
   **Quand** une lecture qui a besoin du registre est demandée
   **Alors** la réponse est « indisponible » et sa cause dit que la forme des sorties de la méthode est refusée
   **Et** aucune lecture partielle n'est servie
4. **Le contrôle de la conversation applique la même règle** (`sty-149#c4`)
   **Étant donné** une méthode acceptée par la règle d'acceptation dont l'ensemble des types qui portent des questions ne contient pas `prd`
   **Quand** le contrôle de la conversation vérifie la méthode
   **Alors** le contrôle échoue comme `method-incompatible`, comme aujourd'hui
   **Et** la version de la méthode n'est comparée à aucune liste écrite dans le back end
5. **Le registre est gardé par vault et ne contient aucun contenu du vault** (`sty-149#c5`)
   **Étant donné** deux lectures successives pour un même vault dont les fichiers de la méthode installée n'ont pas changé
   **Quand** la seconde lecture est servie
   **Alors** le registre n'a été lu qu'une fois, par les deux lancements de la méthode qui le fondent
   **Et** si les fichiers de la méthode installée que couvre l'empreinte de l'aide de la méthode ont changé entre les deux, le registre est relu, et aucun dossier du produit n'entre dans cette empreinte
   **Et** un artefact modifié dans le vault entre les deux lectures apparaît dans la seconde lecture, avec son contenu courant
6. **Les sorties enregistrées des tests sont celles de la 0.14.0** (`sty-149#c6`)
   **Étant donné** les sorties de la méthode enregistrées pour les tests : `ids patterns`, `links artefacts` et les définitions de types de l'aide
   **Quand** on les lit
   **Alors** chacune porte la commande, la version de la méthode (`0.14.0`) et le commit du vault dont elle vient
   **Et** aucune ne nomme le type `kpi`
7. **Un vault non migré est indisponible, avec sa cause** (`sty-149#c7`)
   **Étant donné** une méthode lancée en `0.14.0` et un vault dont `agf-method/manifest.toml` annonce une version plus ancienne que la `0.13.0`
   **Quand** une lecture qui a besoin du registre est demandée
   **Alors** la réponse est « indisponible » et sa cause dit que le vault n'est pas migré, avec la version lue, une cause distincte de celle du paquet trop ancien (`sty-149#c2`)
   **Et** la liste des artefacts du même vault répond
8. **La clé d'une question de la reprise suit le motif du type dans le registre** (`sty-149#c8`)
   **Étant donné** un registre dont le type `outcome` a le motif `^out-\d{3,}$` et un type de questions `outcome`
   **Quand** la reprise lit les questions de la clé `out-001`
   **Alors** la clé est reconnue comme celle d'un `outcome`
   **Et** une clé `kpi-001` n'est celle d'aucun type
9. **Les types vivants de l'aide viennent de la règle d'identifiant de la méthode** (`sty-149#c9`)
   **Étant donné** un registre dont les types `prd` et `design` ont l'`id_rule` `living` et dont le type `requirement` a l'`id_rule` `numbered`
   **Quand** l'aide de la méthode envoie les types
   **Alors** `prd` et `design` sont marqués vivants et `requirement` ne l'est pas, et un type de `id_rule` `living` que le back end ne connaissait pas l'est aussi
   **Et** aucune mention « (document vivant) » d'un fichier d'aide n'entre dans ce marquage

## Limites

- À ne pas modifier : le choix, l'ordre et la déduplication des invitations de la reprise (req-082#ac5) ; le plafond de quatre processus, la file et les échéances d'adr-015 ; les lectures du vault, qui restent fraîches.
- À ne pas modifier : la validation des clés (`ArtifactKey` et ses dix appelants) : c'est la story suivante, sty-150 ; seule la clé d'une question de la reprise (`sty-149#c8`) est ici.
- À ne pas modifier : l'attestation du chemin du document de produit et de la compétence `agf-prd` du contrôle de la conversation, la famille de statut, l'ancien lecteur de fichiers, le reste de l'aide de la méthode (agents, libellés), les versions des images et des scripts.
- Non spécifié ici : les lignes de progression, la validation de `knowledgeType` et le contrat de l'API, qui relèvent d'une vague suivante.

## Références

- adr-031 — la règle d'acceptation, le registre par vault ; la story ne démarre qu'avec adr-031 `accepted`
- adr-015 — le vault se lit par la commande `agf-method`, lancée par le limiteur
- adr-016 — ce que le back end montre du vault vient des sorties de la méthode
- prd#d54 — agf-studio n'ajoute aucune logique propre à la méthode
- sty-147 — modèle de la lecture par `agf-method links artefacts`, dont les sorties enregistrées sont à refaire
- `agf-studio-back:src/main/java/fr/bpifrance/agfstudio/infrastructure/out/method/SupportedMethodVersions.java` — la liste de versions à retirer
- `agf-studio-back:src/main/java/fr/bpifrance/agfstudio/infrastructure/out/vault/MethodQuestionReader.java` — la comparaison de la version, des ensembles de types et de la carte des motifs attendus, relue à chaque opération
- `agf-studio-back:src/main/java/fr/bpifrance/agfstudio/infrastructure/local/LocalWorkflowChecks.java` — l'attestation de la méthode du contrôle de la conversation
- `agf-studio-back:src/main/java/fr/bpifrance/agfstudio/infrastructure/out/method/MethodHelpProjection.java` — le marquage vivant, déduit aujourd'hui des mots « (document vivant) » de l'aide
- `agf-studio-back:src/test/resources/method-0.11-patterns.json` — la réponse de `ids patterns` à remplacer par celle de la 0.14.0
- `agf-studio-back:src/test/resources/method-list/artefacts-real.source.txt` — la source des sorties enregistrées de la liste

## Décisions

- **d1** · 2026-11-11 · [déclaré] La version cible de la méthode est la v0.14.0 (product owner d'agf-studio, 2026-11-11, recommandation acceptée : « v0.14.0 »), ni la branche `main` de la méthode ni l'attente de la 1.0.0 : les sorties enregistrées des tests de cette story sont celles de la 0.14.0.
  - Raison : Décision D1 du product owner, prise en session le 2026-11-11 après une question assortie d'une recommandation qu'il a acceptée (« go »).
  - Décidé par : product owner d'agf-studio
- **d2** · 2026-11-11 · [déclaré] Après la cible, seule la cible est prise en charge (product owner d'agf-studio, 2026-11-11, recommandation acceptée : « Seule la cible ») : un vault plus ancien est migré par la méthode avant que studio ne l'ouvre.
  - Raison : Décision D2 du product owner, prise en session le 2026-11-11 (« go » sur la recommandation) ; elle fonde le refus d'une version plus ancienne que la 0.13.0 (sty-149#c2).
  - Décidé par : product owner d'agf-studio
- **d3** · 2026-11-11 · [déclaré] Ce qui remplace la liste de versions : accepter la méthode à partir de la 0.13.0 d'après la forme de ses sorties (product owner d'agf-studio, 2026-11-11, recommandation acceptée : « Accepter à partir de la 0.13.0 d'après la forme, pour qu'une publication de la méthode n'exige plus de changement de studio »).
  - Raison : Décision D9 du product owner, prise en session le 2026-11-11 (« go » sur la recommandation) ; elle est portée par adr-031, qui change des phrases d'adr-015 et d'adr-016.
  - Décidé par : product owner d'agf-studio
- **d4** · 2026-11-11 · [déclaré] Les valeurs que la méthode ne sort pas encore restent marquées provisoires, chacune liée à un écart déposé, sans code de la méthode dans ce travail (product owner d'agf-studio, 2026-11-11, recommandation acceptée : « Les garder marquées provisoires »). Ici : les deux ensembles de noms de types des questions et des décisions, que le back end lit encore par le paquet Python de la méthode ; l'écart est déposé auprès d'agf-method (umbrella `delivery/inbox/feedback.md`, entrée du 2026-11-11).
  - Raison : Décision D3 du product owner, prise en session le 2026-11-11 (« go » sur la recommandation) ; adr-015 tient déjà une telle lecture pour provisoire.
  - Décidé par : product owner d'agf-studio
- **d5** · 2026-11-11 · [déclaré] Le registre est gardé par vault entre deux requêtes et rafraîchi quand il change (product owner d'agf-studio, 2026-11-11, recommandation acceptée : « Gardé par vault et rafraîchi quand il change, dit dans le nouvel ADR comme ne couvrant que les définitions de la méthode, jamais le contenu du vault »).
  - Raison : Décision Q12 du product owner, prise en session le 2026-11-11 (« go » sur la recommandation) ; le texte est dans adr-031 ; sty-149#c5 la vérifie.
  - Décidé par : product owner d'agf-studio
- **d6** · 2026-11-11 · [déclaré] La spécification vit dans des stories du backlog, les fichiers de changement de contrat s'ajoutant sous les features qui les possèdent (product owner d'agf-studio, 2026-11-11, recommandation acceptée : « Des stories du backlog, des fichiers de changement ajoutés sous les features propriétaires »). Cette story est donc au backlog ; elle ne change aucun contrat.
  - Raison : Décision Q14 du product owner, prise en session le 2026-11-11 (« go » sur la recommandation).
  - Décidé par : product owner d'agf-studio
- **d7** · 2026-11-11 · [hypothèse] La méthode est acceptée quand le paquet lancé est en 0.13.0 ou plus ET que `agf-method/manifest.toml` du vault annonce 0.13.0 ou plus ; chaque cause est nommée à part : paquet trop ancien, vault non migré. Lecture plus précise de D2 (le vault est migré avant que studio ne l'ouvre), faite par la coordination, que le product owner peut corriger.
  - Raison : Réponse de la coordination à sty-149#q1 : la sonde ne lit que le paquet, et D2 vise le vault.
  - Décidé par : coordination
- **d8** · 2026-11-11 · La validation de la clé d'une question de la reprise (`keyMatchesType`) est dans sty-149 : elle prend le motif du type dans le registre, puisque sty-149 est ce qui rend acceptable un vault 0.14.0.
  - Raison : Réponse de la coordination à sty-149#q2 ; les dix appelants de la clé restent à sty-150.
  - Décidé par : coordination
- **d9** · 2026-11-11 · Une cause de refus a un code propre : paquet trop ancien, vault non migré ; une forme refusée garde la réponse « indisponible » existante.
  - Raison : Réponse de la coordination à sty-149#q3, conséquence de la réponse à sty-149#q1.
  - Décidé par : coordination
- **d10** · 2026-11-11 · Le registre est relu quand changent les fichiers que l'empreinte de l'aide de la méthode couvre déjà (`MethodHelpSnapshots`) : les définitions de la méthode installée, aucun dossier du produit.
  - Raison : Réponse de la coordination à sty-149#q4.
  - Décidé par : coordination

## Questions ouvertes
