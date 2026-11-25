---
id: req-020
type: requirement
title: Montrer les liens sortants d'un artefact
status: active
template_version: 1
kind: functional
provenance: null
slice: null
opportunities:
  - opp-014
features:
  - ftr-003
replaces: null
adrs: []
---

# req-020 · Montrer les liens sortants d'un artefact

## Requirement

Quand le système affiche la page d'un artefact, il doit lister les artefacts vers lesquels pointent les champs de lien de cet artefact, avec l'ID, le titre et le statut de chacun.
Si un champ de lien pointe vers un ID absent du vault, alors le système doit montrer cet ID marqué comme introuvable.
Si la lecture des liens sortants échoue ou dépasse 10 secondes `[hypothèse]`, alors le système doit afficher le reste de la page et dire que les liens sortants sont indisponibles.

## Critères d'acceptation

### ac1 · Les artefacts visés sont listés

```gherkin
Étant donné un requirement dont le champ `opportunities` contient `opp-901` et `opp-902`
Quand la page de ce requirement s'affiche
Alors la liste des liens sortants contient deux lignes
Et chaque ligne montre l'ID, le titre et le statut de l'artefact visé
```

### ac2 · Un artefact sans lien

```gherkin
Étant donné un artefact dont tous les champs de lien sont vides
Quand sa page s'affiche
Alors la page dit que l'artefact n'a aucun lien sortant
```

### ac3 · Un lien vers un ID absent

```gherkin
Étant donné un artefact dont le champ `features` contient `ftr-901`, absent du vault, et dont le champ `opportunities` contient `opp-901`
Quand sa page s'affiche
Alors « ftr-901 » apparaît marqué comme introuvable
Et « opp-901 » apparaît avec son titre et son statut
```

### ac4 · La lecture des liens échoue ou dépasse le délai

```gherkin
Étant donné un artefact dont le corps et le frontmatter sont lisibles
Et la lecture de ses liens sortants qui échoue, ou qui dépasse 10 secondes `[hypothèse]`
Quand sa page s'affiche
Alors le corps de l'artefact s'affiche
Et la page dit que les liens sortants sont indisponibles
Et la page ne laisse pas croire que l'artefact n'a aucun lien sortant
```

## Hors périmètre

- Les liens entrants : ils se calculent, voir le requirement de `cap-navigation` qui les montre.
- Source du comportement : un lien s'écrit une seule fois, du côté qui dépend, par ID `[document]` (`agf-method/help/artefacts.md`, section Les liens).

## Décisions

- **d1** · 2026-10-21 · Revue du code : passed au tour 2 (run code-reviewer-b4652a0b) : Réussi : aucun blocker ni major. La route et le panneau des liens sortants suivent le contrat artifact-links et adr-016, req-020#ac1 à ac4 sont testés, et les cinq captures correspondent à sc-005, st8 et st10. Deux minors : un fil reste occupé après un dépassement du délai, et le dédoublonnage est fait deux fois.
  - Raison : If `replaces` is set, the replaced requirement becomes `retired` in the same change. | If `provenance.verified` is false, the requirement stays flagged as unverified until confirmed.
  - Décidé par : reviewer
- **d2** · 2026-10-21 · Passage au statut active confirmé : Si `replaces` est renseigné, le requirement remplacé devient `retired` dans le même changement. ; Si `provenance.verified` est false, le requirement reste signalé comme non vérifiée jusqu'à confirmation.
  - Raison : confirmé par reviewer
  - Décidé par : reviewer
