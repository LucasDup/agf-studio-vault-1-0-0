---
id: req-068
type: requirement
title: Afficher chaque écran avec les tokens et les trois polices du design
status: active
template_version: 4
kind: functional
provenance: null
slice: null
opportunities: []
features: [ftr-010]
replaces: null
adrs:
  - adr-001
---

# req-068 · Afficher chaque écran avec les tokens et les trois polices du design

## Requirement

Quand le système affiche un écran, il doit l'écrire avec les tokens et les trois polices du design, sans valeur de couleur, de police, d'espacement ni de rayon écrite hors du fichier de tokens.

## Critères d'acceptation

### ac1 · Les trois polices, servies par l'application

```gherkin
Étant donné un écran de l'application ouvert dans un navigateur sans accès à internet autre que l'application
Quand l'écran s'affiche
Alors le texte courant est en Hanken Grotesk, les titres `h1` et `h2` en Bricolage Grotesque, et les ID, les libellés et les nombres en JetBrains Mono
Et aucune de ces polices n'est demandée à un autre domaine que celui de l'application
```

### ac2 · Les styles de texte du design

```gherkin
Étant donné un écran qui montre un titre `h1`, un titre `h2`, un paragraphe et un libellé de pastille
Quand l'écran s'affiche
Alors le `h1` est en 32 px et en graisse 600, le `h2` en 22 px et en graisse 600, le paragraphe en 16 px sur un interlignage de 1,5, et le libellé en 12 px, en capitales
Et le texte est en `ink` sur un fond `background`
```

### ac3 · Aucune valeur en dur hors du fichier de tokens

```gherkin
Étant donné un écran affiché et le fichier de tokens du front
Quand on change dans ce fichier la valeur de `ink`, puis celle de `space-md`, et que l'écran est rechargé
Alors tout le texte de l'écran qui est en `ink` change de couleur, et tout écart de 16 px entre éléments liés change de taille
Et aucune couleur, police ni taille de texte de l'écran ne reste à sa valeur d'origine sans être un token
```

### ac4 · Un titre d'onglet par écran

```gherkin
Étant donné l'écran de la page d'un artefact et l'écran de son historique
Quand l'utilisateur ouvre l'un puis l'autre
Alors le titre de l'onglet nomme chaque écran, et n'est pas le même sur les deux
Et la langue de la page est « fr »
```

### ac5 · Un seul anneau de focus

```gherkin
Étant donné un lien, un bouton et un bouton marqué pressé
Quand l'utilisateur les atteint un à un au clavier
Alors chacun porte le même anneau de 2 px en `navy`, décalé de 2 px
Et l'anneau reste visible sur le bouton pressé
```

## Sources

- Retour du product owner sur l'interface et audit de l'interface construite, 2026-10-23 (`src-009`) [déclaré] [observé]
- Design : « Typographie », « Mise en page et espacements », « Élévation et profondeur », `design#d10`, `design#d11` [hypothèse]

## Hors périmètre

- Les composants eux-mêmes (pastille, coque, états) : `req-070`, `req-069`, `req-071`.
- L'accessibilité au sens de WCAG : `req-038`.

## Décisions

- **d1** · 2026-10-23 · Revue du code : passed au tour 1 (run code-reviewer-3a0a51aa) : Réussi : aucun blocker ni major. Le diff applique req-068#ac1 à ac5 : les tokens, les trois polices servies en local, les titres d'onglet et l'anneau de focus unique sont conformes au design sur les 10 captures. Restent 4 minors : le libellé de tuile n'a pas le style label, le jeton on-ink n'est pas utilisé, un jeton timeline-pad est inventé, et le test de focus est faible.
  - Raison : If `replaces` is set, the replaced requirement becomes `retired` in the same change. | If `provenance.verified` is false, the requirement stays flagged as unverified until confirmed.
  - Décidé par : reviewer
- **d2** · 2026-10-23 · Passage au statut active confirmé : Si `replaces` est renseigné, le requirement remplacé devient `retired` dans le même changement. ; Si `provenance.verified` est false, le requirement reste signalé comme non vérifiée jusqu'à confirmation.
  - Raison : confirmé par reviewer
  - Décidé par : reviewer
