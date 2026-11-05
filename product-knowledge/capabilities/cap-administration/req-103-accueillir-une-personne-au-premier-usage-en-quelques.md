---
id: req-103
type: requirement
title: Accueillir une personne au premier usage en quelques lignes
status: active
template_version: 4
kind: functional
provenance: null
slice: null
opportunities:
  - opp-030
features: [ftr-028]
replaces: null
adrs: []
---

# req-103 · Accueillir une personne au premier usage en quelques lignes

## Requirement

Quand une personne ouvre l'accueil d'un espace pour la première fois, le système doit afficher en tête de l'accueil un bloc de bienvenue qui dit en quelques lignes ce qu'est agf-studio et ce que contient le vault de l'espace, d'après son état, et qui propose trois gestes, le premier étant le prochain pas calculé sur l'état du vault.
Le système doit laisser retrouver ce bloc depuis la navigation après qu'il a été masqué.

## Critères d'acceptation

### ac1 · Le bloc dit ce qu'est le produit et ce que contient le vault

```gherkin
Étant donné un espace dont le vault compte 53 artefacts, ouvert pour la première fois par un utilisateur de l'espace
Quand l'accueil s'affiche
Alors `vault-home-welcome` est le premier bloc de l'accueil, au-dessus de la reprise du travail
Et `vault-home-welcome-intro` tient en quatre phrases au plus et dit ce qu'est agf-studio et que le vault de l'espace contient 53 artefacts
Et `vault-home-welcome-intro` n'emploie aucun ID ni aucun chemin de fichier
```

### ac2 · Trois gestes, le premier calculé sur l'état du vault

```gherkin
Étant donné un vault dont le serveur sélectionne une question ouverte pour la reprise (`req-082`)
Quand l'accueil s'affiche pour la première fois à un utilisateur de l'espace
Alors `vault-home-welcome-step` compte trois gestes
Et le premier ouvre l'artefact de cette question et porte le titre de l'artefact (`req-106`)
Et les deux autres ouvrent le PRD du produit, puis la conversation
```

### ac3 · Sans question ouverte, le premier geste suit le vault

```gherkin
Étant donné un vault sans question ouverte à reprendre et dont le PRD existe
Quand l'accueil s'affiche pour la première fois
Alors le premier geste ouvre le PRD du produit
Et `vault-home-welcome-step` compte deux gestes, le PRD puis la conversation, sans répéter le PRD
Et aucun geste ne désigne un travail inexistant
```

### ac4 · Un vault vide

```gherkin
Étant donné un vault qui ne contient aucun artefact
Quand l'accueil s'affiche pour la première fois
Alors `vault-home-welcome-intro` dit que le vault est vide, sans afficher de compte
Et le premier geste est d'ouvrir la conversation pour commencer
```

### ac5 · Un viewer n'a pas le geste de conversation

```gherkin
Étant donné un viewer de l'espace qui ouvre l'accueil pour la première fois
Quand `vault-home-welcome` s'affiche
Alors `vault-home-welcome-step` compte deux gestes, sans la conversation
Et le bloc ne propose aucune écriture
```

### ac6 · Masqué, puis retrouvé

```gherkin
Étant donné un bloc de bienvenue affiché
Quand la personne le masque par `vault-home-welcome-dismiss`, puis recharge l'accueil
Alors `vault-home-welcome` n'est plus affiché et l'accueil commence par la reprise du travail
Et quand elle ouvre `shell-welcome-link` dans la navigation, le bloc s'affiche de nouveau
Et quand elle recharge l'accueil après ce lien, le bloc n'est plus affiché
Et la mémoire du masquage est propre au navigateur et à l'espace : dans un autre espace ou un autre navigateur, le bloc s'affiche comme à la première fois
Mais quand le stockage du navigateur est bloqué, le bloc s'affiche comme à la première fois et aucune erreur n'est montrée
```

### ac7 · Afficher le bloc ne bloque rien et n'envoie rien

```gherkin
Étant donné un bloc de bienvenue affiché
Quand la personne ouvre un artefact par la navigation sans suivre aucun geste
Alors l'artefact s'ouvre
Et aucune conversation n'est créée et aucun message n'est envoyé
```

### ac8 · Un geste sans cible est omis

```gherkin
Étant donné un vault non vide, sans question ouverte à reprendre et sans PRD
Quand l'accueil s'affiche pour la première fois à un utilisateur de l'espace
Alors `vault-home-welcome-step` ne propose que les gestes dont la cible existe, ici la conversation
Et aucun geste n'ouvre une page absente
Et un viewer, dans le même cas, voit `vault-home-welcome-intro` sans aucun geste
```

## Sources

- Revue du premier usage par un product owner novice, 2026-10-31 (`src-014`, § 2 et § 6) [observé] : rien ne dit ce qu'est agf-studio, ce qu'est un vault ni par où commencer.
- Revue de la maquette, décision 8.4.1 « Un accueil qui part du produit » (`src-013`, § 8.4.1) [document] ; `ftr-028#d3`, `prd#d55` [déclaré].
- Le masquage est retenu par le navigateur de la personne, commodité propre à chaque lecteur : agf-studio n'écrit rien dans le vault pour cela (`prd#d54`) ; « se retrouve depuis la navigation » est une `[hypothèse]` de `ftr-028` ; la « première fois » est fixée par `ftr-028#d15` [déclaré] : mémorisée par navigateur et par espace, un stockage bloqué revient à une première fois.

## Hors périmètre

- Le guide de mise en route en quatre étapes (connexions, repositories liés, inbox, démarrage) : `req-046` et `ftr-004` ; le bloc le précède sans le refaire (`ftr-028#d3`, `[hypothèse]`).
- La progression de l'espace : `req-047`.
- La reprise du travail et son calcul : `req-082`.
- Les phrases exactes du bloc : proposition du design (`sc-002`).
- Le contenu du vault, par exemple une première question écrite en jetons GitLab : c'est un artefact, pas l'interface.

## Décisions

- **d1** · 2026-11-05 · req-103#ac6 : la « première fois » est mémorisée par navigateur et par espace ; un stockage bloqué revient à une première fois, sans erreur ; après le lien « Bienvenue », un rechargement ne réaffiche pas le bloc. La source est mise à jour.
  - Raison : Texte du product owner d'agf-studio du 2026-11-05 (ftr-028#d15), constat R9 et constat faible sur le rechargement de la revue ftr-028#d7.
  - Décidé par : Analyst
- **d2** · 2026-11-06 · Passage au statut active confirmé : Si `replaces` est renseigné, le requirement remplacé devient `retired` dans le même changement. ; Si `provenance.verified` est false, le requirement reste signalé comme non vérifiée jusqu'à confirmation.
  - Raison : confirmé par analyst
  - Décidé par : analyst
