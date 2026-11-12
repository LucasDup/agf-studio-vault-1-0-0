---
id: sty-151
type: story
title: "Les références, les documents vivants, la carte de la méthode et le type par défaut du front viennent des données de la méthode"
status: done
template_version: 4
requirements: [req-081, req-016, req-083]
depends_on: [sty-152]
role: builder
repositories: [agf-studio-front]
---

# sty-151 · Les références, les documents vivants, la carte de la méthode et le type par défaut du front viennent des données de la méthode

## Description

Le front reconnaît une référence d'artefact, un document vivant, la place d'un type sur la carte de la méthode et le type choisi par défaut d'après les données que le back end lui envoie déjà, sans liste de préfixes ni de types écrite chez lui (req-081, req-016, req-083).

## Critères d'acceptation

- `req-081#ac1` « Suivre une référence »
  La référence d'un artefact dont le préfixe n'est plus écrit dans le front reste un lien.
- `req-016#ac3` « Un document vivant sans ID »
  La page du document vivant n'écrit pas d'ID, que le document soit l'un des cinq d'aujourd'hui ou non.
- `req-083#ac2` « Comprendre le cycle d'un artefact »
  Le type affiché d'abord change ; les statuts et les transitions expliqués restent ceux de la méthode.

1. **Une référence se reconnaît par le verdict du back end** (`sty-151#c1`)
   **Étant donné** un message reçu du back end dont une référence porte la clé `out-001`, un préfixe que le front ne connaissait pas, avec le verdict « résolue », et une autre dont la clé est `zzz-001` avec le verdict « non résolue »
   **Quand** le message s'affiche
   **Alors** la référence `out-001` est un lien qui ouvre l'artefact dans le panneau central
   **Et** la référence `zzz-001` n'est pas présentée comme un lien
2. **Une clé qui n'a pas la forme lexicale d'une clé n'est jamais un lien** (`sty-151#c2`)
   **Étant donné** une référence reçue avec le verdict « résolue », mais dont la clé ne correspond pas à `[a-z][a-z0-9-]{0,127}` (une majuscule, une traversée de chemin, plus de 128 caractères)
   **Quand** le message s'affiche
   **Alors** elle n'est pas présentée comme un lien
3. **Un document vivant est reconnu par son type** (`sty-151#c3`)
   **Étant donné** les types que la méthode envoie dans la rubrique Artefacts et cycles de vie, dont `design` et un type `xyz` marqués vivants, et `requirement` non vivant
   **Quand** la page d'un artefact de type `design`, puis de type `xyz`, puis de type `requirement` s'affiche
   **Alors** les pages de `design` et de `xyz` n'écrivent pas d'ID
   **Et** la page de `requirement` écrit son ID
   **Et** tant que les types de la méthode ne sont pas connus, la page n'écrit l'ID d'aucun artefact comme celui d'un document vivant, et les états d'attente et d'erreur des explications de la méthode s'appliquent
4. **La carte de la méthode place `outcome` et ne perd aucun type** (`sty-151#c4`)
   **Étant donné** les types que la méthode envoie, dont `outcome` et un type `xyz` que la table de disposition du front ne nomme pas
   **Quand** la carte de la méthode s'affiche
   **Alors** `outcome` est placé là où `kpi` l'était
   **Et** `xyz` est placé dans une colonne supplémentaire
   **Et** aucun type envoyé n'est omis et `kpi` n'apparaît pas
5. **Le type par défaut est le premier type envoyé** (`sty-151#c5`)
   **Étant donné** les types que la méthode envoie, dans l'ordre `bug` puis `requirement`
   **Quand** la rubrique Artefacts et cycles de vie s'ouvre sans type choisi
   **Alors** le premier type envoyé, `bug`, est sélectionné
   **Et** le front ne nomme aucun type par défaut

## Limites

- À ne pas modifier : la forme de l'identifiant d'entrée d'une référence (`q` ou `d` suivi d'un entier), la résolution d'une question et l'ouverture dans le panneau central.
- À ne pas modifier : les agents de la rubrique Équipe (ordre, portraits, nom construit depuis le propriétaire d'un type), la couleur des familles et des genres de statut, les libellés des groupes de l'aperçu : la méthode n'envoie pas de quoi les remplacer.
- À ne pas modifier : les lignes et les libellés de la progression, la liste des documents vivants de la page de progression, les types de contexte d'une conversation et le type refusé pour une conversation durable : ils relèvent de la story des lignes de progression, d'une vague suivante.
- Non spécifié ici : la disposition de la carte de la méthode, une présentation propre au front, gardée telle quelle hors `kpi` devenu `outcome` ; un type qu'elle ne connaît pas est placé en colonnes supplémentaires.

## Références

- prd#d54 — agf-studio n'ajoute aucune logique propre à la méthode
- adr-031 — le contrôle d'une clé est celui du back end, contre la méthode installée
- sty-152 — le back end marque comme vivants les types dont la règle d'identifiant est `living` ; le front en dépend pour `sty-151#c3`
- sty-148 — modèle de nettoyage du vocabulaire de la méthode dans le front
- `agf-studio-front:src/app/conversation/conversation.service.ts` — `validReference`, l'alternation de préfixes à retirer
- `agf-studio-front:src/app/artifacts/artifact-page.component.html` — la liste des cinq documents vivants qui cache l'ID
- `agf-studio-front:src/app/artifacts/method-help-relationships.ts` — la table des places de la carte de la méthode, avec `kpi`
- `agf-studio-front:src/app/artifacts/method-help.component.ts` — le type par défaut `requirement`
- `agf-studio-front:src/app/artifacts/method-help.service.ts` — le modèle des types envoyés, dont `living`

## Décisions

- **d1** · 2026-11-11 · [déclaré] La spécification vit dans des stories du backlog, les fichiers de changement de contrat s'ajoutant sous les features qui les possèdent (product owner d'agf-studio, 2026-11-11, recommandation acceptée : « Des stories du backlog, des fichiers de changement ajoutés sous les features propriétaires »).
  - Raison : Décision Q14 du product owner, prise en session le 2026-11-11 (« go » sur la recommandation).
  - Décidé par : product owner d'agf-studio
- **d2** · 2026-11-11 · La liste des documents vivants de la page de progression sort de sty-151 : elle va avec la story des lignes de progression de la vague suivante.
  - Raison : Réponse de la coordination à sty-151#q1.
  - Décidé par : coordination
- **d3** · 2026-11-11 · Le champ `living` des types envoyés vient de la règle d'identifiant `living` de la méthode, non des mots « (document vivant) » d'un fichier d'aide ; c'est un changement du back end, porté par sty-152, dont sty-151 dépend pour sa vérification de bout en bout.
  - Raison : Réponse de la coordination à sty-151#q2.
  - Décidé par : coordination
- **d4** · 2026-11-11 · Tant que les types de la méthode ne sont pas connus, les états d'attente et d'erreur existants des explications de la méthode s'appliquent, et aucun artefact n'est traité comme un document vivant.
  - Raison : Réponse de la coordination à sty-151#q3.
  - Décidé par : coordination
- **d5** · 2026-11-11 · [hypothèse] La forme lexicale exigée d'une clé par le front est celle du back end : `[a-z][a-z0-9-]{0,127}`, une borne propre à studio.
  - Raison : Réponse de la coordination à sty-151#q4.
  - Décidé par : coordination
- **d6** · 2026-11-11 · [hypothèse] Le type choisi par défaut sur la page Méthode est le premier type que la réponse envoie, au lieu de `requirement` : un changement visible, que la coordination déduit des décisions du product owner du 2026-11-11 et qu'il peut corriger.
  - Raison : Réponse de la coordination à sty-151#q5.
  - Décidé par : coordination
- **d8** · 2026-11-11 · Cette story est au backlog et ne change aucun contrat. Elle a pour prérequis sty-152 pour le marquage vivant ; son critère sur les références (sty-151#c1) se vérifie dans le front, contre le verdict reçu du back end, sans story du back end.
  - Raison : Application de la décision sur le lieu de la spécification (sty-151#d1) à cette story, par la coordination.
  - Décidé par : coordination
- **d9** · 2026-11-11 · [déclaré] La table des places de la carte de la méthode reste une présentation (product owner d'agf-studio, 2026-11-11, option choisie : « Keep it as presentation ») : elle reste dans le front, indexée par le nom du type, avec `outcome` à la place de `kpi` ; un type inconnu est toujours dessiné, dans une colonne supplémentaire ; c'est la seule liste détenue par studio qui ne soit liée à aucun écart de la méthode.
  - Raison : Réponse du product owner, en session le 2026-11-11, au point laissé pour lui par la revue ; remplace l'hypothèse de la coordination.
  - Remplace : sty-151#d7
  - Décidé par : product owner d'agf-studio
_1 décision remplacée, voir l'historique._

- **d10** · 2026-11-11 · Verdict global : bon — relecture indépendante R03a du 2026-11-11 de sty-151, à contexte neuf et en lecture seule, second tour à c0b1c7e après « fix first » à 250c72f : aucun constat critique ni élevé ne reste ; les six lignes de revue du passage à ready tiennent. Note mineure : sty-151#d5 non étiquetée, corrigée en [hypothèse] après la revue. Verdict du reviewer, consigné par l'exécution headless depuis la revue R03a ; le niveau « bon » est celui que findings.md donne à ces constats, la revue ne nommant pas le niveau de la story.
  - Raison : Revue R03a : aucun constat de gravité critique ni élevée ; les constats mineurs sont acceptés (findings.md, verdict « bon »).
  - Décidé par : reviewer
- **d11** · 2026-11-11 · Passage au statut ready confirmé : Le titre dit ce qui existe ou fonctionne une fois la story terminée, et la description tient en une phrase. ; Le champ `requirements` n'est pas vide, ou la description dit pourquoi la story ne concerne que la livraison (migration, drapeau, mise en place). ; Les critères d'acceptation sont cités sous la forme `req-<nnn>#acN` (ils se résolvent dans les requirements liés, aucun n'est copié) ou sont des vérifications propres à la story écrites en Gherkin français ; l'un des deux au moins existe. ; La story est une tranche qu'une seule session peut planifier et terminer, et chaque critère est vérifiable sans avoir écrit le code. ; Chaque hypothèse est tranchée avec l'utilisateur ou gardée comme une décision étiquetée `[hypothèse]`. ; La checklist est validée.
  - Raison : confirmé par reviewer
  - Décidé par : reviewer
- **d12** · 2026-11-12 · Preuve de sty-151 : fusion front `c23ae6f` (« Merge build/sty-151-vocabulary-from-payloads: types from payloads ») sur `main` d'agf-studio-front, commit `b8ed703`. Portes sur `main` après la fusion : `ci/unit` sortie 0, « TOTAL: 1629 SUCCESS » puis « TOTAL: 13 SUCCESS » ; `ci/lint` sortie 0, « lint: no new violations ». Critères et specs, par référence au rapport de construction 06-front-vocabulary, « Criteria and their specs » : sty-151#c1 et sty-151#c2 (side-chat.component.spec.ts), sty-151#c3 (artifact-page.component.spec.ts), sty-151#c4 (method-help-relationships.spec.ts) et sty-151#c5 (method-help.component.spec.ts) ont chacun une spec nommée ; req-081#ac1, req-016#ac3 et req-083#ac2 sont tenus par ces mêmes specs. Mutation : avec l'ancienne expression de préfixe remise dans `validReference`, `TOTAL: 2 FAILED, 51 SUCCESS` (sortie 1) ; rétablie, `TOTAL: 53 SUCCESS`. [observé] Limite déclarée par le constructeur : la carte de la méthode ne dessine toujours que les types non vivants, comme avant ; sty-151#c4 (« aucun type omis ») est prouvé pour ces types.
  - Raison : Les critères sont vérifiés par les specs nommées, les portes de la fusion et la revue R06 ; la limite déclarée est celle du rapport de construction.
  - Décidé par : exécution headless
- **d13** · 2026-11-12 · Verdict global : bon — relecture indépendante R06 du 2026-11-11 de la branche `build/sty-151-vocabulary-from-payloads`, à contexte neuf et en lecture seule : verdict « merge » dès le premier tour, ni P0 ni P1 ; deux constats P2 acceptés. Verdict du reviewer, consigné par l'exécution headless depuis la revue R06 ; le niveau « bon » est celui que findings.md donne à ces constats, la revue ne le nommant pas elle-même.
  - Raison : Revue R06 : aucun constat critique ni élevé ; les constats P2 sont acceptés (findings.md, verdict « bon »).
  - Décidé par : reviewer
- **d14** · 2026-11-12 · Passage au statut done confirmé : Chaque critère cité et chaque vérification propre à la story a été vérifié, ou une exception acceptée est enregistrée dans une décision. ; La story n'est jamais remise au goût d'un template plus récent une fois `done`.
  - Raison : confirmé par reviewer
  - Décidé par : reviewer
- **d15** · 2026-11-12 · Confirmation de sty-151#q5 (réponse sty-151#d6) par le product owner, le 2026-11-12 : la coordination lui a listé six choix pris en son nom pendant la montée de méthode, dont « the Méthode page's default type is the first one sent » ; il a répondu « 6. ok for all ». La réponse sty-151#d6 à sty-151#q5 est donc confirmée par lui ; l'étiquette [hypothèse] de d6 n'est pas modifiée.
  - Raison : Réponse du product owner en session le 2026-11-12 : « 6. ok for all », rapportée par la coordination.
  - Décidé par : product owner d'agf-studio

## Questions ouvertes
