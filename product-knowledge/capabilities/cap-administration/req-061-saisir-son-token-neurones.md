---
id: req-061
type: requirement
title: Saisir son token Neurones
status: proposed
template_version: 4
kind: functional
provenance: null
slice: null
opportunities:
  - opp-029
features:
  - ftr-009
replaces: null
adrs:
  - adr-006
  - adr-019
---

# req-061 · Saisir son token Neurones

## Requirement

Quand un membre connecté saisit son token personnel Neurones, le système doit masquer la saisie, vérifier le token auprès de Neurones, l'enregistrer pour ce seul membre, chiffré, et ne plus jamais réafficher sa valeur.
Quand un membre remplace ou retire son token pendant qu'une de ses conversations est ouverte, le système doit lui dire que le changement s'applique à ses conversations ouvertes après le redémarrage de ses conteneurs de session, et l'y appliquer à ce moment.
Si Neurones refuse le token ou ne répond pas en 10 s, alors le système doit le dire sans rien enregistrer.

## Critères d'acceptation

### ac1 · Un token valide est enregistré pour le membre

```gherkin
Étant donné « dev-a », connecté dans l'espace démo
Quand il saisit un token Neurones valide, puis enregistre
Alors le token est enregistré pour « dev-a » seulement
Et à la réouverture de l'écran, sa valeur n'est pas affichée, seulement qu'un token est enregistré
```

### ac2 · Un token refusé par Neurones

```gherkin
Étant donné « dev-a », connecté
Quand il saisit un token que Neurones refuse comme absent, expiré ou invalide, puis enregistre
Alors le système dit que Neurones a refusé le token
Et rien n'est enregistré
```

### ac3 · Un token vide

```gherkin
Étant donné « dev-a », connecté
Quand il enregistre un token vide ou fait seulement d'espaces
Alors le système demande un token, sans appel à Neurones
Et rien n'est enregistré
```

### ac4 · Remplacer et retirer son token

```gherkin
Étant donné « dev-a » dont un token Neurones est enregistré
Quand il en saisit un autre, valide, puis enregistre, ou retire son token
Alors seul le nouveau token est enregistré, ou plus aucun
Et l'ancien token n'est plus nulle part
```

### ac5 · Le token d'un membre n'est pas celui d'un autre

```gherkin
Étant donné « dev-a » dont un token Neurones est enregistré, et « dev-b » qui n'en a pas
Quand « dev-b » fait lire une page liée par le super agent
Alors le token de « dev-a » n'est pas utilisé
Et le super agent dit à « dev-b » qu'il lui faut un token Neurones, avec un accès direct à sa saisie
```

### ac6 · Un token qui ne se déchiffre plus

```gherkin
Étant donné « dev-a » dont le token Neurones a été chiffré avec une clé qui n'est plus la clé de chiffrement en cours
Quand il ouvre l'écran de son token
Alors le token est montré comme à saisir de nouveau
Mais il n'est pas montré comme enregistré
```

### ac7 · Neurones injoignable

```gherkin
Étant donné que Neurones ne répond pas en 10 s
Quand « dev-a » enregistre un token
Alors le système dit que Neurones est injoignable
Et rien n'est enregistré
```

### ac8 · Un token changé pendant une conversation ouverte

```gherkin
Étant donné « dev-a » dont un token Neurones est enregistré, et une conversation de « dev-a » ouverte
Quand il enregistre un nouveau token valide
Alors l'écran dit que le nouveau token s'applique à ses conversations ouvertes après le redémarrage de ses conteneurs de session
Et les lectures de la conversation ouverte se font avec l'ancien token jusqu'à ce redémarrage, puis avec le nouveau
```

### ac9 · Sans connexion

```gherkin
Étant donné le poste avec la connexion éteinte
Quand l'utilisateur cherche où saisir un token Neurones dans agf-studio
Alors le système dit qu'agf-studio ne lit pas Neurones sans connexion, et que le token se range dans « agf-method/.env » pour VS Code
Et aucun écran de saisie du token n'est proposé
```

## Hors périmètre

- Le chiffrement du token Neurones en base : `req-065`, qui remplace `req-033`, et `adr-019`.
- L'expiration du token : Neurones ne la donne pas à la lecture `[hypothèse]` ; un token expiré se découvre à son refus (`req-062`).
- Le token Neurones d'un utilisateur de VS Code reste dans `agf-method/.env` (`agf-method/help/neurones.md`).
