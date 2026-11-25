---
id: req-080
type: requirement
title: Garder explicite et stable le contexte de travail de la conversation
status: active
template_version: 1
kind: functional
provenance: null
slice: null
opportunities: []
features: [ftr-011]
replaces: null
adrs: []
---

# req-080 · Garder explicite et stable le contexte de travail de la conversation

## Requirement

Tant qu'une conversation est ouverte, le système doit afficher son contexte de travail et le conserver lors de la consultation d'autres artefacts, son changement résultant uniquement d'une action explicite de l'utilisateur.

## Critères d'acceptation

### ac1 · Consulter sans déplacer le contexte

```gherkin
Étant donné une conversation travaillant sur la capability A et son contexte affiché
Quand l'utilisateur consulte l'artefact B dans un autre onglet
Alors la conversation indique toujours la capability A comme contexte de travail
```

### ac2 · Changer explicitement de contexte

```gherkin
Étant donné une conversation sans modification en attente travaillant sur la capability A
Quand l'utilisateur demande explicitement de travailler sur la capability B
Alors le contexte affiché de la conversation devient la capability B
```

### ac3 · Confirmer un changement avec brouillon

```gherkin
Étant donné un brouillon non vide dans la conversation au contexte A
Quand l'utilisateur demande explicitement de travailler sur B
Alors une confirmation explique que le brouillon reste attaché à A
Et Annuler conserve A et son brouillon sans envoi
Et Confirmer sélectionne B avec le brouillon propre à B, vide s'il n'en existe pas
Et revenir à A retrouve son brouillon inchangé
```

### ac4 · Garder le cumul de la conversation

```gherkin
Étant donné une conversation avec des changements de A et un brouillon dans un autre contexte
Quand l'utilisateur change explicitement de contexte vers B
Alors aucun changement Git ni question de A n'est supprimé, validé ou exclu du cumul
Et le brouillon est isolé par conversation et contexte, jamais envoyé automatiquement
```

## Sources

- Choix du 2026-10-29 : `experience#d21` [document].

## Hors périmètre

- Le contexte initial sans artefact est « Espace entier » ; « Travailler sur cet artefact » désigne un artefact unique. Le contexte multi-artefacts reste hors périmètre. Le masquage n'est pas un changement de contexte.

## Décisions

- **d1** · 2026-10-29 · Revue indépendante de mission 30, lentille analyste : verdict global bon. Structure correcte, comportement testable, critères décidables, périmètre borné et provenance honnête. La checklist du requirement est satisfaite ; statut proposed conservé.
  - Raison : [document] Quatre critères couvrent consultation indépendante, changement explicite, confirmation/annulation et cumul conservé ; CAS et concurrence sont précisés par adr-021 et sty-078#c1. Cette revue de spécification ne vérifie pas l'exécution des critères.
  - Décidé par : reviewer
- **d2** · 2026-11-01 · Passage au statut active confirmé : Si `replaces` est renseigné, le requirement remplacé devient `retired` dans le même changement. ; Si `provenance.verified` est false, le requirement reste signalé comme non vérifiée jusqu'à confirmation.
  - Raison : confirmé par coordinateur (mandat du product owner, 2026-10-31)
  - Décidé par : coordinateur (mandat du product owner, 2026-10-31)
