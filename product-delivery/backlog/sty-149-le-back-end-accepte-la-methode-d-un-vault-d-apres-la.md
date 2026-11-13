---
id: sty-149
type: story
title: "Le back end accepte la méthode d'un vault d'après la forme de ses sorties et garde son registre par vault"
status: done
template_version: 4
requirements: [req-082, req-026]
depends_on: []
role: builder
repositories: [agf-studio-back]
---

# sty-149 · Le back end accepte la méthode d'un vault d'après la forme de ses sorties et garde son registre par vault

## Description

Le back end accepte la méthode d'un vault à partir de la 0.13.0 quand ses sorties ont la forme attendue, sans liste de versions, de types ni de motifs écrite chez lui, garde ce registre par vault et nomme dans son journal la cause d'un refus, sans rien changer à la reprise du travail ni au journal des décisions (req-082, req-026, adr-031).

## Critères d'acceptation

- `req-082#ac6` « Distinguer aucune question et indisponibilité »
  Une méthode refusée compte comme une lecture indisponible, avec la réponse d'indisponibilité qui existe déjà.
- `req-026#ac8` « Un journal indisponible »
  Même chose pour le journal : une méthode refusée le rend indisponible, jamais vide.

1. **Une méthode de la ligne 0.13.0 est acceptée d'après la forme** (`sty-149#c1`)
   **Étant donné** un vault dont `agf-method/manifest.toml` annonce la version `0.14.0` et dont la méthode lancée annonce aussi la version `0.14.0`, dont `ids patterns` répond `version` 1 avec des types qui ont chacun un `id_rule` en chaîne et un `pattern` qui se compile, et dont les ensembles de noms de types des questions et des décisions ne nomment que des types de `types`
   **Quand** une lecture qui a besoin du registre est demandée pour ce vault
   **Alors** la lecture est servie
   **Et** il en va de même pour la version `0.13.0` et pour une version plus récente que la `0.14.0` de même forme, au vault comme à la méthode lancée
   **Et** un type que le back end ne connaissait pas (par exemple `outcome`, qui remplace `kpi`) est accepté, comme un type dont le `id_rule` a une valeur qu'il ne connaît pas : seule la valeur `living` est interprétée
2. **Une méthode plus ancienne que la 0.13.0 est indisponible, avec sa cause au journal** (`sty-149#c2`)
   **Étant donné** soit une méthode lancée en `0.12.0` sur un vault migré en `0.14.0`, soit une méthode lancée en `0.14.0` sur un vault dont `agf-method/manifest.toml` annonce `0.12.0`
   **Quand** une lecture qui a besoin du registre est demandée
   **Alors** la réponse est l'indisponibilité qui existe déjà, inchangée, sans repli permissif
   **Et** la ligne du journal nomme la cause, « paquet de la méthode trop ancien » dans le premier cas et « vault non migré » dans le second, avec la version lue
   **Et** la liste des artefacts du même vault répond, car elle n'a pas besoin du registre
3. **Une forme refusée est indisponible, avec sa cause au journal** (`sty-149#c3`)
   **Étant donné** une méthode de version `0.14.0` dont une sortie n'a pas la forme attendue : `ids patterns` sans `version` 1, un `id_rule` qui n'est pas une chaîne, un `pattern` qui ne se compile pas, ou un type de questions absent de `types`
   **Quand** une lecture qui a besoin du registre est demandée
   **Alors** la réponse est l'indisponibilité qui existe déjà, inchangée, et aucune lecture partielle n'est servie
   **Et** la ligne du journal nomme la cause « forme refusée », distincte des deux causes de l'âge
4. **Le registre est gardé par vault, rafraîchi quand la méthode change, sans contenu du vault** (`sty-149#c5`)
   **Étant donné** deux lectures successives pour un même vault dont les fichiers de la méthode installée que couvre l'empreinte de l'aide de la méthode et dont le fichier de lancement de la méthode (chemin, taille, date de modification) n'ont pas changé
   **Quand** la seconde lecture est servie
   **Alors** le registre n'a été lu qu'une fois, par les deux lancements de la méthode qui le fondent
   **Et** si un de ces fichiers de la méthode ou le fichier de lancement a changé entre les deux, le registre est relu
   **Et** un artefact modifié dans le vault entre les deux lectures apparaît dans la seconde lecture, avec son contenu courant
5. **Les sorties enregistrées des tests sont celles de la 0.14.0** (`sty-149#c6`)
   **Étant donné** les sorties de la méthode enregistrées pour les tests : `ids patterns`, `links artefacts` et les définitions de types de l'aide
   **Quand** on les lit
   **Alors** chacune porte la commande, la version de la méthode (`0.14.0`) et le commit du vault dont elle vient
   **Et** aucune ne nomme le type `kpi`
6. **La clé d'une question de la reprise suit le motif du type dans le registre** (`sty-149#c8`)
   **Étant donné** un registre dont le type `outcome` a le motif `^out-\d{3,}$` et un type de questions `outcome`
   **Quand** la reprise lit les questions de la clé `out-001`
   **Alors** la clé est reconnue comme celle d'un `outcome`
   **Et** une clé `out-001` n'est celle d'aucun type

## Limites

- À ne pas modifier : le choix, l'ordre et la déduplication des invitations de la reprise (req-082#ac5) ; le plafond de quatre processus, la file et les échéances d'adr-015 ; les lectures du vault, qui restent fraîches.
- À ne pas modifier : la réponse d'indisponibilité, qui garde sa forme : la cause se lit au journal seulement, aucun contrat n'est changé.
- À ne pas modifier : la validation de la clé aux autres endroits où le back end la contrôle (story sty-150), le marquage vivant de l'aide et le contrôle de la conversation (story sty-152), la famille de statut, l'ancien lecteur de fichiers, le reste de l'aide de la méthode, les versions des images et des scripts.
- Limite connue : un paquet de la méthode remplacé sur place, sans que le fichier de lancement change, n'est vu qu'au démarrage suivant.
- Non spécifié ici : les lignes de progression, la validation de `knowledgeType` et le contrat de l'API, qui relèvent d'une vague suivante.

## Références

- adr-031 — la règle d'acceptation, le registre par vault ; la story ne démarre qu'avec adr-031 `accepted`
- adr-015 — le vault se lit par la commande `agf-method`, lancée par le limiteur
- adr-016 — ce que le back end montre du vault vient des sorties de la méthode
- prd#d54 — agf-studio n'ajoute aucune logique propre à la méthode
- sty-147 — modèle de la lecture par `agf-method links artefacts`, dont les sorties enregistrées sont à refaire
- `agf-studio-back:src/main/java/fr/bpifrance/agfstudio/infrastructure/out/method/SupportedMethodVersions.java` — la liste de versions à retirer
- `agf-studio-back:src/main/java/fr/bpifrance/agfstudio/infrastructure/out/vault/MethodQuestionReader.java` — la comparaison de la version, des ensembles de types et de la carte des motifs attendus ; `initialize()` et `RegistryState` au démarrage ; `keyMatchesType`
- `agf-studio-back:src/main/java/fr/bpifrance/agfstudio/infrastructure/out/method/HomeReadCoordinator.java` — la cause qui ne se lit qu'au journal
- `agf-studio-back:src/test/java/fr/bpifrance/agfstudio/infrastructure/out/vault/MethodRegistryInitializationTest.java` — affirme aujourd'hui que la 0.13.0 est indisponible
- `agf-studio-back:src/test/java/fr/bpifrance/agfstudio/infrastructure/out/vault/MethodStartupBudgetTest.java`, `agf-studio-back:src/test/java/fr/bpifrance/agfstudio/infrastructure/out/method/ManagedHomePreflightTest.java`, `agf-studio-back:src/test/java/fr/bpifrance/agfstudio/infrastructure/out/method/HomeReadCoordinatorCauseTest.java`, `agf-studio-back:src/test/java/fr/bpifrance/agfstudio/infrastructure/out/readclone/ManagedReadClonesTest.java` — tests qui lisent le registre ou sa cause
- `agf-studio-back:src/test/resources/method-0.11-patterns.json` — la réponse de `ids patterns` à remplacer par celle de la 0.14.0
- `agf-studio-back:src/test/resources/method-list/artefacts-real.source.txt` — la source des sorties enregistrées de la liste

## Décisions

- **d1** · 2026-11-11 · [déclaré] La version cible de la méthode est la v0.14.0 (product owner d'agf-studio, 2026-11-11, recommandation acceptée : « v0.14.0 »), ni la branche `main` de la méthode ni l'attente de la 1.0.0.
  - Raison : Décision D1 du product owner, prise en session le 2026-11-11 après une question assortie d'une recommandation qu'il a acceptée (« go »).
  - Décidé par : product owner d'agf-studio
- **d2** · 2026-11-11 · [déclaré] Seule la cible (product owner d'agf-studio, 2026-11-11, recommandation acceptée : « Seule la cible ») : un vault plus ancien est migré par la méthode avant que studio ne l'ouvre.
  - Raison : Décision D2 du product owner, prise en session le 2026-11-11 (« go » sur la recommandation) ; elle fonde le refus d'une version plus ancienne que la 0.13.0 (sty-149#c2).
  - Décidé par : product owner d'agf-studio
- **d3** · 2026-11-11 · [déclaré] Ce qui remplace la liste de versions : accepter la méthode à partir de la 0.13.0 d'après la forme de ses sorties (product owner d'agf-studio, 2026-11-11, recommandation acceptée : « Accepter à partir de la 0.13.0 d'après la forme, pour qu'une publication de la méthode n'exige plus de changement de studio »).
  - Raison : Décision D9 du product owner, prise en session le 2026-11-11 (« go » sur la recommandation) ; elle est portée par adr-031, qui change des phrases d'adr-015 et d'adr-016.
  - Décidé par : product owner d'agf-studio
- **d4** · 2026-11-11 · [déclaré] Les valeurs que la méthode ne sort pas encore restent marquées provisoires, chacune liée à un écart déposé, sans code de la méthode dans ce travail (product owner d'agf-studio, 2026-11-11, recommandation acceptée : « Les garder marquées provisoires »).
  - Raison : Décision D3 du product owner, prise en session le 2026-11-11 (« go » sur la recommandation) ; adr-015 tient déjà une telle lecture pour provisoire.
  - Décidé par : product owner d'agf-studio
- **d5** · 2026-11-11 · [déclaré] Le registre est gardé par vault entre deux requêtes et rafraîchi quand il change (product owner d'agf-studio, 2026-11-11, recommandation acceptée : « Gardé par vault et rafraîchi quand il change, dit dans le nouvel ADR comme ne couvrant que les définitions de la méthode, jamais le contenu du vault »).
  - Raison : Décision Q12 du product owner, prise en session le 2026-11-11 (« go » sur la recommandation) ; le texte est dans adr-031 ; sty-149#c5 la vérifie.
  - Décidé par : product owner d'agf-studio
- **d6** · 2026-11-11 · [déclaré] La spécification vit dans des stories du backlog, les fichiers de changement de contrat s'ajoutant sous les features qui les possèdent (product owner d'agf-studio, 2026-11-11, recommandation acceptée : « Des stories du backlog, des fichiers de changement ajoutés sous les features propriétaires »).
  - Raison : Décision Q14 du product owner, prise en session le 2026-11-11 (« go » sur la recommandation).
  - Décidé par : product owner d'agf-studio
- **d7** · 2026-11-11 · [hypothèse] La méthode est acceptée quand le paquet lancé est en 0.13.0 ou plus ET que `agf-method/manifest.toml` du vault annonce 0.13.0 ou plus ; chaque cause est nommée à part : paquet trop ancien, vault non migré. Lecture plus précise de la décision « Seule la cible » (le vault est migré avant que studio ne l'ouvre), faite par la coordination, que le product owner peut corriger.
  - Raison : Réponse de la coordination à sty-149#q1 : la sonde ne lit que le paquet, et D2 vise le vault.
  - Décidé par : coordination
- **d8** · 2026-11-11 · La validation de la clé d'une question de la reprise (`keyMatchesType`) est dans sty-149 : elle prend le motif du type dans le registre, puisque sty-149 est ce qui rend acceptable un vault 0.14.0.
  - Raison : Réponse de la coordination à sty-149#q2 ; les dix appelants de la clé restent à sty-150.
  - Décidé par : coordination
- **d9** · 2026-11-11 · La cause d'un refus (paquet trop ancien, vault non migré, forme refusée) est nommée à part dans la ligne du journal ; la réponse garde l'indisponibilité existante, sans nouveau code, parce que la cause ne se lit qu'au journal et qu'un nouveau code serait un changement de contrat.
  - Raison : Réponse de la coordination à sty-149#q3, conséquence de la réponse à sty-149#q1.
  - Décidé par : coordination
- **d10** · 2026-11-11 · Le registre est relu quand changent les fichiers que l'empreinte de l'aide de la méthode couvre déjà (`MethodHelpSnapshots`) : les définitions de la méthode installée, aucun dossier du produit ; la clé de rafraîchissement porte aussi l'identité de la commande lancée (chemin, taille et date de modification du fichier de lancement). Limite : un paquet remplacé sur place sans que le fichier de lancement change n'est vu qu'au démarrage suivant.
  - Raison : Réponse de la coordination à sty-149#q4.
  - Décidé par : coordination
- **d11** · 2026-11-11 · Les sorties enregistrées des tests de cette story sont celles de la 0.14.0, la version cible que le product owner a retenue (sty-149#d1).
  - Raison : Application de la version cible à cette story, par la coordination.
  - Décidé par : coordination
- **d12** · 2026-11-11 · Appliqué ici : les deux ensembles de noms de types des questions et des décisions, que le back end lit encore par le paquet Python de la méthode, restent provisoires ; l'écart est déposé auprès d'agf-method (umbrella `delivery/inbox/feedback.md`, entrée du 2026-11-11).
  - Raison : Application de la décision sur les valeurs provisoires (sty-149#d4) à cette story, par la coordination.
  - Décidé par : coordination
- **d13** · 2026-11-11 · Cette story est au backlog et ne change aucun contrat.
  - Raison : Application de la décision sur le lieu de la spécification (sty-149#d6) à cette story, par la coordination.
  - Décidé par : coordination
- **d14** · 2026-11-11 · Verdict global : bon — relecture indépendante R03a du 2026-11-11 de sty-149, à contexte neuf et en lecture seule, second tour à c0b1c7e après « fix first » à 250c72f : aucun constat critique ni élevé ne reste ; les six lignes de revue du passage à ready tiennent. Verdict du reviewer, consigné par l'exécution headless depuis la revue R03a ; le niveau « bon » est celui que findings.md donne à ces constats, la revue ne nommant pas le niveau de la story.
  - Raison : Revue R03a : aucun constat de gravité critique ni élevée ; les constats mineurs sont acceptés (findings.md, verdict « bon »).
  - Décidé par : reviewer
- **d15** · 2026-11-11 · Passage au statut ready confirmé : Le titre dit ce qui existe ou fonctionne une fois la story terminée, et la description tient en une phrase. ; Le champ `requirements` n'est pas vide, ou la description dit pourquoi la story ne concerne que la livraison (migration, drapeau, mise en place). ; Les critères d'acceptation sont cités sous la forme `req-<nnn>#acN` (ils se résolvent dans les requirements liés, aucun n'est copié) ou sont des vérifications propres à la story écrites en Gherkin français ; l'un des deux au moins existe. ; La story est une tranche qu'une seule session peut planifier et terminer, et chaque critère est vérifiable sans avoir écrit le code. ; Chaque hypothèse est tranchée avec l'utilisateur ou gardée comme une décision étiquetée `[hypothèse]`. ; La checklist est validée.
  - Raison : confirmé par reviewer
  - Décidé par : reviewer
- **d16** · 2026-11-12 · Preuve de sty-149 : fusion back `2d84140` (« Merge build/sty-149-method-registry: method accepted by shape ») sur `main` d'agf-studio-back, commits `8e85ade`, `d33dfaa` et `5f9b2cd`. Porte sur `main` après la fusion : `ci/unit` sortie 1, « Tests run: 2052, Failures: 2, Errors: 0, Skipped: 23 » ; ce n'est pas un vert : les deux échecs sont ceux que le product owner a acceptés le 2026-11-11 (« Keep it, file the test »), `LocalEvolutionGitTest.theTokenReachesGitOnlyThroughTheAskpassChannelAndNowhereElse` (macOS n'a pas de `/proc`) et `AuxiliaryResolutionTest.aHundredConflictingFilesAreReadInPagesWellInsideTheThreeSecondBudget` (dépend de la machine), et aucun autre. Critères et tests, par référence au rapport de construction 05-back-registry, « Criteria and their tests » : sty-149#c1, c2, c3, c5, c6 et c8 ont chacun un test nommé (MethodRegistryInitializationTest, MethodRegistryTest, RefusalLogTest, RecordedMethodOutputsTest, MethodQuestionReaderTest) ; req-082#ac6 est tenu par MethodRegistryInitializationTest#sty_149_c2_the_response_is_the_existing_unavailability_and_the_coordinator_names_the_cause_and_the_version et RefusalLogTest. Régression : avec la règle remise à la liste de versions, `Tests run: 7, Failures: 7` ; rétablie, `Failures: 0`. [observé] Exception notée par le constructeur : req-026#ac8 (journal indisponible) n'a rien à quoi se lier dans ce code, le lecteur du journal des décisions n'appelant pas le registre de la méthode ; aucun code n'y a été touché et ses tests existants restent verts. Contrat inchangé (`git diff main --stat -- contracts/` vide).
  - Raison : Les critères sont vérifiés par les tests nommés, la porte de la fusion et la revue R05 ; l'écart noté sur req-026#ac8 est une limite déclarée du constructeur, que le rapport de construction expose.
  - Décidé par : exécution headless
- **d17** · 2026-11-12 · Verdict global : bon — relecture indépendante R05 du 2026-11-11 de la branche `build/sty-149-method-registry` à `d33dfaa`, à contexte neuf et en lecture seule : verdict « fix first », un seul constat élevé (P1) : `docs/local-workflow-checks.md` décrivait encore la liste de versions supprimée ; aucun autre P0 ou P1 ; chaque critère tenu par un test nommé ; six constats P2 acceptés. Le P1 a été corrigé par `5f9b2cd`, un changement d'une ligne de documentation que la coordination a relu contre `LocalWorkflowChecks.java:231` (relecture de la coordination, pas du reviewer : pas de second tour de revue pour un delta de documentation seule). Verdict du reviewer, consigné par l'exécution headless depuis la revue R05 ; le niveau « bon » est celui que findings.md donne à ce résultat une fois le constat élevé corrigé, la revue ne le nommant pas elle-même.
  - Raison : Revue R05 : plus aucun constat critique ni élevé après `5f9b2cd` ; les constats P2 sont acceptés (findings.md, verdict « bon »).
  - Décidé par : reviewer
- **d18** · 2026-11-12 · Passage au statut done confirmé : Chaque critère cité et chaque vérification propre à la story a été vérifié, ou une exception acceptée est enregistrée dans une décision. ; La story n'est jamais remise au goût d'un template plus récent une fois `done`.
  - Raison : confirmé par reviewer
  - Décidé par : reviewer
- **d19** · 2026-11-12 · Confirmation de sty-149#q1 (réponse sty-149#d7) par le product owner, le 2026-11-12 : la coordination lui a listé six choix pris en son nom pendant la montée de méthode, dont « the version rule checks both the package and the manifest » ; il a répondu « 6. ok for all ». La réponse sty-149#d7 à sty-149#q1 est donc confirmée par lui ; l'étiquette [hypothèse] de d7 n'est pas modifiée.
  - Raison : Réponse du product owner en session le 2026-11-12 : « 6. ok for all », rapportée par la coordination.
  - Décidé par : product owner d'agf-studio

## Questions ouvertes
