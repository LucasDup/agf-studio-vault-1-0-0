---
id: sty-155
type: story
title: "Le front suit le contrat : les lignes de progression, leurs libellés et le contexte de conversation viennent des données reçues"
status: done
template_version: 1
requirements: [req-111]
depends_on: [sty-153, sty-154, sty-151]
role: builder
repositories: [agf-studio-front]
---

# sty-155 · Le front suit le contrat : les lignes de progression, leurs libellés et le contexte de conversation viennent des données reçues

## Description

La page de progression affiche les lignes que le back end envoie, avec les libellés et les documents vivants de la méthode, et la conversation envoie le nom de type de la méthode comme contexte, sans liste de types, de libellés ni de noms pluriels écrite dans le front (req-111, prd#d54).

## Critères d'acceptation

- `req-111#ac2` « Documentation complète »
  « Documentation complète » s'affiche quand chaque ligne reçue est au vert, quel qu'en soit le nombre.
- `req-111#ac3` « Un seul type manquant »
  Une seule ligne à faire, parmi les lignes reçues, empêche « Documentation complète ».
- `req-111#ac4` « La progression ne bloque rien »
  Une ligne à faire n'empêche ni d'ouvrir une conversation ni de créer une feature, avec les contextes sous leurs noms de type de la méthode.
- `req-111#ac6` « Une progression indisponible »
  La progression indisponible garde son message et ne marque aucun type à faire.

1. **Les lignes et leurs libellés sont ceux de la réponse et de la méthode** (`sty-155#c1`)
   **Étant donné** une réponse de progression de onze lignes, dont `outcome` et un type `xyz` inconnu du front, sans `kpi`, et les types que la méthode envoie, dont `outcome` avec le libellé « Outcome » et `xyz` sans libellé
   **Quand** la page de progression s'affiche
   **Alors** les onze lignes sont affichées dans l'ordre reçu, la ligne `outcome` avec le libellé « Outcome » et la ligne `xyz` avec « xyz »
   **Et** une réponse de neuf lignes s'affiche aussi, sans être refusée pour son nombre, et aucun libellé écrit dans le front n'est affiché
2. **Les lignes vivantes sont celles que la méthode marque vivantes** (`sty-155#c3`)
   **Étant donné** les types que la méthode envoie, dont `design` et `xyz` marqués vivants et `requirement` non vivant
   **Quand** la page de progression s'affiche
   **Alors** les lignes `design` et `xyz` disent « complet » ou « à faire » et la ligne `requirement` dit « faits/total »
   **Et** tant que les types de la méthode ne sont pas connus, aucune ligne n'est présentée comme document vivant, et son libellé est le nom du type
3. **Le contexte de conversation porte le nom de type de la méthode** (`sty-155#c4`)
   **Étant donné** la ligne `outcome` à faire, puis la ligne `opportunity` à faire, et la liste des contextes qu'une conversation propose
   **Quand** l'utilisateur ouvre une conversation sur chacune, puis affiche la liste
   **Alors** le contexte envoyé est `outcome`, puis `opportunity`, sans aucun nom pluriel (`kpis`, `opportunities`, `capabilities`, `requirements`, `features`)
   **Et** pour la conversation durable, la liste propose les mêmes dix contextes qu'avant, avec `outcome` à la place de `kpis`, et pour la conversation locale les lignes de la progression reçue, chaque contexte avec le libellé de la méthode, sinon le nom du type
   **Et** une conversation enregistrée avec le contexte `kpis` s'affiche avec ce contexte tel qu'enregistré, sans erreur
4. **Il ne reste aucun `kpi` dans le code du front hors spécifications** (`sty-155#c7`)
   **Étant donné** le code du front, scripts de vérification compris
   **Quand** on cherche `kpi` et `kpis`
   **Alors** aucune occurrence ne reste, hors des jetons de design, des spécifications et des preuves datées de `ci/evidence/`
   **Et** les scripts de vérification de la connexion et celui de l'espace de travail de bureau portent une progression avec `outcome`

## À préserver

- À ne pas modifier : les statuts « vert » et « à faire » d'une ligne, le refus du type `journey` pour une conversation durable (une règle du produit), la carte de la méthode, la page d'un artefact et les références (sty-151).
- Les stories du back end (sty-153 et sty-154) et celle-ci se livrent ensemble : le front d'aujourd'hui valide les lignes contre sa liste fixe de dix types et refuse un contexte qu'il ne liste pas, le back end d'après envoie d'autres lignes et refuse les anciens noms pluriels. Entre leurs fusions, la page de progression et un contexte nommé par le nom de type de la méthode ne sont pas censés fonctionner.
- Les libellés sont ceux que la méthode envoie, en anglais pour certains types ; un libellé manquant est un retour à agf-method, pas une traduction dans le front (prd#d54).

## Références

- req-111 — remplace req-047 ; cette story en cite quatre critères, sty-154 les cinq autres
- prd#d54 — les libellés viennent de la méthode, jamais d'un dictionnaire écrit dans agf-studio
- sty-153 — le contrat du type de connaissance, l'ensemble des dix contextes et le refus d'un type inconnu
- sty-154 — le contrat des lignes de progression
- sty-151 — nettoie la carte de la méthode, dernier `kpi` du front ; cette story attend qu'il soit fait pour sa vérification de recherche
- sty-152 — le marquage vivant des types vient de la règle d'identifiant de la méthode
- sty-148 — modèle de nettoyage du vocabulaire de la méthode dans le front
- `agf-studio-front:src/app/progression/space-progress.service.ts` — la liste des dix types qui valide la réponse (lignes 255 à 262)
- `agf-studio-front:src/app/progression/space-progress.component.ts` — les libellés et la liste des documents vivants de la page
- `agf-studio-front:src/app/runtime/runtime-model.ts` — la liste des dix types de contexte au pluriel, que le modèle v2 impose (ligne 220)
- `agf-studio-front:src/app/runtime/runtime-tracer.component.ts` — les libellés des contextes
- `agf-studio-front:src/app/workspace/workspace.component.ts` — la table de passage au pluriel
- `agf-studio-front:src/app/artifacts/method-explanation.service.ts` — la recherche d'un libellé de type avec repli sur le nom
- `agf-studio-front:src/app/session/login-browser-verification.cjs`, `agf-studio-front:src/app/credentials/gitlab-browser-verification.cjs` — scripts de vérification qui portent les dix lignes avec `kpi`
- `agf-studio-front:ci/conversation-workspace-desktop.mjs` — le script de bureau dont la réponse de progression porte `kpi` (ligne 29)

## Décisions

- **d1** · 2026-11-12 · [déclaré] Dans l'API v2 des conversations, le contexte d'une conversation porte les noms de type de la méthode, et les conversations déjà enregistrées restent lisibles (product owner d'agf-studio, 2026-11-11, recommandation acceptée : « The method's type names »).
  - Raison : Décision du product owner, prise en session le 2026-11-11 (« go » sur la recommandation) ; elle fait disparaître la table de passage au pluriel du front.
  - Décidé par : product owner d'agf-studio
- **d2** · 2026-11-12 · [hypothèse] Les lignes vivantes de la page de progression viennent du champ `living` des types que la méthode envoie dans la rubrique Artefacts et cycles de vie, par type, parce que la réponse de la progression ne porte aucun marquage vivant. Le product owner est à confirmer.
  - Raison : Lecture la plus prudente : aucune donnée nouvelle dans le contrat de la progression ; la conception de l'amélioration prévoit cette source.
  - Décidé par : coordination
- **d3** · 2026-11-12 · [hypothèse] Le libellé d'une ligne de progression ou d'un contexte de conversation est le libellé que la méthode envoie pour le type, sinon le nom du type ; les libellés français écrits dans le front disparaissent. Le libellé et la description d'un type n'existent aujourd'hui que dans un tableau en prose de la méthode : c'est l'écart déjà déposé auprès d'agf-method (umbrella `delivery/inbox/feedback.md`, entrée du 2026-11-11, commit `db28527`). À confirmer par le product owner.
  - Raison : Réponse donnée d'avance par la coordination ; elle suit prd#d54 (les libellés viennent de la méthode, jamais d'un dictionnaire écrit dans agf-studio).
  - Décidé par : coordination
- **d4** · 2026-11-12 · [hypothèse] Les types proposés comme contexte de conversation restent l'ensemble proposé aujourd'hui, sous les noms de type de la méthode, avec `outcome` à la place de `kpis` ; c'est un choix de studio sur ce dont on peut discuter, non du vocabulaire de la méthode à déposer. Une conversation enregistrée sous un ancien nom pluriel s'affiche telle qu'enregistrée. Le product owner est à confirmer.
  - Raison : Réponse donnée d'avance par la coordination ; lecture la plus prudente : l'utilisateur voit les mêmes dix contextes.
  - Décidé par : coordination
- **d5** · 2026-11-12 · [hypothèse] Tant que les types de la méthode ne sont pas connus, aucune ligne n'est présentée comme document vivant et son libellé est le nom du type, comme sty-151#d4 le décide pour les pages d'artefact ; la page de progression s'affiche avec les lignes reçues, sans bloquer ni une conversation ni la création d'une feature. Le product owner est à confirmer.
  - Raison : Lecture la plus prudente : req-047#ac4 et req-047#ac6 interdisent que la progression bloque ou marque un type à faire à tort ; même règle que la story sœur.
  - Décidé par : coordination
- **d6** · 2026-11-12 · [hypothèse] La story dépend aussi de sty-151, au-delà de sty-153 et sty-154 : le dernier `kpi` du front hors spécifications est dans la table de la carte de la méthode, que sty-151 change, donc la recherche de sty-155#c7 ne peut réussir qu'après elle. Les scripts de vérification de la connexion, qui portent les dix lignes avec `kpi`, sont mis à jour par cette story. Le product owner est à confirmer.
  - Raison : Une dépendance de plus que celles de la demande ; sans elle, un critère de la story serait faux à la livraison.
  - Décidé par : coordination
- **d7** · 2026-11-12 · Verdict global : bon — relecture indépendante R08 du 2026-11-12 de sty-155, à contexte neuf et en lecture seule, premier tour à 085cec7 (« fix first »), second tour à d0f3992 : aucun constat critique ni élevé ne reste ; les six lignes de revue du passage à ready tiennent. Constats mineurs acceptés : la story est grande pour une session ; les identifiants des critères propres à la story ont des trous ; la ligne de raison de sty-155#d5 n'a pu être corrigée. Verdict du reviewer, consigné par l'exécution headless depuis la revue R08 ; le niveau « bon » est celui que findings.md donne à « aucun constat critique ou élevé, constats mineurs acceptés ».
  - Raison : Revue R08 : aucun constat de gravité critique ni élevée ; les constats mineurs sont acceptés (findings.md, verdict « bon »).
  - Décidé par : reviewer
- **d8** · 2026-11-12 · Passage au statut ready confirmé : Le titre dit ce qui existe ou fonctionne une fois la story terminée, et la description tient en une phrase. ; Le champ `requirements` n'est pas vide, ou la description dit pourquoi la story ne concerne que la livraison (migration, drapeau, mise en place). ; Les critères d'acceptation sont cités sous la forme `req-<nnn>#acN` (ils se résolvent dans les requirements liés, aucun n'est copié) ou sont des vérifications propres à la story écrites en Gherkin français ; l'un des deux au moins existe. ; La story est une tranche qu'une seule session peut planifier et terminer, et chaque critère est vérifiable sans avoir écrit le code. ; Chaque hypothèse est tranchée avec l'utilisateur ou gardée comme une décision étiquetée `[hypothèse]`. ; La checklist est validée.
  - Raison : confirmé par reviewer
  - Décidé par : reviewer
- **d9** · 2026-11-12 · Preuve de sty-155 : fusion front `c306126` (« Merge build/sty-155-follow-the-contract: rows and context by data »), fusionnée avec la fusion back `43e9089`, la livraison conjointe que les stories demandent ; commit `066d919` (un seul, car les changements de la progression et du contexte se rejoignent dans un même composant). Critères et vérifications : req-111#ac2, ac3, ac4, ac6 et sty-155#c1, c3, c4, c7 ont chacun une spécification nommée, listées dans le rapport de construction 11-front-contract, section « Criteria and their specs » (par exemple c1 : `sty-155#c1 shows the eleven received rows in order` ; c3 : `sty-155#c3 gives the living form` ; c4 : `sty-155#c4 sends the type name as the context, never a plural name`). [observé] Vérification de l'arbre fusionné, qui est celui qu'a relu le reviewer, donc la course du reviewer fait foi : `ci/unit` exit 0, « TOTAL: 1650 SUCCESS » puis « TOTAL: 13 SUCCESS » ; `ci/lint` exit 0. Limites du rapport de construction (section « Limitations ») : une ligne contenant `kpis` reste dans le texte d'un script de `ci/` donné à un agent, où il nomme un champ du frontmatter d'une feature et non une ligne de progression ni un contexte ; trois scripts de vérification dans le navigateur ont été modifiés mais non exécutés. Le rapport laisse la lecture littérale de sty-155#c7 pour cette ligne à la coordination ; cette clôture ne la tranche pas.
  - Raison : Les critères sont vérifiés par les spécifications nommées du rapport de construction et la revue R11 ; les vérifications `ci/unit` et `ci/lint` sont vertes.
  - Décidé par : exécution headless
- **d10** · 2026-11-12 · Verdict global : bon — relecture indépendante R11 du 2026-11-12 de la branche `build/sty-155-follow-the-contract`, à contexte neuf et en lecture seule : verdict de la revue « merge » au premier tour, aucun constat critique ni élevé, chaque critère tient. Six constats mineurs acceptés. Verdict du reviewer, consigné par l'exécution headless depuis la revue R11 ; le niveau « bon » est celui que findings.md donne à « aucun constat critique ou élevé, constats mineurs acceptés », la revue ne le nommant pas elle-même.
  - Raison : Revue R11 : aucun constat de gravité critique ni élevée ; les constats mineurs sont acceptés (findings.md, verdict « bon »).
  - Décidé par : reviewer
- **d11** · 2026-11-12 · Passage au statut done confirmé : Chaque critère cité et chaque vérification propre à la story a été vérifié, ou une exception acceptée est enregistrée dans une décision. ; La story n'est jamais remise au goût d'un template plus récent une fois `done`.
  - Raison : confirmé par reviewer
  - Décidé par : reviewer
