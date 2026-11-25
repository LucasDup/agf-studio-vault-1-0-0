---
id: req-063
type: requirement
title: Importer une page Neurones liée dans l'inbox
status: proposed
template_version: 1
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
  - adr-025
---

# req-063 · Importer une page Neurones liée dans l'inbox

## Requirement

Quand un membre importe une page racine liée, le système doit relire dans Neurones, au moment de l'import, cette page et ses pages filles, et les copier dans le dossier `inbox/neurones-cache/<identifiant de la page racine>/` du vault, un fichier par page nommé par l'identifiant de la page, avec l'adresse de la page et la date de cette lecture, par une conversation relue et validée par « OK », puis les laisser suivre le parcours habituel de l'inbox, où `agf-inbox` écrit leur résumé.
Si une page a déjà été importée, alors le système doit remplacer sa copie par la version actuelle, l'historique git gardant l'ancienne, et retirer les fichiers et les résumés des pages qui ne sont plus dans l'arborescence de la page racine.
Si une page fille ne se lit pas, alors le système doit la nommer avant le « OK » et importer les autres pages.
Si au moins un membre de l'espace ne peut pas lire une page importée avec son token Neurones, alors le système doit le dire avant le « OK » et l'écrire dans la description du changement proposé.
Si la page demandée n'est pas une page racine liée de l'espace, alors le système doit refuser l'import sans rien écrire.

## Critères d'acceptation

### ac1 · Importer une page liée

```gherkin
Étant donné l'espace démo dont la page 12345 « Référentiel métier » est liée, avec deux pages filles, et « dev-a » qui a un token Neurones valide
Quand « dev-a » importe la page 12345, puis valide le changement par « OK »
Alors le dossier « inbox/neurones-cache/12345/ » contient un fichier par page, nommé par l'identifiant de la page, pour la page racine et ses deux pages filles
Et chaque fichier dit d'où il vient, avec l'adresse de la page dans Neurones et la date de l'import
```

### ac2 · Le parcours habituel de l'inbox

```gherkin
Étant donné la page 12345 importée dans « inbox/neurones-cache/12345/ »
Quand un membre demande de traiter l'inbox
Alors agf-inbox écrit le résumé de chaque page importée, comme pour un document déposé à la main
```

### ac3 · Réimporter une page

```gherkin
Étant donné la page 12345 importée le 2026-10-22, puis modifiée dans Neurones
Quand « dev-a » l'importe de nouveau, puis valide par « OK »
Alors le fichier de la page 12345 contient la version actuelle, avec la nouvelle date d'import
Et l'ancienne version reste dans l'historique git du vault
```

### ac4 · Une arborescence tronquée

```gherkin
Étant donné la page 12345 dont l'arborescence dépasse la profondeur ou le nombre de pages que le lecteur lit
Quand « dev-a » l'importe
Alors la conversation dit que l'import a été tronqué, et à quelle limite, avant le « OK »
```

### ac5 · Rien n'entre sans « OK »

```gherkin
Étant donné « dev-a » qui a lancé l'import de la page 12345
Quand il refuse le changement ou abandonne la conversation
Alors rien n'est écrit dans « inbox/neurones-cache/ » sur la branche principale
```

### ac6 · Un import impossible

```gherkin
Étant donné « dev-a » sans token Neurones valide, ou Neurones qui ne répond pas en 10 s à un appel
Quand il importe la page 12345
Alors la conversation dit la cause, comme pour une lecture (req-062)
Et rien n'est écrit dans le vault
```

### ac7 · Seule une page racine liée s'importe

```gherkin
Étant donné l'espace démo dont la page 12345 est la seule page racine liée, avec sa page fille 12346, et la page 99999 qui n'est pas liée
Quand « dev-a » demande d'importer la page 99999, ou la page 12346 seule
Alors le système dit que seule une page racine liée s'importe, avec ses pages filles
Et rien n'est écrit dans le vault
```

### ac8 · Une page disparue de l'arborescence

```gherkin
Étant donné la page 12345 importée avec ses pages filles 12346 et 12347, chacune avec son résumé
Et la page 12347 supprimée de Neurones ou déplacée hors de l'arborescence de 12345
Quand « dev-a » réimporte la page 12345, puis valide par « OK »
Alors le fichier de la page 12347 et son résumé sont retirés de « inbox/neurones-cache/12345/ »
Et les fichiers des pages 12345 et 12346 sont remplacés par leur version actuelle
```

### ac9 · Une page renommée garde son fichier

```gherkin
Étant donné la page fille 12346 importée sous le titre « Règles de facturation », puis renommée « Règles de facturation 2027 » dans Neurones
Quand « dev-a » réimporte la page 12345, puis valide par « OK »
Alors la page 12346 est toujours dans le fichier nommé par l'identifiant 12346, avec son nouveau titre
Et aucun autre fichier n'est créé pour elle
```

### ac10 · Une page fille illisible

```gherkin
Étant donné la page 12345 liée, dont « dev-a » peut lire la page fille 12346 mais pas la page fille 12347
Quand « dev-a » importe la page 12345
Alors la conversation nomme la page 12347 comme non importée, faute de droit, avant le « OK »
Et après le « OK », les pages 12345 et 12346 sont importées
```

### ac11 · Une page que d'autres membres ne peuvent pas lire

```gherkin
Étant donné la page 12345 liée, que « dev-a » peut lire et que « dev-b », membre de l'espace démo, ne peut pas lire avec son token Neurones
Quand « dev-a » importe la page 12345
Alors la conversation dit, avant le « OK », que le contenu importé sera lisible dans le vault par des membres qui ne peuvent pas lire la page dans Neurones
Et la description du changement proposé le dit aussi
```

### ac12 · Chaque import relit Neurones

```gherkin
Étant donné la page 12345 lue par le super agent le 2026-10-20, puis modifiée dans Neurones
Quand « dev-a » l'importe le 2026-10-22, puis valide par « OK »
Alors le fichier de la page 12345 contient la version lue dans Neurones au moment de l'import, pas celle du cache
Et la date de l'import est le 2026-10-22
```

### ac13 · Sans connexion

```gherkin
Étant donné le poste avec la connexion éteinte
Quand l'utilisateur demande d'importer une page liée
Alors la conversation dit qu'agf-studio ne lit pas Neurones sans connexion, et que la page s'importe depuis VS Code avec le token rangé dans « agf-method/.env »
Et rien n'est écrit dans le vault
```

## Hors périmètre

- Une synchronisation périodique : l'import se fait à la demande.
- Les membres qui ne peuvent pas lire une page sont ceux dont le token, vérifié par le back end comme pour la liste des pages liées (`adr-006`), ne la lit pas ; un membre sans token n'est pas compté `[hypothèse]`.
- Les pièces jointes des pages : le lecteur d'agf-method ne copie que le texte `[hypothèse]`.
- Le dossier `inbox/neurones-cache/` et la copie depuis le cache d'agf-method demandent un changement d'agf-method, remonté par `ftr-009` `[hypothèse]`.
