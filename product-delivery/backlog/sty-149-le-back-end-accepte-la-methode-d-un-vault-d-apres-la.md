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
   **Étant donné** un vault dont la méthode annonce la version `0.14.0`, dont `ids patterns` répond `version` 1 avec des types qui ont chacun un `id_rule` parmi `numbered`, `named` et `living` et un `pattern` qui se compile, et dont les ensembles de noms de types des questions et des décisions ne nomment que des types de `types`
   **Quand** une lecture qui a besoin du registre est demandée pour ce vault
   **Alors** la lecture est servie
   **Et** il en va de même pour la version `0.13.0` et pour une version plus récente que la `0.14.0` de même forme
   **Et** un type que le back end ne connaissait pas (par exemple `outcome`, qui remplace `kpi`) est accepté sans autre changement
2. **Une méthode plus ancienne que la 0.13.0 est indisponible, avec sa cause** (`sty-149#c2`)
   **Étant donné** un vault dont la méthode annonce la version `0.12.0`
   **Quand** une lecture qui a besoin du registre est demandée
   **Alors** la réponse est « indisponible » et sa cause dit que la version de la méthode est trop ancienne, avec la version lue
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
   **Et** si les fichiers de la méthode installée ont changé entre les deux, le registre est relu
   **Et** un artefact modifié dans le vault entre les deux lectures apparaît dans la seconde lecture, avec son contenu courant
6. **Les sorties enregistrées des tests sont celles de la 0.14.0** (`sty-149#c6`)
   **Étant donné** les sorties de la méthode enregistrées pour les tests : `ids patterns`, `links artefacts` et les définitions de types de l'aide
   **Quand** on les lit
   **Alors** chacune porte la commande, la version de la méthode (`0.14.0`) et le commit du vault dont elle vient
   **Et** aucune ne nomme le type `kpi`

## Limites

- À ne pas modifier : le choix, l'ordre et la déduplication des invitations de la reprise (req-082#ac5) ; le plafond de quatre processus, la file et les échéances d'adr-015 ; les lectures du vault, qui restent fraîches.
- À ne pas modifier : la validation des clés (`ArtifactKey` et ses appels) : c'est la story suivante, sty-150.
- À ne pas modifier : l'attestation du chemin du document de produit et de la compétence `agf-prd` du contrôle de la conversation, la famille de statut, l'ancien lecteur de fichiers, l'aide de la méthode, les versions des images et des scripts.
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

## Questions ouvertes

- **q1** · 2026-11-11 · open · Que veut dire « la version de la méthode du vault » dans sty-149#c2 : la version du paquet de la méthode que le back end lance, comme la lit la sonde aujourd'hui (`importlib.metadata`), ou la version écrite dans `agf-method/manifest.toml` du vault ? D2 dit qu'un vault plus ancien est migré avant que studio ne l'ouvre, ce qui vise le vault ; la sonde ne lit que le paquet lancé, et la méthode n'a aucun contrôle qui compare les deux (evidence 01 de la coordination, section 3). Sans réponse, le critère c2 peut être vrai pour le paquet et faux pour un vault non migré lu par une méthode 0.14.0.
  - Posée par : exécution headless
  - Responsable : architect
  - Bloquante : oui
- **q2** · 2026-11-11 · open · La validation de la clé d'une question de la reprise (`keyMatchesType`, tableau type vers préfixe qui nomme encore `kpi`) est-elle dans sty-149 ou dans sty-150 ? Le plan de la coordination la place avec les dix appelants de la clé (sty-150) ; mais avec une méthode 0.14.0 acceptée par sty-149 et avant sty-150, la clé `out-001` d'un `outcome` serait refusée par la reprise. Il faut soit l'ajouter à sty-149, soit livrer sty-149 et sty-150 ensemble.
  - Posée par : exécution headless
  - Responsable : analyst
  - Bloquante : oui
- **q3** · 2026-11-11 · open · La cause d'une méthode refusée est-elle un seul code, `method-incompatible` comme aujourd'hui, avec un détail, ou un code par cause (version trop ancienne, forme refusée) ? sty-149#c2 et #c3 exigent que la réponse nomme la cause ; le plan dit « un code qui nomme la cause » sans en fixer le nom ni le contrat de la réponse.
  - Posée par : exécution headless
  - Responsable : architect
  - Bloquante : non
- **q4** · 2026-11-11 · open · Quels fichiers de la méthode installée, quand ils changent, font relire le registre (sty-149#c5) ? adr-031 dit « les fichiers de la méthode installée dans ce vault » ; le plan cite l'empreinte de l'aide de la méthode (`MethodHelpSnapshots`) comme modèle, mais le registre vient du paquet de la méthode que le back end lance, qui est hors du vault. Le contenu exact de l'empreinte n'est pas fixé.
  - Posée par : exécution headless
  - Responsable : architect
  - Bloquante : non
- **q5** · 2026-11-11 · open · Comment la story exprime-t-elle qu'elle ne démarre qu'avec adr-031 `accepted` et avec le vault migré en 0.14.0, relu et commité, d'où viennent les sorties enregistrées de sty-149#c6 ? Ni l'un ni l'autre n'est un ticket : `depends_on` ne peut pas les nommer, et `ready` ne les contrôle pas. Jusqu'à la relecture de la branche de migration, la coordination enregistre ces sorties depuis une copie jetable du même contenu.
  - Posée par : exécution headless
  - Responsable : analyst
  - Bloquante : non
