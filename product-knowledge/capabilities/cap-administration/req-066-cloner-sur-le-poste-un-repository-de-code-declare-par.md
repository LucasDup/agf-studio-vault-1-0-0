---
id: req-066
type: requirement
title: Cloner sur le poste un repository de code déclaré par le vault
status: active
template_version: 4
kind: functional
provenance: null
slice: null
opportunities: []
features:
  - ftr-004
replaces: null
adrs:
  - adr-024
  - adr-025
  - adr-023
  - adr-018
---

# req-066 · Cloner sur le poste un repository de code déclaré par le vault

## Requirement

Quand un membre de l'espace lie un repository de code que le vault déclare, le système doit l'ajouter aux repositories liés de l'espace, le cloner en lecture seule, avec le jeton du code, sur la branche déclarée, dans le dossier de travail du poste, hors du vault, le montrer lié tant qu'il est lié et que son clone est complet, et avancer ce clone à la dernière révision de la branche déclarée à chaque relecture du remote.
Quand un membre délie un repository lié, le système doit le retirer des repositories liés et supprimer son clone du dossier de travail du poste.
Si aucun jeton du code n'est donné, alors le système doit refuser le clone sans rien écrire et dire qu'il manque le jeton du code.
Si GitLab refuse le jeton du code, si le remote du repository ne répond pas ou si la branche déclarée n'existe pas sur le remote, alors le système doit refuser le clone, dire laquelle des causes s'applique, et ne laisser aucun clone partiel.
Si le repository demandé n'est pas déclaré par le vault, alors le système doit refuser le clone sans rien écrire.
Si le vault ne déclare plus un repository lié, alors le système doit le délier et supprimer son clone.

## Critères d'acceptation

### ac1 · Un repository déclaré est cloné

```gherkin
Étant donné un vault qui déclare les repositories « front » et « api », et un jeton du code accepté par GitLab
Quand un membre de l'espace lie « api »
Alors « api » est cloné dans le dossier de travail du poste, hors du vault, sur la branche déclarée
Et « api » est montré lié
Et « front » n'est pas montré lié
```

### ac2 · L'utilisateur de l'espace lie un repository

```gherkin
Étant donné un utilisateur de l'espace « ABC », et un jeton du code accepté par GitLab
Quand il lie le repository déclaré « api »
Alors « api » est cloné et montré lié
```

### ac3 · Un clone en retard est avancé à la relecture

```gherkin
Étant donné le repository « api » cloné et lié, et un nouveau commit poussé ensuite sur la branche déclarée de son remote
Quand le système relit le remote de « api »
Alors le clone de « api » est à la nouvelle révision
Et « api » reste montré lié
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

### ac10 · Un clone interrompu par un arrêt du back end

```gherkin
Étant donné un membre qui a lié « api », et le back end arrêté pendant le clone de « api »
Quand le back end redémarre
Alors le clone partiel de « api » est supprimé et « api » est cloné de nouveau
Et « api » n'est montré lié qu'une fois son clone complet
```

### ac11 · Jeton révoqué ou remote injoignable à la relecture

```gherkin
Étant donné le repository « api » cloné et lié
Quand le système relit le remote de « api » alors que GitLab refuse le jeton du code, ou que le remote ne répond pas
Alors la ligne de « api » dit laquelle des deux causes s'applique
Et le clone de « api » reste dans le dossier de travail du poste, à sa dernière révision
Et l'étape des repositories liés ne change pas d'état
```

### ac12 · Un repository que le vault ne déclare plus

```gherkin
Étant donné le repository « api » cloné et lié
Quand une fusion retire « api » de la déclaration des repositories du vault
Et que le système relit le vault
Alors « api » n'est plus montré lié ni proposé
Et le clone de « api » n'est plus dans le dossier de travail du poste
```

### ac13 · La branche déclarée n'existe pas

```gherkin
Étant donné le repository déclaré « api », dont la branche déclarée « main » n'existe pas sur son remote
Quand un membre lie « api »
Alors le système dit que la branche « main » n'existe pas sur le remote de « api »
Et aucun clone de « api », même partiel, n'est dans le dossier de travail du poste
```

### ac14 · Deux « Lier » en même temps

```gherkin
Étant donné deux membres qui affichent l'étape des repositories liés, « api » non lié
Quand ils lient « api » en même temps
Alors un seul clone de « api » est fait dans le dossier de travail du poste
Et « api » est montré lié pour les deux membres, sans erreur pour aucun
```

## Hors périmètre

- Tranche locale : ce requirement est l'étape « repositories liés » du guide de premier usage sur le poste (`ftr-004#d25`) ; `req-044` reste le choix des repositories liés de la tranche partagée.
- Le dossier de travail du poste est `code/<trigramme>/<repository>/` du dossier des données d'agf-studio, hors du vault et des repositories déclarés (`adr-025`) ; la liste des repositories liés de l'espace fait foi, le clone n'en est que la matérialisation (`adr-018`, `adr-025`) ; le remote se relit au moins toutes les 30 s, avec le vault (`adr-023`).
- Une relecture qui échoue garde le clone à sa dernière révision et la ligne dit la cause ; l'étape des connexions, elle, revoit le jeton du code (`req-046#ac5`) `[hypothèse]`.
- Le jeton du code vient de l'environnement connexion éteinte et de l'écran des jetons connexion allumée (`adr-025`, `req-043`).
- Le clone du back end n'est jamais monté dans un conteneur de session : l'auxiliaire git de chaque pod clone sa propre copie du code pour l'agent (`adr-024`, `adr-023`) ; ce que l'agent en fait n'est pas dans ce requirement.

## Décisions

- **d1** · 2026-11-01 · Le back end clone en lecture seule les repositories de code liés (architecture#d89) : l'exigence garde sa version qui clone, ac3 et ac10 compris. Une réécriture sans clone, faite le 2026-11-01 sur une mauvaise lecture d'une réponse du product owner, a été annulée. La liste des branches principales d'un repository lié est portée par ftr-004#d30.
  - Raison : Réponse du product owner [déclaré] (2026-11-01) : « ce sera avec clone ».
  - Décidé par : product owner d'agf-studio
- **d2** · 2026-11-06 · [hypothèse] L'exigence passe à active : sty-142 et sty-143 la construisent, sty-144 porte son interface dans le guide. Deux hypothèses à confirmer par le product owner : (1) connexion éteinte, la liste des repositories liés d'un espace est un fichier JSON par espace sous le dossier des données du poste (`~/.agf-studio/data` par défaut, configurable), jamais dans le vault, la liste restant la vérité et le clone sa matérialisation (adr-018, adr-025) ; (2) sur le profil local, le jeton du code est la variable `AGF_STUDIO_GITLAB_CODE_TOKEN` du poste, lue même sans la tranche runtime, pour que le poste du développeur puisse lier un repository.
  - Raison : Décidé par le product owner le 2026-11-06 (« JSON file per space like the guide skip »).
  - Décidé par : analyst (délégation du product owner, 2026-11-06)
- **d3** · 2026-11-06 · Passage au statut active confirmé : Si `replaces` est renseigné, le requirement remplacé devient `retired` dans le même changement. ; Si `provenance.verified` est false, le requirement reste signalé comme non vérifiée jusqu'à confirmation.
  - Raison : confirmé par analyst (délégation du product owner, 2026-11-06)
  - Décidé par : analyst (délégation du product owner, 2026-11-06)
