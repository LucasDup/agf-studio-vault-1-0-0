---
id: req-049
type: requirement
title: Relire les changements et les valider par OK
status: active
template_version: 4
kind: functional
provenance: null
slice: null
opportunities: []
features:
  - ftr-002
replaces: null
adrs:
  - adr-024
  - adr-025
---

# req-049 · Relire les changements et les valider par OK

## Requirement

Quand un agent propose des changements dans une conversation, le système doit les afficher en diff en ligne, un par artefact touché, et ne les fusionner dans la branche principale du vault que lorsqu'un participant de la conversation clique « OK », avec l'identité de ce participant.

## Critères d'acceptation

### ac1 · Un diff en ligne par artefact touché

```gherkin
Étant donné une conversation où l'agent propose de modifier le requirement « Export » et la capability « Consultation »
Quand les changements sont proposés
Alors un diff en ligne est affiché pour « Export » et un autre pour « Consultation »
Et la branche principale du vault est inchangée
```

### ac2 · « OK » fusionne avec l'identité de l'utilisateur du poste

```gherkin
Étant donné une conversation de l'espace « ABC » ouverte par l'utilisateur du poste, dont la configuration git du poste donne l'identité « dev-a »
Et des changements proposés par l'agent
Quand l'utilisateur clique « OK »
Alors les changements de la conversation entrent dans la branche principale du vault
Et chaque commit qui y entre porte l'identité « dev-a » comme auteur et comme committer
Et l'historique de chaque artefact touché indique « dev-a » comme auteur du changement
```

### ac3 · Rien n'est fusionné sans « OK »

```gherkin
Étant donné une conversation avec des changements proposés par l'agent
Quand aucun participant ne clique « OK » et la conversation est quittée
Alors aucun changement n'est fusionné dans la branche principale du vault
```

## Hors périmètre

- Le refus de fusion en cas de conflit ou d'erreur de contrôle (voir req-050).
- Un participant invité qui clique « OK » : tranche partagée, voir `req-052#ac3`.
- Dans la tranche locale, connexion éteinte, l'identité du commit est celle de la configuration git du poste (`adr-025`, `prd#d32`).
- Avec la connexion allumée sur le poste, l'identité du commit vient du compte GitHub connecté et le vault est poussé au « OK » : voir `req-059` (`adr-025`).

## Décisions

- **d1** · 2026-10-21 · [déclaré] (product owner d'agf-studio, 2026-10-21) ac2 est réécrit pour l'utilisateur unique du poste : celui qui a ouvert la conversation clique « OK », et le commit sur la branche principale porte son identité, lue dans la configuration git du poste (adr-025). Le cas du participant invité passe à req-052#ac3. Répond à ftr-002#q2.
  - Raison : ac2 prouvait l'identité du commit avec un participant invité, ce qui relève de la tranche partagée : l'invitation (req-052) est hors de ftr-002 et la tranche locale n'a qu'un utilisateur (prd#d32, ftr-002#q2).
  - Alternatives écartées : Prouver req-049#ac2 seulement dans la tranche partagée : écarté, la tranche locale doit prouver l'identité du commit.
  - Décidé par : coordinateur (délégation du product owner, 2026-10-21)
- **d2** · 2026-11-01 · ac2 amendé : les changements « entrent » dans la branche principale et chaque commit qui y entre porte l'identité « dev-a » comme auteur et comme committer, sans dire qu'il s'agit d'un commit de fusion (adr-024 interdit un commit de fusion sur la branche principale de la plateforme ; en local la fusion est --no-ff, l'identité du commit de fusion est l'identité configurée). L'adr citée devient adr-024 et adr-025 (adr-024 est l'ADR regroupé qui porte la règle). Approuvé par le product owner le 2026-11-01 [déclaré].
  - Raison : Le texte nommait un « commit de fusion » que la règle plateforme interdit, et citait une adr remplacée.
  - Décidé par : analyst
- **d3** · 2026-11-01 · Passage au statut active confirmé : Si `replaces` est renseigné, le requirement remplacé devient `retired` dans le même changement. ; Si `provenance.verified` est false, le requirement reste signalé comme non vérifiée jusqu'à confirmation.
  - Raison : confirmé par analyst (mandat du product owner)
  - Décidé par : analyst (mandat du product owner)
- **d4** · 2026-11-01 · Correction de référence : les deux mentions d'adr-025 (identité du commit et push au « OK » sur le poste) citent adr-025, qui porte les deux profils. Aucun comportement, critère ni statut ne change.
  - Raison : Consolidation des ADR autorisée par architecture#d65 ; correction de référence vivante uniquement (mission 73-B).
  - Décidé par : Architect (mandat du product owner)
