---
id: req-069
type: requirement
title: Afficher les écrans d'un espace dans une coque commune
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

# req-069 · Afficher les écrans d'un espace dans une coque commune

## Requirement

Quand l'utilisateur ouvre un écran d'un espace, le système doit l'afficher sous un bandeau commun qui nomme l'application, l'espace et les écrans de l'espace, dans un contenu centré de largeur bornée.

## Critères d'acceptation

### ac1 · Le bandeau

```gherkin
Étant donné un espace « ABC » dont l'aperçu et la page d'un artefact sont construits
Quand l'utilisateur ouvre l'aperçu de l'espace
Alors un bandeau en tête de l'écran montre le logotype « Agentic Factory » suivi du photon, puis le nom de l'espace « ABC » tel que la route de l'espace le donne, en attendant le trigramme des espaces de `ftr-007`
Et le bandeau montre un lien vers chaque écran de l'espace qui est construit
Et un filet sépare le bandeau du contenu
```

### ac2 · L'écran courant est marqué

```gherkin
Étant donné le bandeau d'un espace
Quand l'utilisateur est sur l'aperçu de l'espace
Alors le lien de l'aperçu est souligné et en `ink`, et les autres liens sont en `navy` sans soulignement
```

### ac3 · Un contenu centré et borné

```gherkin
Étant donné une fenêtre de 1440 px de large
Quand un écran de l'espace s'affiche
Alors le contenu occupe au plus 1200 px de large et est centré dans la fenêtre
Et aucun élément du contenu ne touche le bord de la fenêtre
```

### ac4 · Le bandeau reste en place d'un écran à l'autre

```gherkin
Étant donné l'aperçu d'un espace ouvert
Quand l'utilisateur ouvre la page d'un artefact par la liste, puis revient à l'aperçu par le bandeau
Alors la page n'est pas rechargée et le bandeau n'est ni retiré ni redessiné
```

## Sources

- Retour du product owner sur l'interface et audit de l'interface construite, 2026-10-23 (`src-009`) [déclaré] [observé]
- Design : « Mise en page et espacements », cp12, `design#d13` [hypothèse] ; experience : « Navigation de l'espace » et règle « Pas de rechargement dans un espace » [hypothèse]

## Hors périmètre

- La progression de l'espace dans le bandeau (`req-047`) : elle s'y ajoute quand sa feature la livre.
- Les liens vers les écrans qui ne sont pas construits (journal, graphe, conversation) : leur feature les ajoute au bandeau.
- L'ouverture de l'espace et son message d'erreur : `req-028`.

## Décisions

- **d1** · 2026-10-23 · Verdict global : bon (revue du code, tour 1, run code-reviewer-fdd21477) : Réussi : aucun blocker ni major, 1 minor (startWith redondant avec initialValue dans le signal de l'espace). Le bandeau de cp12 (logotype et photon, espace en label, liens navy, lien courant en ink souligné, filet line, contenu de 1200 px centré) se retrouve sur les cinq captures, et aucune faille de sécurité n'a été relevée.
  - Raison : If `replaces` is set, the replaced requirement becomes `retired` in the same change. | If `provenance.verified` is false, the requirement stays flagged as unverified until confirmed.
  - Décidé par : reviewer
- **d2** · 2026-10-23 · Passage au statut active confirmé : Si `replaces` est renseigné, le requirement remplacé devient `retired` dans le même changement. ; Si `provenance.verified` est false, le requirement reste signalé comme non vérifiée jusqu'à confirmation.
  - Raison : confirmé par reviewer
  - Décidé par : reviewer
