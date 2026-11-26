---
id: sty-154
type: story
title: "Les lignes de progression ne sont plus bornées ni énumérées par le contrat, et outcome y remplace kpi"
status: done
template_version: 1
requirements: [req-111]
depends_on: [sty-153]
role: builder
repositories: [agf-studio-back]
---

# sty-154 · Les lignes de progression ne sont plus bornées ni énumérées par le contrat, et outcome y remplace kpi

## Description

Le contrat ne borne plus à dix ni n'énumère les lignes de la progression, le back end y met `outcome` à la place de `kpi` et lit les documents vivants dans la règle d'identifiant de la méthode ; la liste des lignes et la définition de « fait » restent à studio, marquées provisoires (req-111, adr-031).

## Critères d'acceptation

- `req-111#ac1` « Un compte par ligne »
  Cette tranche livre la liste du back end avec `outcome` à la place de `kpi`. Elle se vérifie sur un vault migré en 0.14.0 : la ligne `outcome` est là où était la ligne `kpi`, les neuf autres lignes ne changent pas et gardent le même ordre.
- `req-111#ac5` « Ce qui ne compte pas »
  Le comptage garde ses exclusions, dont un document vivant créé vide, qui reste « à faire ».
- `req-111#ac7` « La progression suit les fusions »
  La fraîcheur après une fusion distante ne change pas.
- `req-111#ac8` « Un type dont tous les artefacts sont exclus »
  Le comptage de la ligne `outcome` suit la même règle que les autres types comptés.
- `req-111#ac9` « Une opportunity faite est citée par un requirement non retired »
  La ligne `opportunity` se compte comme avant.

1. **Le contrat ne borne ni n'énumère les lignes** (`sty-154#c1`)
   **Étant donné** le contrat du back end sur `main` avant la story et le contrat après elle
   **Quand** on lance `oasdiff` entre les deux, puis les tests de contrat de `ci/unit`
   **Alors** la comparaison liste exactement ces changements : le type d'une ligne (`ProgressType`) devient une chaîne sans énumération, et la liste des lignes perd son minimum, son maximum et la liste de types de sa description
   **Et** elle n'en liste aucun autre, et les tests de contrat passent, dont un qui accepte une réponse à onze lignes dont l'une porte un type inconnu du contrat
2. **Les documents vivants sont ceux que la règle d'identifiant de la méthode désigne** (`sty-154#c3`)
   **Étant donné** un registre où le type `design` a l'`id_rule` `living` et le type `capability` ne l'a pas
   **Quand** la progression est lue
   **Alors** la ligne `design` se compte comme un document vivant, « complet » ou « à faire », et la ligne `capability` comme un type compté
   **Et** aucune liste de documents vivants n'est écrite dans le back end
3. **La liste et la définition de « fait » restent à studio, marquées provisoires** (`sty-154#c4`)
   **Étant donné** le code de la liste des lignes de progression et celui de la définition de « fait »
   **Quand** on cherche dans le code du back end un commentaire qui contient le mot « provisoire », `prd#d54` et « 2026-11-11, définition de la progression »
   **Alors** la liste des lignes et la définition de « fait » portent chacune un tel commentaire
   **Et** aucun de ces éléments n'est présenté comme une valeur de la méthode

## À préserver

- À ne pas modifier : ce qui rend un artefact fait (les statuts de fin, la règle des opportunités promues, l'exclusion des artefacts retired et dropped), le délai de lecture, la progression indisponible qui ne marque aucun type à faire.
- À ne pas modifier : le type de connaissance des conversations et la clé d'artefact du contrat (sty-153), et ce que le front affiche (sty-155).
- Le front d'aujourd'hui valide les lignes contre sa propre liste fixe de dix types, et son modèle v2 refuse un contexte qu'il ne liste pas : les stories du back end (sty-153 et cette story) et celle du front (sty-155) se livrent ensemble. Entre leurs fusions, la page de progression et un contexte nommé par le nom de type de la méthode ne sont pas censés fonctionner.
- Le script `ci/contract` du repository n'est pas censé passer sur la branche du développeur, parce qu'il a besoin des fichiers de changement que la coordination fournit à la clôture de la vague ; le critère du contrat est les deux vérifications (`sty-154#c1`).
- Le développeur de cette story ne change que le repository du back end : le contrat, le code et les tests. Les fichiers de changement du contrat de la progression, sous les features qui le possèdent, et les lignes de « Évolutions d'interface » de ces features, sont écrits dans le vault par la coordination, avec `agf-architecture`, à la clôture de la vague ; la story ne les écrit pas.

## Références

- req-111 — remplace req-047 (dont le critère ac1 nomme « dix types » et « KPI ») ; les neuf critères de req-111 sont cités par cette story et par sty-155, pour qu'il devienne `active` à leur clôture
- adr-031 — le type d'une ligne est une chaîne ouverte ; les valeurs que la méthode ne sort pas encore restent provisoires
- adr-004 — le fichier de changement ne contient que les sections changées ; la coordination l'écrit à la clôture
- adr-015 — une lacune de la méthode est un feedback pour agf-method
- sty-153 — le contrat ouvert : la clé, le type de connaissance
- sty-149 — le registre de la méthode, dont `id_rule`
- prd#d54 — agf-studio n'ajoute aucune logique propre à la méthode
- Écart déposé auprès d'agf-method le 2026-11-11, « définition de la progression » (umbrella `delivery/inbox/feedback.md`, commit `07514cb`)
- Sources du contrat de la progression dans le vault : `space-progress.yaml` de ftr-004 (contrat d'origine) et `space-progress.yaml` de ftr-027 (son évolution, avec le type de connaissance) ; les autres mentions de `kpi` des fichiers de contrat des features (ftr-013 `vault-overview.yaml`, ftr-016 `vault-graph.yaml`) sont mises en conformité par la même passe de la coordination à la clôture
- `agf-studio-back:src/main/java/fr/bpifrance/agfstudio/domain/progress/SpaceProgress.java` — la liste des dix lignes avec `kpi`
- `agf-studio-back:src/main/java/fr/bpifrance/agfstudio/infrastructure/out/vault/AgfMethodProgressReader.java` — la définition de « fait » et la liste des documents vivants
- `agf-studio-back:contracts/openapi.yaml` — les bornes de la liste, sa description et l'énumération du type d'une ligne

## Décisions

- **d1** · 2026-11-12 · [déclaré] Les valeurs que la méthode ne sort pas encore restent marquées provisoires, chacune liée à un écart déposé, sans code de la méthode dans ce travail (product owner d'agf-studio, 2026-11-11, recommandation acceptée : « Keep them marked provisional »).
  - Raison : Décision du product owner, prise en session le 2026-11-11 (« go » sur la recommandation) ; elle fonde sty-154#c4.
  - Décidé par : product owner d'agf-studio
- **d2** · 2026-11-12 · [déclaré] Les listes propres au contrat, dont le type de connaissance et le motif de clé, deviennent des chaînes ouvertes validées contre la méthode (product owner d'agf-studio, 2026-11-11, recommandation acceptée : « Open strings validated against the method »).
  - Raison : Décision du product owner, prise en session le 2026-11-11 (« go » sur la recommandation) ; elle fonde sty-154#c1.
  - Décidé par : product owner d'agf-studio
- **d3** · 2026-11-12 · [déclaré] La spécification vit dans des stories du backlog, les fichiers de changement de contrat s'ajoutant sous les features qui les possèdent (product owner d'agf-studio, 2026-11-11, recommandation acceptée : « Backlog stories, change files added under the owning features »).
  - Raison : Décision du product owner, prise en session le 2026-11-11 (« go » sur la recommandation).
  - Décidé par : product owner d'agf-studio
- **d4** · 2026-11-12 · [déclaré] Le contrôle du contrat, ici, veut dire deux vérifications (product owner d'agf-studio, 2026-11-11, recommandation acceptée : « The two checks ») : les tests de contrat du repository dans `ci/unit`, et une comparaison `oasdiff` du contrat d'aujourd'hui avec le nouveau, qui montre exactement les changements prévus et rien d'autre.
  - Raison : Décision du product owner, prise en session le 2026-11-11 (« go » sur la recommandation) ; sty-154 lève les bornes de la liste de progression et le type d'une ligne, que la comparaison de sty-153 montre avec les autres changements du contrat.
  - Décidé par : product owner d'agf-studio
- **d5** · 2026-11-12 · [hypothèse] Pour cette story, les deux vérifications du contrat de sty-154#d4 se lisent ainsi : les tests de contrat dans `ci/unit` suivent les changements de la progression, et la comparaison `oasdiff` se fait entre le contrat tel que sty-153 le laisse et le nouveau, et ne liste que les changements de la progression (sty-154#c1). La raison de sty-154#d4 est à lire de même. Le product owner est à confirmer.
  - Raison : La comparaison avec le contrat d'aujourd'hui, une fois sty-153 faite, contiendrait aussi les changements de sty-153 ; la lecture la plus prudente borne chaque story à ses propres changements.
  - Décidé par : coordination
- **d6** · 2026-11-12 · [hypothèse] Appliqué ici : le type d'une ligne de progression est une chaîne ouverte, et la liste des lignes n'a plus de minimum ni de maximum, comme le type de connaissance de sty-153. La borne de la liste est une conséquence de l'énumération retirée, que le product owner n'a pas nommée ; il est à confirmer.
  - Raison : Une liste bornée à dix avec un type ouvert se contredirait : la borne n'a de sens que pour l'énumération retirée.
  - Décidé par : coordination
- **d8** · 2026-11-12 · [hypothèse] Appliqué ici (sty-154#d1) : la liste des lignes de progression, leur ordre et ce qui rend un artefact fait restent à studio, chacun marqué « provisoire » par un commentaire du code et lié à l'écart déposé auprès d'agf-method le 2026-11-11, « définition de la progression » (umbrella `delivery/inbox/feedback.md`, commit `07514cb`). À confirmer par le product owner.
  - Raison : Application, par la coordination, de la décision du product owner sur les valeurs provisoires ; elle fonde sty-154#c4.
  - Décidé par : coordination
- **d9** · 2026-11-12 · [hypothèse] req-047 est remplacé par req-111 (`proposed`, qui `replaces` req-047) : la story cite les critères de req-111, et non ceux de req-047, dont ac1 nommait « dix types » et « KPI ». Avec sty-155, elle cite les neuf critères de req-111 (ac1, ac5, ac7, ac8, ac9 ici ; ac2, ac3, ac4, ac6 dans sty-155), pour que req-111 devienne `active` à leur clôture. À confirmer par le product owner.
  - Raison : Demande de la revue : un critère d'un requirement `active` qui change se fait par un nouveau requirement (agf-capability, étape 4).
  - Remplace : sty-154#d7
  - Décidé par : coordination
_1 décision remplacée, voir l'historique._

- **d10** · 2026-11-12 · Verdict global : bon — relecture indépendante R08 du 2026-11-12 de sty-154, à contexte neuf et en lecture seule, premier tour à 085cec7 (« fix first »), second tour à d0f3992 : aucun constat critique ni élevé ne reste ; les six lignes de revue du passage à ready tiennent. Constat mineur accepté : les identifiants des critères propres à la story ont des trous. req-111, qui remplace req-047, a été jugé sain : seul ac1 est reformulé et ses neuf critères sont cités entre sty-154 et sty-155. Verdict du reviewer, consigné par l'exécution headless depuis la revue R08 ; le niveau « bon » est celui que findings.md donne à « aucun constat critique ou élevé, constats mineurs acceptés ».
  - Raison : Revue R08 : aucun constat de gravité critique ni élevée ; les constats mineurs sont acceptés (findings.md, verdict « bon »).
  - Décidé par : reviewer
- **d11** · 2026-11-12 · Passage au statut ready confirmé : Le titre dit ce qui existe ou fonctionne une fois la story terminée, et la description tient en une phrase. ; Le champ `requirements` n'est pas vide, ou la description dit pourquoi la story ne concerne que la livraison (migration, drapeau, mise en place). ; Les critères d'acceptation sont cités sous la forme `req-<nnn>#acN` (ils se résolvent dans les requirements liés, aucun n'est copié) ou sont des vérifications propres à la story écrites en Gherkin français ; l'un des deux au moins existe. ; La story est une tranche qu'une seule session peut planifier et terminer, et chaque critère est vérifiable sans avoir écrit le code. ; Chaque hypothèse est tranchée avec l'utilisateur ou gardée comme une décision étiquetée `[hypothèse]`. ; La checklist est validée.
  - Raison : confirmé par reviewer
  - Décidé par : reviewer
- **d12** · 2026-11-12 · Preuve de sty-154 : fusion back `43e9089` (« Merge build/sty-153-contract-opened: contract and rows opened », la même branche que sty-153), commits `6384871`, `fa0c87b`. Critères et tests : req-111#ac1, ac5, ac7, ac8, ac9 et sty-154#c1, c3, c4 ont chacun un test nommé ou un contrôle `oasdiff`, listés dans le rapport de construction 09-back-contract, section « Criteria and their tests » (par exemple req-111#ac1 : `AgfMethodProgressReaderTest.the_rows_keep_their_order_with_outcome_where_kpi_was` ; c1 : `OpenApiContractTest.the_progress_rows_are_neither_bounded_nor_enumerated_by_the_contract` ; c3 : `AgfMethodProgressReaderTest.living_documents_are_the_types_whose_id_rule_is_living_and_no_list_is_written_in_the_back_end` ; c4 : `AgfMethodProgressReaderTest.the_list_of_rows_and_the_definition_of_done_are_marked_provisional_with_their_source`). Le changement du contrat se limite à ce que la story nomme : section « oasdiff lists » du même rapport (le type de `ProgressType` et `SpaceProgress.types` perdent leur énumération et leurs bornes, le chemin de la progression seul est modifié). [observé] Vérification `ci/unit` de `main` après la fusion : exit 1, « Tests run: 2123, Failures: 2, Errors: 0, Skipped: 23 », les deux échecs acceptés par le product owner le 2026-11-11 (`LocalEvolutionGitTest.theTokenReachesGitOnlyThroughTheAskpassChannelAndNowhereElse` et `AuxiliaryResolutionTest.aHundredConflictingFilesAreReadInPagesWellInsideTheThreeSecondBudget`) et aucun autre ; la vérification n'est donc pas verte. `grep -rn -w "kpi\|kpis" src/main contracts` : 0 ligne. Ce que cette clôture ne fait pas (mot de la coordination, non du product owner) : les fichiers de changement du contrat de la progression sous les features qui possèdent l'interface et leurs lignes de « Évolutions d'interface » ne sont pas écrits à cette clôture, car les features restent au product owner (mandat du 2026-11-05) et la nature du changement, compatible ou cassante, est à lui de la décider ; ils lui sont laissés, listés dans le rapport de clôture de la coordination.
  - Raison : Les critères sont vérifiés par les tests nommés du rapport de construction et la revue R09 ; l'écart des deux tests en échec est une exception acceptée par le product owner le 2026-11-11.
  - Décidé par : exécution headless
- **d13** · 2026-11-12 · Verdict global : bon — relecture indépendante R09 du 2026-11-12 de la branche `build/sty-153-contract-opened`, à contexte neuf et en lecture seule, pour sty-153 et sty-154 : verdict de la revue « merge » au premier tour, aucun constat critique ni élevé ; `oasdiff` montre que chaque story change exactement ce qu'elle nomme. Quatre constats mineurs acceptés. Verdict du reviewer, consigné par l'exécution headless depuis la revue R09 ; le niveau « bon » est celui que findings.md donne à « aucun constat critique ou élevé, constats mineurs acceptés », la revue ne le nommant pas elle-même.
  - Raison : Revue R09 : aucun constat de gravité critique ni élevée ; les constats mineurs sont acceptés (findings.md, verdict « bon »).
  - Décidé par : reviewer
- **d14** · 2026-11-12 · Passage au statut done confirmé : Chaque critère cité et chaque vérification propre à la story a été vérifié, ou une exception acceptée est enregistrée dans une décision. ; La story n'est jamais remise au goût d'un template plus récent une fois `done`.
  - Raison : confirmé par reviewer
  - Décidé par : reviewer
