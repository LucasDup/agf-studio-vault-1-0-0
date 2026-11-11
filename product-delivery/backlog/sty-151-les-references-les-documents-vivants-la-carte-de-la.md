---
id: sty-151
type: story
title: "Les références, les documents vivants, la carte de la méthode et le type par défaut du front viennent des données de la méthode"
status: draft
template_version: 4
requirements: [req-081, req-016, req-083]
depends_on: [sty-149]
role: builder
repositories: [agf-studio-front]
---

# sty-151 · Les références, les documents vivants, la carte de la méthode et le type par défaut du front viennent des données de la méthode

## Description

Le front reconnaît une référence d'artefact, un document vivant, la place d'un type sur la carte de la méthode et le type choisi par défaut d'après les données que le back end lui envoie déjà, sans liste de préfixes ni de types écrite chez lui (req-081, req-016, req-083).

## Critères d'acceptation

- `req-081#ac1` « Suivre une référence »
- `req-081#ac2` « Suivre une référence à une question »
- `req-081#ac3` « Référence qui ne se résout plus »
- `req-016#ac3` « Un document vivant sans ID »
  La page du document vivant n'écrit pas d'ID, que le document soit l'un des cinq d'aujourd'hui ou non.
- `req-083#ac2` « Comprendre le cycle d'un artefact »

1. **Une référence se reconnaît par le verdict du back end** (`sty-151#c1`)
   **Étant donné** un message de l'agent qui contient une référence dont la clé est `out-001`, un préfixe que le front ne connaissait pas, et que le back end a résolue, et une autre référence dont la clé est `zzz-001` que le back end n'a pas résolue
   **Quand** le message s'affiche
   **Alors** la référence `out-001` est un lien qui ouvre l'artefact dans le panneau central
   **Et** la référence `zzz-001` n'est pas présentée comme un lien
2. **Une clé qui n'a pas la forme lexicale d'une clé n'est jamais un lien** (`sty-151#c2`)
   **Étant donné** une référence que le back end dit résolue, mais dont la clé ne correspond pas à `[a-z][a-z0-9-]{0,127}` (une majuscule, une traversée de chemin, plus de 128 caractères)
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

- À ne pas modifier : la forme de l'identifiant d'entrée d'une référence (`q` ou `d` suivi d'un entier), la résolution d'une question et l'ouverture dans le panneau central (req-081).
- À ne pas modifier : les agents de la rubrique Équipe (ordre, portraits, nom construit depuis le propriétaire d'un type), la couleur des familles et des genres de statut, les libellés des groupes de l'aperçu : la méthode n'envoie pas de quoi les remplacer.
- À ne pas modifier : les lignes et les libellés de la progression, la liste des documents vivants de la page de progression, les types de contexte d'une conversation et le type refusé pour une conversation durable : ils relèvent de la story des lignes de progression, d'une vague suivante.
- Non spécifié ici : la disposition de la carte de la méthode, une présentation propre au front, liée à aucun écart, gardée telle quelle hors `kpi` devenu `outcome` ; un type qu'elle ne connaît pas est placé en colonnes supplémentaires.

## Références

- prd#d54 — agf-studio n'ajoute aucune logique propre à la méthode
- adr-031 — le contrôle d'une clé est celui du back end, contre la méthode installée
- sty-149 — le back end marque comme vivants les types dont la règle d'identifiant est `living` ; le front en dépend
- sty-148 — modèle de nettoyage du vocabulaire de la méthode dans le front
- `agf-studio-front:src/app/conversation/conversation.service.ts` — `validReference`, l'alternation de préfixes à retirer
- `agf-studio-front:src/app/artifacts/artifact-page.component.html` — la liste des cinq documents vivants qui cache l'ID
- `agf-studio-front:src/app/artifacts/method-help-relationships.ts` — la table des places de la carte de la méthode, avec `kpi`
- `agf-studio-front:src/app/artifacts/method-help.component.ts` — le type par défaut `requirement`
- `agf-studio-front:src/app/artifacts/method-help.service.ts` — le modèle des types envoyés, dont `living`

## Décisions

- **d1** · 2026-11-11 · [déclaré] La spécification vit dans des stories du backlog, les fichiers de changement de contrat s'ajoutant sous les features qui les possèdent (product owner d'agf-studio, 2026-11-11, recommandation acceptée : « Des stories du backlog, des fichiers de changement ajoutés sous les features propriétaires »). Cette story est donc au backlog ; elle ne change aucun contrat et ne dépend d'aucune story du back end.
  - Raison : Décision Q14 du product owner, prise en session le 2026-11-11 (« go » sur la recommandation).
  - Décidé par : product owner d'agf-studio
- **d2** · 2026-11-11 · La liste des documents vivants de la page de progression sort de sty-151 : elle va avec la story des lignes de progression de la vague suivante.
  - Raison : Réponse de la coordination à sty-151#q1.
  - Décidé par : coordination
- **d3** · 2026-11-11 · Le champ `living` des types envoyés vient de `id_rule == living` de `ids patterns`, que la projection de l'aide lance déjà, non des mots « (document vivant) » d'un fichier d'aide ; c'est un changement du back end, porté par sty-149, dont sty-151 dépend.
  - Raison : Réponse de la coordination à sty-151#q2.
  - Décidé par : coordination
- **d4** · 2026-11-11 · Tant que les types de la méthode ne sont pas connus, les états d'attente et d'erreur existants des explications de la méthode s'appliquent, et aucun artefact n'est traité comme un document vivant.
  - Raison : Réponse de la coordination à sty-151#q3.
  - Décidé par : coordination
- **d5** · 2026-11-11 · La forme lexicale exigée d'une clé par le front est celle du back end : `[a-z][a-z0-9-]{0,127}`.
  - Raison : Réponse de la coordination à sty-151#q4.
  - Décidé par : coordination
- **d6** · 2026-11-11 · [hypothèse] Le type choisi par défaut sur la page Méthode est le premier type que la réponse envoie, au lieu de `requirement` : un changement visible, que la coordination déduit des décisions du product owner du 2026-11-11 et qu'il peut corriger.
  - Raison : Réponse de la coordination à sty-151#q5.
  - Décidé par : coordination
- **d7** · 2026-11-11 · La table des places de la carte de la méthode est une présentation (où un nœud est dessiné), gardée dans le front et liée à aucun écart ; un type qu'elle ne connaît pas est placé comme aujourd'hui, en colonnes supplémentaires. L'entrée `kpi` part, `outcome` prend sa place.
  - Raison : Réponse de la coordination à sty-151#q6.
  - Décidé par : coordination

## Questions ouvertes
