---
id: req-046
type: requirement
title: Suivre le setup guidé de l'espace
status: proposed
template_version: 1
kind: functional
provenance: null
slice: null
opportunities: []
features:
  - ftr-004
replaces: null
adrs:
  - adr-025
  - adr-023
---

# req-046 · Suivre le setup guidé de l'espace

## Requirement

Tant qu'un membre de l'espace n'a ni terminé ni sauté son guide de premier usage, le système doit lui montrer les quatre étapes du branchement de l'espace (connexions, repositories liés, inbox, démarrage), chacune faite ou à faire selon l'état actuel de l'espace, dans l'ordre qu'il choisit, en ouvrant d'abord la première étape non faite.
Quand toutes les étapes sont faites, le système doit remplacer le guide par la progression de l'espace (`req-047`).
Là où le remote du vault se lit avec le jeton du vault, le système doit montrer le changement d'une étape que cause une fusion faite sur un autre poste dans les 60 s qui suivent cette fusion.

## Critères d'acceptation

### ac1 · L'utilisateur de l'espace voit et fait chaque étape

```gherkin
Étant donné l'espace « ABC » dont les connexions ne sont pas faites, et un utilisateur de l'espace
Quand il ouvre son guide
Alors les quatre étapes sont montrées, connexions, repositories liés, inbox et démarrage, la première non faite ouverte
Et il peut faire l'étape des connexions comme n'importe quelle autre
```

### ac2 · Une étape faite pour l'espace l'est pour tous

```gherkin
Étant donné l'espace « ABC » dont le remote du vault se lit, et un membre qui affiche son guide, l'étape inbox à faire
Quand un collègue d'un autre poste fusionne un premier document dans « inbox/ » du vault
Alors, dans les 60 s qui suivent la fusion, l'étape inbox est montrée faite dans le guide du membre
Et le guide ouvre la première étape non faite
```

### ac3 · Chaque membre peut sauter son guide

```gherkin
Étant donné un membre de l'espace « ABC » dont le guide s'est arrêté à l'étape inbox
Quand il saute son guide
Alors l'espace s'ouvre pour lui sans le guide
Et le guide des autres membres ne change pas
Et les étapes déjà faites restent faites
```

### ac4 · Un guide sauté se reprend

```gherkin
Étant donné un membre qui a sauté son guide
Quand il le choisit dans la navigation
Alors son guide s'ouvre sur la première étape non faite
```

### ac5 · Une étape redevient à faire

```gherkin
Étant donné le poste avec la connexion éteinte, dont l'étape des connexions est faite, ses jetons vérifiés il y a plus de 15 minutes
Quand le jeton du code est révoqué dans GitLab
Et qu'un membre ouvre son guide
Alors les jetons de la configuration du poste sont vérifiés de nouveau
Et l'étape des connexions est montrée à faire, en disant que GitLab refuse le jeton du code
```

### ac6 · Les étapes se font dans n'importe quel ordre

```gherkin
Étant donné un membre dont le guide a pour seules étapes faites les connexions
Quand il fait l'étape démarrage avant l'étape inbox, en fusionnant un premier PRD
Alors l'étape démarrage est montrée faite
Et le guide ouvre l'étape repositories liés, la première non faite
```

### ac7 · Toutes les étapes faites

```gherkin
Étant donné l'espace « ABC » dont les quatre étapes sont faites
Quand un membre ouvre l'espace
Alors le guide ne s'affiche plus
Et la progression de l'espace s'affiche à sa place
```

### ac8 · Les connexions avec la connexion éteinte

```gherkin
Étant donné le poste avec la connexion éteinte, dont la configuration du poste donne le jeton GitHub et les deux jetons GitLab, acceptés au démarrage
Quand l'utilisateur ouvre son guide
Alors l'étape des connexions est montrée faite, sans saisie
Et si le jeton GitHub ou le jeton du code manque, l'étape est à faire et dit quelle variable de la configuration le donne
```

### ac9 · Les connexions avec la connexion allumée

```gherkin
Étant donné l'espace « ABC » avec la connexion allumée, dont le jeton du code est présent, se déchiffre et n'a pas atteint sa date d'expiration
Et dont le jeton du vault est présent mais ne se déchiffre plus avec la clé du poste
Quand un membre ouvre son guide
Alors l'étape des connexions est montrée à faire
Et quand le jeton du vault est saisi de nouveau, présent, déchiffrable et avant sa date d'expiration, l'étape est montrée faite
```

### ac10 · Les repositories liés suivent le clone du poste

```gherkin
Étant donné le poste dont le seul repository cloné et à jour est « api »
Quand un membre délie « api »
Alors l'étape des repositories liés est montrée à faire
Et quand un membre clone de nouveau « api », l'étape est montrée faite
```

### ac11 · Le vault s'ouvre par le jeton du vault seul

```gherkin
Étant donné le poste avec la connexion éteinte, dont la configuration donne le jeton GitHub et le jeton du code, acceptés, mais pas le jeton du vault
Et dont les credentials git du poste ouvrent le remote du vault
Quand l'utilisateur ouvre son guide
Alors l'étape des connexions est montrée à faire, et dit qu'il faut le jeton du vault
Et les credentials git du poste ne comptent pas : seul le jeton du vault, donné par la configuration du poste ou saisi par l'utilisateur de l'espace, ouvre le remote
```

## Hors périmètre

- Le contenu des étapes : les jetons (voir req-043, et adr-025 connexion éteinte), le clone d'un repository sur le poste (voir req-066 ; req-044 reste le choix de la tranche partagée), le dépôt d'un fichier dans l'inbox par une conversation (voir req-067).
- Les faits qui rendent chaque étape faite sont ceux de `ftr-004#d25` `[déclaré]` (product owner d'agf-studio, 2026-10-22) : connexions quand les deux jetons GitLab sont présents, se déchiffrent et n'ont pas atteint leur date d'expiration (connexion allumée), ou, connexion éteinte, quand le jeton GitHub et le jeton du code sont donnés et acceptés et que le remote du vault s'ouvre avec le jeton du vault, donné par la configuration du poste, jamais avec les credentials git du poste (`adr-025`, réponse du product owner d'agf-studio du 2026-11-01, voir la décision de `ftr-004` qui la porte) ; repositories liés quand au moins un repository déclaré est cloné et à jour sur le poste ; inbox quand au moins un document est dans « inbox/ » de la branche principale du vault ; démarrage quand un premier PRD y est fusionné.
- L'étape « configuration » est retirée du guide (`ftr-004#d25`).
- Le délai de 60 s suit `adr-023` : le remote relu au moins toutes les 30 s et le guide relu par le front toutes les 30 s.
- Connexion éteinte, les jetons de la configuration du poste sont vérifiés au démarrage, puis de nouveau à une lecture du guide quand la dernière vérification date de plus de 15 minutes `[hypothèse]` (`adr-025`).
- L'étape « lier un espace Neurones », qui attend sa propre feature (`ftr-004#d15`).
- La progression de la documentation (voir req-047).
