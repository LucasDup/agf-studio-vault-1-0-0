---
id: sty-155
type: story
title: "Le front suit le contrat : les lignes de progression, leurs libellés et le contexte de conversation viennent des données reçues"
status: draft
template_version: 4
requirements: [req-047]
depends_on: [sty-153, sty-154, sty-151]
role: builder
repositories: [agf-studio-front]
---

# sty-155 · Le front suit le contrat : les lignes de progression, leurs libellés et le contexte de conversation viennent des données reçues

## Description

La page de progression affiche les lignes que le back end envoie, avec les libellés et les documents vivants de la méthode, et la conversation envoie le nom de type de la méthode comme contexte, sans liste de types, de libellés ni de noms pluriels écrite dans le front (req-047, prd#d54).

## Critères d'acceptation

- `req-047#ac1` « Un compte par type »
  La page garde ses lignes et leur ordre tels que le back end les envoie ; seuls la source de la liste et celle des libellés changent.

1. **Les lignes sont celles de la réponse, quel qu'en soit le nombre** (`sty-155#c1`)
   **Étant donné** une réponse de progression de onze lignes, dont `outcome` et un type `xyz` inconnu du front, sans `kpi`
   **Quand** la page de progression s'affiche
   **Alors** les onze lignes sont affichées dans l'ordre reçu
   **Et** une réponse de neuf lignes s'affiche aussi, sans être refusée pour son nombre
2. **Le libellé d'une ligne est celui de la méthode, sinon le nom du type** (`sty-155#c2`)
   **Étant donné** les types que la méthode envoie, dont `outcome` avec le libellé « Outcome » et `xyz` sans libellé
   **Quand** la page de progression s'affiche
   **Alors** la ligne `outcome` porte le libellé « Outcome » et la ligne `xyz` porte « xyz »
   **Et** aucun libellé écrit dans le front n'est affiché
3. **Les lignes vivantes sont celles que la méthode marque vivantes** (`sty-155#c3`)
   **Étant donné** les types que la méthode envoie, dont `design` et `xyz` marqués vivants et `requirement` non vivant
   **Quand** la page de progression s'affiche
   **Alors** les lignes `design` et `xyz` disent « complet » ou « à faire » et la ligne `requirement` dit « faits/total »
   **Et** tant que les types de la méthode ne sont pas connus, aucune ligne n'est présentée comme document vivant, et son libellé est le nom du type
4. **La conversation envoie le nom de type de la méthode** (`sty-155#c4`)
   **Étant donné** la ligne `outcome` à faire, puis la ligne `opportunity` à faire
   **Quand** l'utilisateur ouvre une conversation sur chacune
   **Alors** le contexte envoyé est `outcome`, puis `opportunity`
   **Et** aucun nom pluriel (`kpis`, `opportunities`, `capabilities`, `requirements`, `features`) n'est plus envoyé
5. **Les contextes proposés restent ceux d'aujourd'hui, sous les noms de la méthode, avec leurs libellés** (`sty-155#c5`)
   **Étant donné** la liste des contextes qu'une conversation propose
   **Quand** elle s'affiche
   **Alors** elle propose les mêmes dix contextes qu'avant, avec `outcome` à la place de `kpis`
   **Et** chaque contexte porte le libellé du type que la méthode envoie, sinon le nom du type
6. **Une conversation enregistrée sous un ancien nom s'affiche telle qu'enregistrée** (`sty-155#c6`)
   **Étant donné** une conversation dont le contexte enregistré est `kpis`, qui n'est pas un type de la méthode
   **Quand** elle s'affiche
   **Alors** son contexte est montré tel qu'enregistré, `kpis`, sans erreur
7. **Il ne reste aucun `kpi` dans le code du front hors spécifications** (`sty-155#c7`)
   **Étant donné** le code du front, scripts de vérification compris
   **Quand** on cherche `kpi` et `kpis`
   **Alors** aucune occurrence ne reste hors des jetons de design et des spécifications
   **Et** les scripts de vérification de la connexion portent une progression avec `outcome`

## Limites

- À ne pas modifier : les statuts « vert » et « à faire » d'une ligne, la progression indisponible qui ne marque aucun type à faire, la progression qui ne bloque ni une conversation ni la création d'une feature (req-047#ac4).
- À ne pas modifier : le refus du type `journey` pour une conversation durable, une règle du produit.
- À ne pas modifier : la carte de la méthode, la page d'un artefact et les références (sty-151).
- Non spécifié ici : le texte de req-047, qui nomme encore « KPI » et « dix types ».
- Les libellés sont ceux que la méthode envoie, en anglais pour certains types ; un libellé manquant est un retour à agf-method, pas une traduction dans le front (prd#d54).

## Références

- prd#d54 — les libellés viennent de la méthode, jamais d'un dictionnaire écrit dans agf-studio
- sty-153 — le contrat du type de connaissance et le refus d'un type inconnu
- sty-154 — le contrat des lignes de progression
- sty-151 — nettoie la carte de la méthode, dernier `kpi` du front ; cette story attend qu'il soit fait pour sa vérification de recherche
- sty-152 — le marquage vivant des types vient de la règle d'identifiant de la méthode
- sty-148 — modèle de nettoyage du vocabulaire de la méthode dans le front
- `agf-studio-front:src/app/progression/space-progress.service.ts` — la liste des dix types qui valide la réponse
- `agf-studio-front:src/app/progression/space-progress.component.ts` — les libellés et la liste des documents vivants de la page
- `agf-studio-front:src/app/runtime/runtime-model.ts` — la liste des dix types de contexte au pluriel
- `agf-studio-front:src/app/runtime/runtime-tracer.component.ts` — les libellés des contextes
- `agf-studio-front:src/app/workspace/workspace.component.ts` — la table de passage au pluriel
- `agf-studio-front:src/app/artifacts/method-explanation.service.ts` — la recherche d'un libellé de type avec repli sur le nom
- `agf-studio-front:src/app/session/login-browser-verification.cjs`, `agf-studio-front:src/app/credentials/gitlab-browser-verification.cjs` — scripts de vérification qui portent les dix lignes avec `kpi`

## Décisions

- **d1** · 2026-11-12 · [déclaré] Dans l'API v2 des conversations, le contexte d'une conversation porte les noms de type de la méthode, et les conversations déjà enregistrées restent lisibles (product owner d'agf-studio, 2026-11-11, recommandation acceptée : « The method's type names »).
  - Raison : Décision du product owner, prise en session le 2026-11-11 (« go » sur la recommandation) ; elle fait disparaître la table de passage au pluriel du front.
  - Décidé par : product owner d'agf-studio
- **d2** · 2026-11-12 · [hypothèse] Les lignes vivantes de la page de progression viennent du champ `living` des types que la méthode envoie dans la rubrique Artefacts et cycles de vie, par type, parce que la réponse de la progression ne porte aucun marquage vivant. Le product owner est à confirmer.
  - Raison : Lecture la plus prudente : aucune donnée nouvelle dans le contrat de la progression ; la conception de l'amélioration prévoit cette source.
  - Décidé par : coordination
- **d3** · 2026-11-12 · [hypothèse] Le libellé d'une ligne de progression ou d'un contexte de conversation est le libellé que la méthode envoie pour le type, sinon le nom du type ; les libellés français écrits dans le front disparaissent. Le manque de libellés français est un retour à agf-method déjà déposé (umbrella `delivery/inbox/feedback.md`, entrée du 2026-11-11, commit `db28527`). Le product owner est à confirmer.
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
