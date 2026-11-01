---
id: req-066
type: requirement
title: Lier un repository de code déclaré par le vault et en montrer les informations clés
status: proposed
template_version: 4
kind: functional
provenance: null
slice: null
opportunities: []
features:
  - ftr-004
replaces: null
adrs:
  - adr-083
  - adr-087
  - adr-095
  - adr-097
---

# req-066 · Lier un repository de code déclaré par le vault et en montrer les informations clés

## Requirement

Quand un membre de l'espace lie un repository de code que le vault déclare, le système doit l'ajouter aux repositories liés de l'espace, avec le jeton du code en lecture seule et sans le cloner, et le montrer lié avec ses informations clés : la branche déclarée par le vault, la branche principale du remote, et le dernier commit de la branche déclarée (identifiant court, date, première ligne du message, auteur tel que git l'enregistre).
Quand le système relit le remote d'un repository lié, il doit mettre à jour ces informations clés.
Quand un membre délie un repository lié, le système doit le retirer des repositories liés.
Si aucun jeton du code n'est donné, alors le système doit refuser de lier sans rien ajouter et dire qu'il manque le jeton du code.
Si GitLab refuse le jeton du code, si le remote du repository ne répond pas ou si la branche déclarée n'existe pas sur le remote, alors le système doit refuser de lier, dire laquelle des causes s'applique, et ne rien ajouter aux repositories liés.
Si le repository demandé n'est pas déclaré par le vault, alors le système doit refuser de lier sans rien ajouter.
Si le vault ne déclare plus un repository lié, alors le système doit le délier.

## Critères d'acceptation

### ac1 · Un repository déclaré est lié avec ses informations clés

```gherkin
Étant donné un vault qui déclare les repositories « front » et « api », un jeton du code accepté par GitLab, et un dernier commit de la branche déclarée de « api »
Quand un membre de l'espace lie « api »
Alors « api » est montré lié
Et « api » montre la branche déclarée, la branche principale du remote, et l'identifiant court, la date, la première ligne du message et l'auteur de ce dernier commit
Et « front » n'est pas montré lié
```

### ac2 · Tout membre lie un repository

```gherkin
Étant donné un membre de l'espace « ABC » qui n'est pas tech lead, et un jeton du code accepté par GitLab
Quand il lie le repository déclaré « api »
Alors « api » est montré lié avec ses informations clés
```

### ac3 · ~~Un clone en retard est avancé à la relecture~~

Remplacé par ac15 : le back end ne garde aucun clone de repository de code (architecture#d88), il n'y a plus de clone à avancer.

### ac4 · Délier retire le repository des repositories liés

```gherkin
Étant donné le repository « api » lié
Quand un membre le délie
Alors « api » n'est plus montré lié
Et ses informations clés ne sont plus montrées
```

### ac5 · Pas de jeton du code

```gherkin
Étant donné un poste sans jeton du code
Quand un membre lie le repository déclaré « api »
Alors le système dit qu'il manque le jeton du code
Et « api » n'est pas ajouté aux repositories liés
```

### ac6 · Jeton du code refusé

```gherkin
Étant donné un jeton du code que GitLab refuse pour le repository « api »
Quand un membre lie « api »
Alors le système dit que GitLab refuse le jeton du code
Et « api » n'est pas ajouté aux repositories liés
```

### ac7 · Repository injoignable

```gherkin
Étant donné le repository déclaré « api » dont le remote ne répond pas
Quand un membre lie « api »
Alors le système dit que le repository « api » ne répond pas, sans dire que le jeton est refusé
Et « api » n'est pas ajouté aux repositories liés
```

### ac8 · Repository non déclaré

```gherkin
Étant donné un vault qui déclare seulement « front » et « api »
Quand un membre demande de lier « batch »
Alors le système refuse, en disant que le vault ne déclare pas « batch »
Et « batch » n'est pas ajouté aux repositories liés
```

### ac9 · Rien n'est écrit dans le repository

```gherkin
Étant donné le repository « api » lié
Quand un membre le lie, le relit, puis le délie
Alors aucun commit, aucune branch et aucun push n'est fait sur le remote de « api »
```

### ac10 · ~~Un clone interrompu par un arrêt du back end~~

Retiré : le back end ne garde aucun clone de repository de code (architecture#d88), il n'y a plus de clone à interrompre.

### ac11 · Jeton révoqué ou remote injoignable à la relecture

```gherkin
Étant donné le repository « api » lié avec ses informations clés
Quand le système relit le remote de « api » alors que GitLab refuse le jeton du code, ou que le remote ne répond pas
Alors la ligne de « api » dit laquelle des deux causes s'applique
Et « api » garde les dernières informations clés connues
Et l'étape des repositories liés ne change pas d'état
```

### ac12 · Un repository que le vault ne déclare plus

```gherkin
Étant donné le repository « api » lié
Quand une fusion retire « api » de la déclaration des repositories du vault
Et que le système relit le vault
Alors « api » n'est plus montré lié ni proposé
```

### ac13 · La branche déclarée n'existe pas

```gherkin
Étant donné le repository déclaré « api », dont la branche déclarée « main » n'existe pas sur son remote
Quand un membre lie « api »
Alors le système dit que la branche « main » n'existe pas sur le remote de « api »
Et « api » n'est pas ajouté aux repositories liés
```

### ac14 · Deux « Lier » en même temps

```gherkin
Étant donné deux membres qui affichent l'étape des repositories liés, « api » non lié
Quand ils lient « api » en même temps
Alors « api » est ajouté une seule fois aux repositories liés
Et « api » est montré lié pour les deux membres, sans erreur pour aucun
```

### ac15 · Les informations clés suivent le remote

```gherkin
Étant donné le repository « api » lié, et un nouveau commit poussé ensuite sur la branche déclarée de son remote
Quand le système relit le remote de « api »
Alors « api » montre l'identifiant court, la date, la première ligne du message et l'auteur du nouveau commit
Et « api » reste montré lié
```

## Hors périmètre

- Tranche locale : ce requirement est l'étape « repositories liés » du guide de premier usage (`ftr-004#d25`) ; `req-044` reste le choix des repositories liés de la tranche partagée.
- Aucun clone de repository de code dans le back end : le code est cloné par l'auxiliaire git à la création de chaque pod de session, ce que l'agent en fait n'est pas dans ce requirement (`adr-083`, `adr-087`, `architecture#d88`).
- La liste des repositories liés de l'espace fait foi (`adr-097`) ; le remote se relit au moins toutes les 30 s, avec le vault (`adr-095`).
- Une relecture qui échoue garde les dernières informations clés connues et la ligne dit la cause ; l'étape des connexions, elle, revoit le jeton du code (`req-046#ac5`) `[hypothèse]`.
- Le jeton du code vient de l'environnement connexion éteinte et de l'écran des jetons connexion allumée (`adr-087`, `req-043`).
- Le moyen de lire ces informations sur le remote sans clone n'est pas décidé ici : c'est un choix d'architecture.

## Décisions

- **d1** · 2026-11-01 · Réécriture de l'exigence (aucun critère n'est utilisé par une story `done`) : l'étape « repositories liés » montre un repository lié avec ses informations clés (branche déclarée par le vault, branche principale du remote, dernier commit de la branche déclarée : identifiant court, date, première ligne du message, auteur tel que git l'enregistre), sans clone de code dans le back end. ac3 est remplacé par ac15, ac10 est retiré, ac1, ac2, ac4 à ac9 et ac11 à ac14 sont reformulés dans le même sens. Le contrat space-code-repositories, sc-012 et les stories de ftr-004 qui citent ces critères sont à reprendre. Le reste des informations clés est à préciser par le product owner (question q1).
  - Raison : Réponse du product owner [déclaré] (2026-11-01) : « J'aimerais bien « lié » accompagné des info clés du repo : branches principales, dernier commit, etc.. », après sa confirmation que le back end ne garde pas de clone de code (architecture#d88).
  - Décidé par : product owner d'agf-studio
