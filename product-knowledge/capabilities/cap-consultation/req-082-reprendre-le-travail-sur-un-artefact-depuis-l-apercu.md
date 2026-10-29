---
id: req-082
type: requirement
title: Reprendre le travail sur un artefact depuis l'aperçu du produit
status: proposed
template_version: 4
kind: functional
provenance: null
slice: null
opportunities: []
features: [ftr-011]
replaces: null
adrs: []
---

# req-082 · Reprendre le travail sur un artefact depuis l'aperçu du produit

## Requirement

Quand l'utilisateur ouvre l'aperçu du produit, le système doit lui proposer de reprendre le travail sur des artefacts comportant des questions ouvertes, chaque invitation identifiant l'artefact et le point à poursuivre et ouvrant d'abord l'artefact concerné sans assimiler la résolution des questions à son passage au statut active.
Si la question d'une invitation a été résolue avant son ouverture, alors le système doit en montrer l'état résolu dans l'artefact plutôt que la présenter comme encore ouverte.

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

