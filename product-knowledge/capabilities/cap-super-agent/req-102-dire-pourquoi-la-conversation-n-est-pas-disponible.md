---
id: req-102
type: requirement
title: Dire pourquoi la conversation n'est pas disponible et quoi faire
status: active
template_version: 4
kind: functional
provenance: null
slice: null
opportunities:
  - opp-031
features: [ftr-028]
replaces: null
adrs: []
---

# req-102 · Dire pourquoi la conversation n'est pas disponible et quoi faire

## Requirement

Tant que la conversation n'est pas disponible, le système doit afficher dans le panneau de conversation la cause lue dans la découverte des capacités de conversation, en mots simples, avec ce qu'il y a à faire, et ne proposer l'action « Actualiser » que si une nouvelle lecture peut changer cette cause.
Si la découverte ne donne aucune cause connue, alors le système doit dire que la conversation n'est pas disponible sans nommer de cause.
Si la découverte elle-même échoue, alors le système doit dire que l'état de la conversation n'a pas pu être lu, sans nommer de cause, et proposer « Actualiser ».

## Critères d'acceptation

### ac1 · Le runtime est éteint : la cause est dite, et rien à actualiser

```gherkin
Étant donné un serveur dont la découverte des capacités de conversation répond `activation` `unavailable` et `reason` `runtime-disabled`
Quand un membre de l'espace ouvre le panneau de conversation
Alors l'élément `conversation-unavailable-cause` dit que la conversation est éteinte sur ce serveur
Et l'élément `conversation-unavailable-action` dit ce qu'il y a à faire pour l'allumer
Mais l'élément `conversation-unavailable-refresh` n'est pas affiché
```

### ac2 · L'activation n'est pas terminée : la cause change, et « Actualiser » est proposé

```gherkin
Étant donné un serveur dont la découverte répond `activation` `unavailable` et `reason` `activation-incomplete`
Quand un membre de l'espace ouvre le panneau de conversation
Alors le texte de `conversation-unavailable-cause` est différent de celui de `reason` `runtime-disabled`
Et `conversation-unavailable-refresh` est affiché
Et quand la personne actionne `conversation-unavailable-refresh` et que la découverte répond ensuite `activation` `ready`, le panneau d'indisponibilité disparaît et la conversation s'ouvre
Et quand la découverte répond de nouveau `unavailable`, le panneau reste affiché, sans message ni conversation créés
```

### ac3 · Une cause inconnue n'est pas devinée

```gherkin
Étant donné un serveur dont la découverte répond `activation` `unavailable` avec une valeur de `reason` autre que `runtime-disabled` et `activation-incomplete`, ou sans `reason`
Quand un membre de l'espace ouvre le panneau de conversation
Alors `conversation-unavailable-cause` dit que la conversation n'est pas disponible, sans nommer de cause
Et `conversation-unavailable-refresh` est affiché
```

### ac4 · Des mots simples, le détail technique à la demande

```gherkin
Étant donné la découverte qui répond `reason` `runtime-disabled`, puis `reason` `activation-incomplete`
Quand un membre de l'espace lit le panneau, pour chacune des deux causes
Alors `conversation-unavailable-cause` et `conversation-unavailable-action` ne contiennent ni nom de réglage, ni nom de commande, ni nom de variable, et ne désignent aucun rôle à qui s'adresser
Et `conversation-unavailable-detail` est replié par défaut et, ouvert, donne le réglage du serveur à changer
```

### ac5 · Un refus sans effet de bord

```gherkin
Étant donné la conversation indisponible, quelle que soit la cause
Quand un membre de l'espace ouvre le panneau, puis tente d'écrire
Alors aucun champ `conversation-input` n'est proposé et aucun message n'est envoyé
Et aucune conversation n'est créée
Et la page de l'artefact affichée à côté reste lisible
```

### ac6 · La lecture de la découverte échoue

```gherkin
Étant donné un serveur dont la lecture de la découverte des capacités de conversation échoue (réponse en erreur, délai dépassé ou serveur injoignable)
Quand un membre de l'espace ouvre le panneau de conversation
Alors `conversation-unavailable-cause` dit que l'état de la conversation n'a pas pu être lu, sans nommer de cause
Et `conversation-unavailable-refresh` est affiché
Et aucun champ `conversation-input` n'est proposé et aucun message n'est envoyé
```

### ac7 · Le même panneau pour tout membre

```gherkin
Étant donné la conversation indisponible pour une cause connue, puis pour une cause inconnue
Quand un viewer, puis un autre membre de l'espace, ouvrent le panneau de conversation
Alors `conversation-unavailable-cause`, `conversation-unavailable-action` et `conversation-unavailable-refresh` sont les mêmes pour les deux
Et aucun élément du panneau ne nomme le rôle de la personne ni ne la renvoie à un autre rôle
```

## Sources

- Revue du premier usage par un product owner novice, 2026-10-31 (`src-014`, § 4 et § 6) [observé] : « La conversation n'est pas disponible sur ce serveur » avec un bouton « Actualiser » sans effet.
- `ftr-028#d4` (le panneau s'adresse à un product owner seul, en mots simples), `ftr-028#d5` (la découverte porte déjà `reason`), `prd#d55` [déclaré] ; règle de contrat `architecture#d119` : la cause est une observation du back end, jamais un texte libre.
- La cause est le champ `reason` de la découverte ; ses valeurs : `agf-studio-back` `conversations-v2.json`, schéma `Capabilities` [document].
- `ftr-028#d15` [déclaré] : le panneau est le même pour tout membre de l'espace, sans mention de rôle.

## Hors périmètre

- Prolonge `req-029` (le super agent ne peut pas répondre à un message), sans le reprendre : ici, la conversation n'a pas commencé.
- Les causes que le back end n'observe pas (Docker absent, méthode non supportée, jeton Copilot absent) : elles n'entrent qu'avec l'observation qui les produit, par ajout à `reason` (`architecture#d119`) ; `req-059#ac2` dit déjà le jeton refusé par Copilot.
- L'activation technique elle-même (`ftr-015`).
- `prd#d54` ne s'applique pas ici : le texte de la cause et de ce qu'il y a à faire est un texte du produit (réglage du serveur), pas un mot de la méthode.
- Les phrases exactes sont une proposition du design (`sc-010`), les critères vérifient l'élément et la cause, pas la phrase.

## Décisions

- **d1** · 2026-11-05 · Le panneau d'indisponibilité est le même pour tout membre, sans mention de rôle : critère ac7 ajouté (viewer et autre membre voient les mêmes éléments, sans rôle nommé), et le nom du champ `reason` sorti de l'énoncé vers les sources. Aucun critère existant ne disait le contraire.
  - Raison : Texte du product owner d'agf-studio du 2026-11-05 (ftr-028#d15), constat R8 et le constat faible sur `reason` de la revue ftr-028#d7.
  - Décidé par : Analyst
- **d2** · 2026-11-06 · Passage au statut active confirmé : Si `replaces` est renseigné, le requirement remplacé devient `retired` dans le même changement. ; Si `provenance.verified` est false, le requirement reste signalé comme non vérifiée jusqu'à confirmation.
  - Raison : confirmé par analyst
  - Décidé par : analyst
