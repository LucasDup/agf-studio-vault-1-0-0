---
id: req-083
type: requirement
title: Comprendre la méthode depuis ses rubriques dédiées
status: active
template_version: 4
kind: functional
provenance: null
slice: null
opportunities: []
features: [ftr-011]
replaces: null
adrs: []
---

# req-083 · Comprendre la méthode depuis ses rubriques dédiées

## Requirement

Quand l'utilisateur consulte une rubrique Méthode, le système doit présenter les explications correspondantes sur les rôles des agents, les types d'artefacts et leurs transitions de statut, ou la personnalisation de la méthode, conformément à la méthode de l'espace.

## Critères d'acceptation

### ac1 · Comprendre le rôle d'un agent

```gherkin
Étant donné la rubrique Équipe des agents
Quand l'utilisateur consulte un agent de la méthode de l'espace
Alors il peut lire le rôle de cet agent
```

### ac2 · Comprendre le cycle d'un artefact

```gherkin
Étant donné la rubrique Artefacts et cycles de vie
Quand l'utilisateur consulte le type capability
Alors les statuts et transitions expliqués correspondent à ceux de la méthode de l'espace
```

### ac3 · Comprendre la personnalisation

```gherkin
Étant donné la rubrique Personnalisation
Quand l'utilisateur l'ouvre
Alors une explication indique ce que la personnalisation de la méthode permet de modifier
```

### ac4 · Expliquer la méthode installée

```gherkin
Étant donné la méthode installée dans l'espace
Quand l'utilisateur ouvre une explication Méthode
Alors les rôles correspondent aux définitions installées des agents, les cycles aux définitions des types d'artefacts et la personnalisation à l'aide installée
Et une source absente ou illisible est indiquée indisponible sans contenu générique présenté comme celui de l'espace
Et aucune configuration n'est éditée depuis ces explications
```

## Sources

- Mission 01 du 2026-10-29 [déclaré] : fichiers installés `.github/agents`, définitions `artefact.toml` et `agf-method/help` ; leur exposition serveur reste à spécifier dans ftr-011.

- Choix du 2026-10-29 : `experience#d19` [document].

## Hors périmètre

- Hiérarchie, détail des interactions pédagogiques et accès aux réglages à préciser ; aucun éditeur de configuration n'est prescrit par ce requirement.

## Décisions

- **d1** · 2026-10-29 · Revue indépendante de mission 30, lentille analyste : verdict global bon. Structure correcte, comportement testable, critères décidables, périmètre borné et provenance honnête. La checklist du requirement est satisfaite ; statut proposed conservé.
  - Raison : [document] Quatre critères portent sur les définitions installées, l'aide et l'indisponibilité honnête ; catalogue, resolve et ids réellement exécutés. Aucune configuration éditable ni source générique substituée. Cette revue de spécification ne vérifie pas l'exécution des critères.
  - Décidé par : reviewer
- **d2** · 2026-11-01 · Passage au statut active confirmé : Si `replaces` est renseigné, le requirement remplacé devient `retired` dans le même changement. ; Si `provenance.verified` est false, le requirement reste signalé comme non vérifiée jusqu'à confirmation.
  - Raison : confirmé par coordinateur (sous mandat du product owner ; req-083 ne remplace rien et n'a pas de provenance)
  - Décidé par : coordinateur (sous mandat du product owner ; req-083 ne remplace rien et n'a pas de provenance)
