---
id: req-082
type: requirement
title: Reprendre le travail sur un artefact depuis l'aperçu du produit
status: active
template_version: 4
kind: functional
provenance: null
slice: reprise
opportunities: []
features: [ftr-013]
replaces: null
adrs: [adr-093, adr-076]
---

# req-082 · Reprendre le travail sur un artefact depuis l'aperçu du produit

## Requirement

Quand l'utilisateur ouvre l'aperçu du produit, le système doit lui proposer de reprendre le travail sur des artefacts comportant des questions ouvertes, chaque invitation identifiant l'artefact et le point à poursuivre et ouvrant d'abord l'artefact concerné sans assimiler la résolution des questions à son passage au statut active.
Si la question d'une invitation a été résolue avant son ouverture, alors le système doit en montrer l'état résolu dans l'artefact plutôt que la présenter comme encore ouverte.

La reprise porte sur les questions documentaires ouvertes des artefacts courants, sans attribution personnelle déduite de Responsable. La référence est résolue à nouveau à l’ouverture ; son état réel et son texte restent visibles dans le même onglet, y compris depuis l’historique si elle est répondue, abandonnée ou déplacée. Question introuvable et lecture indisponible sont annoncées comme telles. La sélection est complète ou indisponible, jamais un résultat partiel présenté comme complet. À date égale, clés et identifiants de question sont comparés lexicographiquement.

## Critères d'acceptation

### ac1 · Reprendre une question ouverte

```gherkin
Étant donné un espace dont une capability possède une question ouverte sélectionnée pour l'aperçu
Quand l'utilisateur ouvre l'aperçu
Alors une invitation identifie cette capability et cette question
```

### ac2 · Ouvrir avant d'interagir

```gherkin
Étant donné l'invitation à poursuivre une question ouverte d'une capability
Quand l'utilisateur active cette invitation
Alors la capability s'ouvre dans le panneau central
Et l'ouverture seule n'envoie aucune réponse à l'agent
```

### ac3 · Ne pas confondre questions et activation

```gherkin
Étant donné une capability draft sans question ouverte et dont les conditions d'activation ne sont pas satisfaites
Quand l'utilisateur consulte l'aperçu
Alors la capability n'est pas présentée comme active du seul fait de l'absence de question
```

### ac4 · Question résolue depuis l'affichage de l'invitation

```gherkin
Étant donné une invitation visant une question ouverte puis résolue dans le vault
Quand l'utilisateur active cette invitation
Alors l'artefact s'ouvre avec l'état résolu de la question
Et aucune réponse n'est envoyée à l'agent par cette seule ouverture
```

### ac5 · Choisir trois invitations au plus

```gherkin
Étant donné plusieurs artefacts possédant des questions ouvertes
Quand l'aperçu choisit les invitations
Alors il trie les questions bloquantes avant les autres, puis de la plus ancienne à la plus récente, puis par clé d'artefact et identifiant de question
Et il retient la première question de chaque artefact dans cet ordre et s'arrête à trois invitations
Et chaque invitation montre titre, clé, question et indication bloquante
```

### ac6 · Distinguer aucune question et indisponibilité

```gherkin
Étant donné les données des questions en chargement, indisponibles ou disponibles sans question ouverte
Quand l'aperçu affiche la reprise du travail
Alors il distingue attente, erreur avec Réessayer et « Aucune question ouverte »
Et les comptes et le filtre par statut restent accessibles indépendamment de ces données
```

## Sources

- Choix du 2026-10-29 : `experience#d20` [document].

## Hors périmètre

- Ce comportement complète les comptes de req-030 ; leur filtre ouvre sc-003 au centre. Le guidage conversationnel point par point reste dans sc-010 et ftr-011 ; aucun envoi n'est déclenché par l'ouverture.

## Décisions

- **d1** · 2026-10-29 · Revue indépendante mission 21 : verdict global bon. Structure solide ; comportement, périmètre et critères corrects ; six critères ac1 à ac6 conservés et décidables. Validation du requirement proposed pour ftr-013, sans preuve de réalisation ni passage active.
  - Raison : Énoncé EARS de reprise documentaire ; ouverture sans envoi ni activation ; état courant ou historique, ordre déterministe et indisponibilité distincte. Les obligations techniques restent dans les ADR074/075/076 et sty-076. Couverture calculée complète ; aucune régression de critère.
  - Décidé par : reviewer
- **d2** · 2026-11-01 · Passage au statut active confirmé : Si `replaces` est renseigné, le requirement remplacé devient `retired` dans le même changement. ; Si `provenance.verified` est false, le requirement reste signalé comme non vérifiée jusqu'à confirmation.
  - Raison : confirmé par analyst (mandat du product owner)
  - Décidé par : analyst (mandat du product owner)
- **d3** · 2026-11-01 · Correction en place de la liste `adrs` : adr-074, adr-075, adr-076 devient adr-093, adr-076, les ADR cités étant remplacés par les ADR consolidés (architecture#d65). Aucun critère d'acceptation ne change.
  - Raison : Les ADR cités sont passés superseded ; la liste pointe vers ceux qui portent la règle.
  - Décidé par : Architect (mandat du product owner d'agf-studio)
