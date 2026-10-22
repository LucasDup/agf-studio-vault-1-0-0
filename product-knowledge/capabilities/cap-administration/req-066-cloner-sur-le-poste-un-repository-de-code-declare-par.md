---
id: req-066
type: requirement
title: Cloner sur le poste un repository de code déclaré par le vault
status: proposed
template_version: 3
kind: functional
provenance: null
opportunities: []
features:
  - ftr-004
replaces: null
adrs:
  - adr-070
  - adr-072
---

# req-066 · Cloner sur le poste un repository de code déclaré par le vault

## Requirement

Quand un membre de l'espace lie un repository de code que le vault déclare, le système doit le cloner en lecture seule, avec le jeton du code, dans le dossier de travail du poste, hors du vault, et le montrer lié tant que ce clone existe et est à jour, c'est-à-dire à la dernière révision de la branche déclarée du remote.
Quand un membre délie un repository lié, le système doit supprimer son clone du dossier de travail du poste.
Si aucun jeton du code n'est donné, alors le système doit refuser le clone sans rien écrire et dire qu'il manque le jeton du code.
Si GitLab refuse le jeton du code ou si le remote du repository ne répond pas, alors le système doit refuser le clone, dire laquelle des deux causes s'applique, et ne laisser aucun clone partiel.
Si le repository demandé n'est pas déclaré par le vault, alors le système doit refuser le clone sans rien écrire.

## Critères d'acceptation

### ac1 · Un repository déclaré est cloné

```gherkin
Étant donné un vault qui déclare les repositories « front » et « api », et un jeton du code accepté par GitLab
Quand un membre de l'espace lie « api »
Alors « api » est cloné dans le dossier de travail du poste, hors du vault, sur la branche déclarée
Et « api » est montré lié
Et « front » n'est pas montré lié
```

### ac2 · Tout membre lie un repository

```gherkin
Étant donné un membre de l'espace « ABC » qui n'est pas tech lead, et un jeton du code accepté par GitLab
Quand il lie le repository déclaré « api »
Alors « api » est cloné et montré lié
```

### ac3 · Un clone en retard n'est pas lié

```gherkin
Étant donné le repository « api » cloné sur le poste, et un nouveau commit poussé ensuite sur la branche déclarée de son remote
Quand le système relit le remote de « api »
Alors « api » n'est plus montré lié tant que son clone n'est pas à la nouvelle révision
```

### ac4 · Délier supprime le clone

```gherkin
Étant donné le repository « api » cloné et lié
Quand un membre le délie
Alors le clone de « api » n'est plus dans le dossier de travail du poste
Et « api » n'est plus montré lié
```

### ac5 · Pas de jeton du code

```gherkin
Étant donné un poste sans jeton du code
Quand un membre lie le repository déclaré « api »
Alors le système dit qu'il manque le jeton du code
Et rien n'est écrit dans le dossier de travail du poste
```

### ac6 · Jeton du code refusé

```gherkin
Étant donné un jeton du code que GitLab refuse pour le repository « api »
Quand un membre lie « api »
Alors le système dit que GitLab refuse le jeton du code
Et aucun clone de « api », même partiel, n'est dans le dossier de travail du poste
```

### ac7 · Repository injoignable

```gherkin
Étant donné le repository déclaré « api » dont le remote ne répond pas
Quand un membre lie « api »
Alors le système dit que le repository « api » ne répond pas, sans dire que le jeton est refusé
Et aucun clone de « api », même partiel, n'est dans le dossier de travail du poste
```

### ac8 · Repository non déclaré

```gherkin
Étant donné un vault qui déclare seulement « front » et « api »
Quand un membre demande de lier « batch »
Alors le système refuse, en disant que le vault ne déclare pas « batch »
Et rien n'est écrit dans le dossier de travail du poste
```

### ac9 · Rien n'est écrit dans le repository

```gherkin
Étant donné le repository « api » cloné et lié
Quand un membre le lie, le relit, puis le délie
Alors aucun commit, aucune branch et aucun push n'est fait sur le remote de « api »
```

## Hors périmètre

- Tranche locale : ce requirement est l'étape « repositories liés » du guide de premier usage sur le poste (`ftr-004#d25`) ; `req-044` reste le choix des repositories liés de la tranche partagée.
- Le dossier de travail du poste est `code/<repository>/` du dossier des données d'agf-studio, hors de tout repository (`adr-072`) ; le moment où le système relit le remote, au plus tard à l'ouverture du guide, est une `[hypothèse]`.
- Le jeton du code vient de l'environnement connexion éteinte et de l'écran des jetons connexion allumée (`adr-070`, `req-043`).
- Lire le contenu d'un repository cloné.
</content>
</invoke>
