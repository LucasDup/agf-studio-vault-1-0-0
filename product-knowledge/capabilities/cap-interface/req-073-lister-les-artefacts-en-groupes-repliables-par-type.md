---
id: req-073
type: requirement
title: Lister les artefacts en groupes repliables par type
status: active
template_version: 1
kind: functional
provenance: null
slice: null
opportunities: []
features: [ftr-010]
replaces: null
adrs: []
---

# req-073 · Lister les artefacts en groupes repliables par type

## Requirement

Quand l'utilisateur ouvre l'aperçu d'un espace, le système doit lister les artefacts en un groupe repliable par type, replié à l'ouverture, dont chaque ligne montre le type, le titre, l'ID, la pastille de statut et le fichier source.

## Critères d'acceptation

### ac1 · Les groupes sont repliés à l'ouverture

```gherkin
Étant donné un espace de 308 artefacts répartis en 18 types
Quand l'aperçu s'affiche
Alors la liste montre 18 en-têtes de groupe, chacun avec le nom de son type et son nombre d'artefacts
Et aucune ligne d'artefact n'est visible
Et une phrase au-dessus des groupes écrit « 308 artefacts »
```

### ac2 · Ouvrir et replier un groupe

```gherkin
Étant donné l'en-tête du groupe `story`, replié
Quand l'utilisateur le clique, ou l'atteint au clavier et appuie sur Entrée ou sur Espace
Alors les lignes du groupe apparaissent, classées par titre, et l'en-tête annonce qu'il est ouvert au lecteur d'écran
Et le même geste sur l'en-tête replie le groupe
```

### ac3 · Une ligne d'artefact

```gherkin
Étant donné un groupe ouvert
Quand une ligne s'affiche
Alors le type est en capitales `ink-muted`, le titre en `body-strong` sans soulignement, l'ID en JetBrains Mono, et la pastille de statut est à droite de la même ligne
Et le chemin du fichier source est sous le titre, en `ink-muted`
```

### ac4 · Survol et focus d'une ligne

```gherkin
Étant donné un groupe ouvert
Quand le pointeur survole une ligne, ou le clavier l'atteint
Alors la ligne prend un fond `surface`
Et le titre est souligné au survol
```

### ac5 · Un statut choisi réduit la liste

```gherkin
Étant donné le statut `ready` choisi dans l'aperçu, que portent des artefacts de deux types sur 18
Quand la liste s'affiche
Alors elle montre deux groupes, ouverts, qui ne contiennent que des artefacts au statut `ready`
Et la phrase au-dessus des groupes écrit le nombre d'artefacts listés
```

## Sources

- Retour du product owner sur l'interface et audit de l'interface construite, 2026-10-23 (`src-009`) [observé] : 308 lignes sur 21 934 px à 1440 px, sans titre de section
- Design : cp3, cp30, `design#d12` [hypothèse] ; experience : « Ligne d'artefact », `experience#d18` [hypothèse]

## Hors périmètre

- La liste elle-même, son tri et son contenu : `req-015` ; l'ouverture d'un artefact depuis une ligne : `req-016` ; le chemin du fichier source : `req-019`.
- Un tri, une recherche ou une pagination des artefacts : aucune n'est décrite (`experience#d18`).

## Décisions

- **d1** · 2026-10-23 · Verdict global : bon (revue du code, tour 1, run code-reviewer-87829fba) : Réussi : aucun blocker ni major ; 3 minors (choix d'ouverture gardés d'un statut à l'autre, aria-controls vers un id absent quand le groupe est replié, test « survol » qui ne vérifie ni survol ni fond). Les huit captures sont conformes à cp3 et à experience#d18 ; les écarts possibles à cp30 (chevron, graisse du type) ne fondent aucun retour car cp30 est une [hypothèse].
  - Raison : If `replaces` is set, the replaced requirement becomes `retired` in the same change. | If `provenance.verified` is false, the requirement stays flagged as unverified until confirmed.
  - Décidé par : reviewer
- **d2** · 2026-10-23 · Passage au statut active confirmé : Si `replaces` est renseigné, le requirement remplacé devient `retired` dans le même changement. ; Si `provenance.verified` est false, le requirement reste signalé comme non vérifiée jusqu'à confirmation.
  - Raison : confirmé par reviewer
  - Décidé par : reviewer
