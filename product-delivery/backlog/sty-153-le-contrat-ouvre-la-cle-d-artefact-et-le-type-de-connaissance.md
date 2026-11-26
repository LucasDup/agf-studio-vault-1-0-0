---
id: sty-153
type: story
title: "Le contrat ouvre la clé d'artefact et le type de connaissance, que le back end valide contre la méthode installée"
status: done
template_version: 1
requirements: [req-016, req-082]
depends_on: [sty-150]
role: builder
repositories: [agf-studio-back]
---

# sty-153 · Le contrat ouvre la clé d'artefact et le type de connaissance, que le back end valide contre la méthode installée

## Description

Le contrat de l'API ne liste plus ni préfixes de clé ni types de connaissance : la clé et le type de connaissance sont des chaînes ouvertes, que le back end valide à sa frontière contre la méthode installée et contre les dix contextes de conversation que studio propose, et les conversations déjà enregistrées se relisent telles quelles (req-016, req-082, adr-031).

## Critères d'acceptation

- `req-016#ac1` « La page de l'artefact s'affiche »
  La page, les liens, le graphe, l'historique et le diff d'un artefact valide continuent de s'ouvrir, avec le nouveau contrat.
- `req-082#ac1` « Reprendre une question ouverte »
  La clé de la reprise garde le même verdict sous le nouveau contrat.

1. **La clé du contrat n'a que la forme lexicale** (`sty-153#c1`)
   **Étant donné** le contrat publié par le back end
   **Quand** on lit la clé des cinq routes d'artefact (détail, liens, graphe, historique, diff) et la clé de la reprise
   **Alors** chacune est une chaîne de motif `^[a-z][a-z0-9-]{0,127}$`, sans préfixe ni nom de type
   **Et** la description dit que la clé est contrôlée contre la méthode installée
2. **Les types de connaissance du contrat sont des chaînes ouvertes** (`sty-153#c2`)
   **Étant donné** le type de connaissance du contrat (la conversation locale) et le type de connaissance des trois schémas de contexte de l'API v2 des conversations
   **Quand** on lit leur définition dans le contrat de l'API et dans le fichier de contrat des conversations v2
   **Alors** chacun est une chaîne sans énumération
   **Et** les deux fichiers restent identiques pour ces trois schémas
3. **Un nouveau contexte de conversation est validé selon son genre** (`sty-153#c3`)
   **Étant donné** une méthode installée dont le registre a les types `outcome`, `journey` et `feature`, les dix contextes de l'API v2 sous les noms de la méthode (`prd`, `product-glossary`, `architecture`, `design`, `experience`, `opportunity`, `capability`, `requirement`, `feature`, `outcome`) et, pour la conversation locale, les types des lignes de progression
   **Quand** une conversation durable (API v2) est ouverte avec le type de connaissance `outcome`, puis `journey`, puis `zzz`
   **Alors** `outcome` est accepté, et `journey`, type de la méthode mais pas l'un des dix contextes, et `zzz`, qui n'est pas un type de la méthode, sont refusés avec la réponse d'entrée invalide qui existe déjà
   **Et** la conversation locale accepte comme aujourd'hui le type d'une ligne de progression, `journey` compris, et refuse `feature`, qui n'est pas une ligne de progression
   **Et** quand le registre est indisponible, la réponse est l'indisponibilité qui existe déjà, pour les deux genres, sans repli permissif
4. **Une conversation déjà enregistrée se relit telle qu'enregistrée** (`sty-153#c4`)
   **Étant donné** une conversation enregistrée avec le type de connaissance `kpis`, un ancien nom pluriel qui n'est pas un type de la méthode
   **Quand** elle est relue, listée ou reprise
   **Alors** son type de connaissance est rendu tel qu'enregistré, `kpis`
   **Et** rien ne la migre, et une conversation neuve avec `kpis` est refusée comme `zzz`
5. **Le contrat ne change que ce qui est prévu** (`sty-153#c5`)
   **Étant donné** le contrat du back end sur `main` avant la story et le contrat après elle
   **Quand** on lance `oasdiff` entre les deux
   **Alors** la comparaison liste exactement ces changements : la clé des cinq routes d'artefact (détail, liens, graphe, historique, diff), `ResumeArtifactKey`, `KnowledgeType` et les trois propriétés `knowledgeType` de l'API v2
   **Et** elle n'en liste aucun autre
6. **Les tests de contrat du repository gardent le motif lexical** (`sty-153#c6`)
   **Étant donné** les tests de contrat qui tournent dans `ci/unit`
   **Quand** ils s'exécutent sur le contrat après la story
   **Alors** ils passent, et un test affirme le motif lexical des six clés et l'absence d'énumération des types de connaissance
   **Et** ils échouent quand le motif d'une des six clés redevient une liste de préfixes ou qu'un type de connaissance redevient une énumération

## À préserver

- À ne pas modifier : les clés valides d'aujourd'hui (`cap-administration`, `sc-002`, `req-082`, `architecture`, `out-001`) restent valides ; une forme valide ne prouve pas l'existence ; un artefact absent reste introuvable.
- À ne pas modifier : les lignes de progression et leur type dans le contrat (sty-154), la validation d'une clé par le registre (sty-150), la version acceptée de la méthode et le registre (sty-149).
- À ne pas modifier : les conversations enregistrées, leur état et leur contenu ; seule la lecture du type de connaissance qu'elles portent reste ce qu'elle était.
- Le front d'aujourd'hui envoie encore les anciens noms pluriels : les stories du back end (cette story et sty-154) et celle du front (sty-155) se livrent ensemble, sans période où un front d'avant parle à un back end d'après.
- Le développeur de cette story ne change que le repository du back end : le contrat, le code et les tests. Les fichiers de changement du contrat sous les features qui le possèdent, et les lignes de « Évolutions d'interface » de ces features, sont écrits dans le vault par la coordination, avec `agf-architecture`, à la clôture de la vague ; la story ne les écrit pas.
- Le script `ci/contract` du repository n'est pas censé passer sur la branche du développeur, parce qu'il a besoin des fichiers de changement que la coordination fournit à la clôture de la vague ; le critère du contrat est les deux vérifications (`sty-153#c5` et `sty-153#c6`).
- La conversation locale valide son type de connaissance contre les lignes de progression, que sty-154 change (`outcome` à la place de `kpi`) : cette story et sty-154 se livrent ensemble, construites sur une seule branche, pour que ce chemin reste cohérent entre leurs fusions.

## Références

- adr-031 — la clé est une chaîne ouverte validée contre le registre, après un contrôle lexical ; `knowledgeType` est une chaîne ouverte
- adr-004 — un changement de contrat s'écrit dans le dossier `contracts/` de la feature qui le possède, avec les seules sections changées ; la coordination l'écrit à la clôture
- adr-015 — validation des arguments avant tout processus
- sty-149 — le registre de la méthode par vault, lu ici pour valider le type de connaissance
- sty-150 — la clé est valide quand elle correspond au motif d'un type du registre ; le test d'égalité avec l'ancienne constante y disparaît
- sty-154 — les lignes de progression du contrat
- sty-155 — le front envoie les noms de type de la méthode
- prd#d54 — agf-studio n'ajoute aucune logique propre à la méthode
- `agf-studio-back:contracts/openapi.yaml` — la clé des cinq routes et de la reprise, le type de connaissance et ses trois emplois dans l'API v2
- `agf-studio-back:contracts/conversations-v2.json` — le fichier source des contextes v2, identique au fragment de l'API
- `agf-studio-back:src/main/java/fr/bpifrance/agfstudio/domain/runtime/journal/Journal.java` — la forme lexicale est celle de la clé d'artefact (ligne 51) ; le type de connaissance est une liste fermée de dix noms (ligne 52), validée à l'écriture et à la lecture. À l'écriture, la liste devient la règle du critère c3 ; à la lecture, une valeur enregistrée est acceptée telle qu'enregistrée
- `agf-studio-back:src/test/java/fr/bpifrance/agfstudio/contract/OpenApiContractTest.java` — les assertions de motif de clé du contrat

## Décisions

- **d1** · 2026-11-12 · [déclaré] Les listes propres au contrat, dont le type de connaissance et le motif de clé, deviennent des chaînes ouvertes validées contre la méthode (product owner d'agf-studio, 2026-11-11, recommandation acceptée : « Open strings validated against the method »).
  - Raison : Décision du product owner, prise en session le 2026-11-11 (« go » sur la recommandation) ; le texte est dans adr-031.
  - Décidé par : product owner d'agf-studio
- **d2** · 2026-11-12 · [déclaré] Dans l'API v2 des conversations, le contexte d'une conversation porte les noms de type de la méthode, et les conversations déjà enregistrées restent lisibles (product owner d'agf-studio, 2026-11-11, recommandation acceptée : « The method's type names »).
  - Raison : Décision du product owner, prise en session le 2026-11-11 (« go » sur la recommandation) ; elle remplace les dix noms pluriels propres à studio.
  - Décidé par : product owner d'agf-studio
- **d3** · 2026-11-12 · [déclaré] La spécification vit dans des stories du backlog, les fichiers de changement de contrat s'ajoutant sous les features qui les possèdent (product owner d'agf-studio, 2026-11-11, recommandation acceptée : « Backlog stories, change files added under the owning features »).
  - Raison : Décision du product owner, prise en session le 2026-11-11 (« go » sur la recommandation).
  - Décidé par : product owner d'agf-studio
- **d4** · 2026-11-12 · [déclaré] Le contrôle du contrat, ici, veut dire deux vérifications (product owner d'agf-studio, 2026-11-11, recommandation acceptée : « The two checks ») : les tests de contrat du repository dans `ci/unit`, et une comparaison `oasdiff` du contrat d'aujourd'hui avec le nouveau, qui montre exactement les changements prévus et rien d'autre.
  - Raison : Décision du product owner, prise en session le 2026-11-11 (« go » sur la recommandation) ; elle fonde sty-153#c5 et sty-153#c6.
  - Décidé par : product owner d'agf-studio
- **d5** · 2026-11-12 · [hypothèse] Un type de connaissance déjà enregistré dans une conversation sous un ancien nom pluriel (`kpis`, `opportunities`…) est relu et montré tel qu'enregistré ; rien ne migre les conversations enregistrées. Le product owner est à confirmer.
  - Raison : Lecture la plus prudente de la décision du product owner sur les noms de type de la méthode « avec les conversations déjà enregistrées lisibles » : ce qui change le moins pour l'utilisateur.
  - Décidé par : coordination
- **d8** · 2026-11-12 · [hypothèse] La clé du contrat porte le motif lexical `^[a-z][a-z0-9-]{0,127}$`, non l'absence de motif : c'est ce que le back end contrôle avant tout processus. Cette story et celle du front (sty-155) se livrent ensemble, parce que le front d'aujourd'hui envoie encore les anciens noms pluriels que le back end refuse ensuite. Le product owner est à confirmer.
  - Raison : Le motif lexical est le défaut de la conception de l'amélioration (le point sur la clé du contrat) ; la livraison commune est la lecture la plus prudente pour l'utilisateur.
  - Décidé par : coordination
_3 décisions remplacées, voir l'historique._

- **d10** · 2026-11-12 · [hypothèse] Le développeur de la story ne change que le repository du back end (le contrat, le code, les tests). Les fichiers de changement du contrat sous les features qui le possèdent (ftr-003 pour les quatre routes de lecture d'un artefact, ftr-006 pour le graphe, ftr-013 pour la reprise, ftr-015 pour les contextes de l'API v2, ftr-027 pour le type de la conversation locale) et les lignes de « Évolutions d'interface » de ces features sont écrits dans le vault par la coordination, avec agf-architecture, à la clôture de la vague ; leur nature (compatible ou cassante) est décidée à ce moment. À confirmer par le product owner.
  - Raison : Un développeur travaille dans un repository de code et ne peut pas écrire dans le vault ; la skill des tickets n'écrit aucun fichier de contrat, et agf-architecture possède les fichiers du dossier `contracts/` d'une feature.
  - Remplace : sty-153#d7
  - Décidé par : coordination
- **d11** · 2026-11-12 · [hypothèse] Deux genres de conversation, deux ensembles. Conversation durable (API v2) : un nouveau contexte est accepté quand il est à la fois un type de la méthode installée et l'un des dix contextes v2 sous les noms de la méthode (`prd`, `product-glossary`, `architecture`, `design`, `experience`, `opportunity`, `capability`, `requirement`, `feature`, `outcome`) ; `journey` et tout autre type sont refusés avec la réponse d'entrée invalide qui existe déjà. Conversation locale : ce qu'elle accepte ne change pas, le type d'une ligne de progression comme aujourd'hui, avec `outcome` à la place de `kpi` une fois les lignes changées par sty-154 ; `journey` reste accepté et `feature` refusé ; cette story et sty-154 se livrent ensemble. Registre indisponible : l'indisponibilité qui existe déjà, pour les deux. Ces ensembles sont un choix de studio sur ce dont on peut discuter, non du vocabulaire de la méthode. À confirmer par le product owner.
  - Raison : Le journal v2 n'accepte aujourd'hui que dix noms pluriels (dont `features`, sans `journey`), la conversation locale valide contre les lignes de progression (dont `journey`, sans `feature`) : un seul ensemble changerait ce que l'une des deux accepte. Lecture la plus prudente pour l'utilisateur.
  - Remplace : sty-153#d9
  - Décidé par : coordination
- **d12** · 2026-11-12 · Verdict global : bon — relecture indépendante R08 du 2026-11-12 de sty-153, à contexte neuf et en lecture seule, premier tour à 085cec7 (« fix first »), second tour à d0f3992 : aucun constat critique ni élevé ne reste, hors un constat nouveau sur le critère c3 (un seul ensemble de contextes pour les deux genres de conversation). Cette dernière correction de c3, faite à 8dbde0d, n'a pas été relue par le reviewer : elle a été lue par la coordination contre le code (LocalChat lignes 86 et 153, SpaceProgress.TYPES, Journal ligne 52), qui la trouve fidèle. Les six lignes de revue du passage à ready tiennent. Verdict du reviewer, consigné par l'exécution headless depuis la revue R08 ; le niveau « bon » est celui que findings.md donne à « aucun constat critique ou élevé, constats mineurs acceptés ».
  - Raison : Revue R08 : aucun constat de gravité critique ni élevée ; la correction de c3 est lue par la coordination, non par le reviewer (findings.md, verdict « bon »).
  - Décidé par : reviewer
- **d13** · 2026-11-12 · Passage au statut ready confirmé : Le titre dit ce qui existe ou fonctionne une fois la story terminée, et la description tient en une phrase. ; Le champ `requirements` n'est pas vide, ou la description dit pourquoi la story ne concerne que la livraison (migration, drapeau, mise en place). ; Les critères d'acceptation sont cités sous la forme `req-<nnn>#acN` (ils se résolvent dans les requirements liés, aucun n'est copié) ou sont des vérifications propres à la story écrites en Gherkin français ; l'un des deux au moins existe. ; La story est une tranche qu'une seule session peut planifier et terminer, et chaque critère est vérifiable sans avoir écrit le code. ; Chaque hypothèse est tranchée avec l'utilisateur ou gardée comme une décision étiquetée `[hypothèse]`. ; La checklist est validée.
  - Raison : confirmé par reviewer
  - Décidé par : reviewer
- **d14** · 2026-11-12 · Preuve de sty-153 : fusion back `43e9089` (« Merge build/sty-153-contract-opened: contract and rows opened », une seule branche pour sty-153 et sty-154), commits `e752b82`, `85c9d5a`. Critères et tests : req-016#ac1, req-082#ac1 et sty-153#c1 à c6 ont chacun un test nommé ou un contrôle `oasdiff`, listés critère par critère dans le rapport de construction 09-back-contract, section « Criteria and their tests » (par exemple c1 : `OpenApiContractTest.the_six_artifact_keys_carry_the_lexical_pattern_alone` ; c2 : `RuntimeV2ContractTest.the_knowledge_type_of_the_three_context_schemas_is_an_open_string_in_both_files`). Les changements du contrat se limitent à ce que la story nomme : section « oasdiff lists » du même rapport (quinze schémas et quinze chemins modifiés, tous dérivés des éléments nommés ; `oasdiff breaking` : 22 changements, tous ceux que la story nomme). [observé] Vérification `ci/unit` de `main` après la fusion : exit 1, « Tests run: 2123, Failures: 2, Errors: 0, Skipped: 23 », les deux échecs acceptés par le product owner le 2026-11-11 (`LocalEvolutionGitTest.theTokenReachesGitOnlyThroughTheAskpassChannelAndNowhereElse`, car macOS n'a pas de `/proc`, et `AuxiliaryResolutionTest.aHundredConflictingFilesAreReadInPagesWellInsideTheThreeSecondBudget`, dépendant de la machine) et aucun autre ; la vérification n'est donc pas verte. `grep -rn -w "kpi\|kpis" src/main contracts` : 0 ligne. Limite connue : l'aller-retour du journal sur Mongo est marqué `testcontainers` et n'est pas joué par `ci/unit`. Ce que cette clôture ne fait pas (mot de la coordination, non du product owner) : les fichiers de changement du contrat sous les features qui possèdent les interfaces et leurs lignes de « Évolutions d'interface » (sty-153#d10) ne sont pas écrits à cette clôture, car les features restent au product owner (mandat du 2026-11-05) et la nature du changement, compatible ou cassante, est à lui de la décider ; ils lui sont laissés, listés dans le rapport de clôture de la coordination.
  - Raison : Les critères sont vérifiés par les tests nommés du rapport de construction et la revue R09 ; l'écart des deux tests en échec est une exception acceptée par le product owner le 2026-11-11.
  - Décidé par : exécution headless
- **d15** · 2026-11-12 · Verdict global : bon — relecture indépendante R09 du 2026-11-12 de la branche `build/sty-153-contract-opened`, à contexte neuf et en lecture seule, pour sty-153 et sty-154 : verdict de la revue « merge » au premier tour, aucun constat critique ni élevé ; `oasdiff` montre que chaque story change exactement ce qu'elle nomme. Quatre constats mineurs acceptés. Verdict du reviewer, consigné par l'exécution headless depuis la revue R09 ; le niveau « bon » est celui que findings.md donne à « aucun constat critique ou élevé, constats mineurs acceptés », la revue ne le nommant pas elle-même.
  - Raison : Revue R09 : aucun constat de gravité critique ni élevée ; les constats mineurs sont acceptés (findings.md, verdict « bon »).
  - Décidé par : reviewer
- **d16** · 2026-11-12 · Passage au statut done confirmé : Chaque critère cité et chaque vérification propre à la story a été vérifié, ou une exception acceptée est enregistrée dans une décision. ; La story n'est jamais remise au goût d'un template plus récent une fois `done`.
  - Raison : confirmé par reviewer
  - Décidé par : reviewer
- **d17** · 2026-11-12 · Confirmation de sty-153#d11 par le product owner, le 2026-11-12 : la coordination lui a listé six choix pris en son nom pendant la montée de méthode, dont « the conversation contexts keep the method's type names » ; il a répondu « 6. ok for all ». sty-153#d11 est donc confirmée par lui ; l'étiquette [hypothèse] de d11 n'est pas modifiée.
  - Raison : Réponse du product owner en session le 2026-11-12 : « 6. ok for all », rapportée par la coordination.
  - Décidé par : product owner d'agf-studio
- **d18** · 2026-11-12 · Portée de la confirmation sty-153#d17 : le « 6. ok for all » du product owner, le 2026-11-12, couvre l'énoncé qu'on lui a présenté, « the conversation contexts keep the method's type names », c'est-à-dire les dix contextes de la conversation durable sous les noms de type de la méthode. Les autres points de sty-153#d11 (deux genres de conversation et deux ensembles ; `journey` et tout autre type refusés en v2 ; la conversation locale inchangée, `journey` accepté et `feature` refusé ; le registre indisponible) ne lui ont pas été présentés : ils restent la lecture de la coordination, à confirmer par le product owner. Cette décision ne remplace pas sty-153#d17, qui consigne ce qu'il a dit.
  - Raison : sty-153#d17 écrit que sty-153#d11 est confirmée par lui, ce qui dépasse l'énoncé qu'il a reçu.
  - Décidé par : coordination
- **d19** · 2026-11-12 · Confirmation par le product owner, le 2026-11-12, des deux points de sty-153#d11 que sty-153#d18 laissait à confirmer. La coordination lui a demandé : « On sty-153#d11, the two points you have not confirmed (the different sets by kind of conversation; no fallback when the registry is unavailable): » ; parmi trois choix, il a répondu « Confirm both » (décrit ainsi : « They are recorded in the vault as your decision of today, with these words. The behaviour stays as built. »). Premier point, les deux ensembles selon le genre de conversation, comme sty-153#d11 les énonce : la conversation durable (API v2) accepte un contexte quand il est à la fois un type de la méthode installée et l'un des dix contextes v2 sous les noms de la méthode, `journey` et tout autre type étant refusés avec la réponse d'entrée invalide qui existe déjà ; la conversation locale accepte, comme avant, le type d'une ligne de progression, `journey` restant accepté et `feature` refusé. Second point, le registre indisponible : l'indisponibilité qui existe déjà, pour les deux, sans repli permissif. Avec sty-153#d17, tous les points de sty-153#d11 sont confirmés par lui ; l'étiquette de sty-153#d11 n'est pas modifiée.
  - Raison : Réponse du product owner en session le 2026-11-12 : « Confirm both », rapportée par la coordination.
  - Décidé par : product owner d'agf-studio
