---
id: sty-151
type: story
title: "Les références, les documents vivants, la carte de la méthode et le type par défaut du front viennent des données de la méthode"
status: draft
template_version: 4
requirements: [req-081, req-016, req-083]
depends_on: []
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
   **Étant donné** une référence que le back end dit résolue, mais dont la clé comporte une majuscule ou une traversée de chemin
   **Quand** le message s'affiche
   **Alors** elle n'est pas présentée comme un lien
3. **Un document vivant est reconnu par son type** (`sty-151#c3`)
   **Étant donné** les types que la méthode envoie dans la rubrique Artefacts et cycles de vie, dont `design` et un type `xyz` marqués vivants, et `requirement` non vivant
   **Quand** la page d'un artefact de type `design`, puis de type `xyz`, puis de type `requirement` s'affiche
   **Alors** les pages de `design` et de `xyz` n'écrivent pas d'ID
   **Et** la page de `requirement` écrit son ID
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
- À ne pas modifier : les lignes et les libellés de la progression, les types de contexte d'une conversation et le type refusé pour une conversation durable : ils relèvent d'une autre story du front.
- Non spécifié ici : la disposition de la carte de la méthode (table de présentation propre au front, gardée telle quelle hors `kpi` devenu `outcome`).

## Références

- prd#d54 — agf-studio n'ajoute aucune logique propre à la méthode
- adr-031 — le contrôle d'une clé est celui du back end, contre la méthode installée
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

## Questions ouvertes

- **q1** · 2026-11-11 · open · La liste des documents vivants de la page de progression (`space-progress.component.ts`, cinq noms) est-elle dans sty-151 ou dans la story des lignes de progression (la suivante pour le front) ? Le plan de la coordination parle « des listes de documents vivants » pour sty-151, mais cette liste est dans le composant que l'autre story réécrit, et les deux stories se marcheraient dessus ; sty-151 ne traite que la page d'un artefact.
  - Posée par : exécution headless
  - Responsable : analyst
  - Bloquante : oui
- **q2** · 2026-11-11 · open · Le champ `living` des types que le back end envoie est-il juste pour les documents vivants de la 0.14.0 ? Le back end le déduit de la mention « (document vivant) » dans l'aide de la méthode (`MethodHelpProjection`), non d'une sortie structurée, et le plan note qu'il n'a pas été vérifié sur une réponse réelle. sty-151#c3 repose sur ce champ.
  - Posée par : exécution headless
  - Responsable : architect
  - Bloquante : oui
- **q3** · 2026-11-11 · open · Que fait la page d'un artefact quand les types de la méthode ne sont pas chargés (indisponibles ou en attente) : elle écrit l'ID de chaque artefact, ou elle le cache d'après une autre règle ? Aujourd'hui la liste écrite dans le front tranche sans attendre le réseau ; sty-151#c3 ne dit que le cas où les types sont chargés.
  - Posée par : exécution headless
  - Responsable : analyst
  - Bloquante : non
- **q4** · 2026-11-11 · open · Quelle forme lexicale le front exige-t-il d'une clé avant de la montrer comme lien (sty-151#c2) ? Le plan dit « un contrôle lexical » et garde l'identifiant d'entrée `q` ou `d` ; le back end emploie `[a-z][a-z0-9-]{0,127}` (adr-031). Le front doit-il reprendre exactement cette forme ?
  - Posée par : exécution headless
  - Responsable : architect
  - Bloquante : non
- **q5** · 2026-11-11 · open · Le type choisi par défaut change-t-il pour l'utilisateur ? Aujourd'hui `requirement` est sélectionné s'il est dans la liste, sinon le premier type ; avec sty-151#c5 le premier type l'est toujours, et `requirement` ne l'est plus quand la méthode l'envoie après un autre. Le plan dit « le premier type, déjà le repli », sans dire que l'ordre d'affichage compte. À confirmer, avec l'ordre des types dans la réponse de la 0.14.0.
  - Posée par : exécution headless
  - Responsable : product
  - Bloquante : non
- **q6** · 2026-11-11 · open · La table des places de la carte de la méthode (`kpi` devient `outcome`, le reste inchangé) est une présentation propre au front, gardée telle quelle selon le plan : à quel écart déposé auprès d'agf-method est-elle liée, comme D3 l'exige pour une valeur provisoire ? Aucune des deux entrées de l'inbox de l'umbrella citées pour cette vague (les deux ensembles de types sur la ligne de commande, la définition de l'avancement) ni celles du libellé d'un type et du profil d'un agent ne la nomme.
  - Posée par : exécution headless
  - Responsable : product
  - Bloquante : non
