---
id: req-025
type: requirement
title: Montrer le diff en ligne entre deux versions d'un artefact
status: active
template_version: 1
kind: functional
provenance: null
slice: null
opportunities:
  - opp-016
features:
  - ftr-003
replaces: null
adrs: []
---

# req-025 · Montrer le diff en ligne entre deux versions d'un artefact

## Requirement

Quand l'utilisateur choisit deux versions d'un artefact dans la liste des modifications de cet artefact (voir `req-024`), le système doit afficher leur diff en ligne, avec les passages ajoutés et retirés visibles dans le texte de l'artefact.
Si les deux versions ont le même contenu, alors le système doit dire qu'il n'y a aucune différence.

## Critères d'acceptation

### ac1 · Les passages ajoutés et retirés se voient

```gherkin
Étant donné une version 1 qui contient la phrase « Le délai est de 5 jours. » et une version 2 qui contient « Le délai est de 3 jours. »
Quand l'utilisateur choisit ces deux versions
Alors le texte montre « 5 » marqué comme retiré et « 3 » marqué comme ajouté, dans la même phrase
```

### ac2 · Lisible sans la couleur seule, sans syntaxe technique

```gherkin
Étant donné deux versions d'un artefact qui diffèrent
Quand l'utilisateur affiche leur diff en ligne
Alors un passage retiré se distingue d'un passage ajouté autrement que par la couleur, par une marque ou un traitement du texte tel qu'un barré
Et aucune ligne `@@`, `+++` ou `---` de la syntaxe d'un diff n'est visible
```

### ac3 · Deux versions identiques

```gherkin
Étant donné deux versions d'un artefact qui ont le même contenu
Quand l'utilisateur choisit ces deux versions
Alors le système dit qu'il n'y a aucune différence
```

### ac4 · Un changement de statut

```gherkin
Étant donné une version 1 dont le frontmatter porte `status: draft` et une version 2 dont le frontmatter porte `status: active`
Quand l'utilisateur choisit ces deux versions
Alors le changement de statut s'affiche sous la forme de deux pastilles de statut, « draft » puis « active »
Et aucune ligne `status: draft` ni `status: active` du YAML n'est visible
```

### ac5 · La première version

```gherkin
Étant donné un artefact dont la liste des modifications ne contient qu'une seule version, sans version antérieure
Quand l'utilisateur choisit cette version
Alors le système dit qu'il s'agit de la première version de l'artefact
```

## Hors périmètre

- La marque visuelle exacte de l'ajout et du retrait : le design la choisit (`design#q13`).
- Restaurer une version : agf-studio est une vue en lecture.
- Pour la première version, le système dit que c'est la première version ; afficher tout le texte comme ajouté est l'autre choix, que le design ou l'experience peut préférer `[hypothèse]`.

## Décisions

- **d1** · 2026-10-21 · [déclaré] (product owner d'agf-studio, 2026-10-21) Un changement du frontmatter autre que le statut n'apparaît pas dans le diff de req-025 pour ftr-003 ; il viendra avec un requirement ultérieur. Seul le changement de statut se montre, en deux pastilles (ac4), et le corps se montre en segments ajoutés et retirés (ac1).
  - Raison : Réponse du product owner à ftr-003#q1 : la façon dont un changement de frontmatter autre que le statut s'affiche dans le diff n'est pas décidée, et req-025#ac4 ne couvre que le statut. La question de ftr-003 est répondue par le coordinateur à partir de cette décision.
  - Décidé par : coordinateur (délégation du product owner, 2026-10-21)
- **d2** · 2026-10-22 · Revue du code : passed au tour 2 (run code-reviewer-1c310208) : Réussi. Retours du tour 1 : F1 corrigé, F2 corrigé, F3 non corrigé (il reste mineur). Un seul retour nouveau, mineur : l'historique compare l'arbre entier de chaque commit à celui de son parent pour suivre les renommages, ce qui coûte cher.
  - Raison : If `replaces` is set, the replaced requirement becomes `retired` in the same change. | If `provenance.verified` is false, the requirement stays flagged as unverified until confirmed.
  - Décidé par : reviewer
- **d3** · 2026-10-22 · Passage au statut active confirmé : Si `replaces` est renseigné, le requirement remplacé devient `retired` dans le même changement. ; Si `provenance.verified` est false, le requirement reste signalé comme non vérifiée jusqu'à confirmation.
  - Raison : confirmé par reviewer
  - Décidé par : reviewer
