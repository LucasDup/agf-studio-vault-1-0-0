---
id: req-093
type: requirement
title: Comparer une règle métier avec une révision du code lié
status: proposed
template_version: 1
kind: functional
provenance: null
slice: null
opportunities: [opp-023]
features: [ftr-020]
replaces: null
adrs: []
---

# req-093 · Comparer une règle métier avec une révision du code lié

## Requirement

Quand un membre demande de vérifier une règle métier, le système doit comparer son requirement au code lié accessible et fournir une conclusion accompagnée des références et révisions consultées ou d'une absence de preuve explicite.

## Critères d'acceptation

### ac1 · Une concordance cite sa preuve

```gherkin
Étant donné une règle et son implémentation dans un repository lié
Quand le membre demande sa vérification
Alors la réponse cite le requirement, la révision et le code qui fonde la conclusion
```

### ac2 · Un écart est distingué d'une concordance

```gherkin
Étant donné un cas de la règle contredit par le code consulté
Quand le membre demande la vérification
Alors la réponse décrit le cas en écart et cite la preuve sans modifier le code
```

### ac3 · Un code inaccessible ne produit pas de certification

```gherkin
Étant donné un repository inaccessible ou une règle sans preuve trouvée
Quand le membre demande la vérification
Alors la réponse indique l'absence de preuve et les limites de la recherche
```

## Sources

- opp-023, demande du product owner du 2026-10-21, issue de src-002 [document].
- Les précisions de comportement sont une proposition de préparation et restent à valider avec la feature [hypothèse].

