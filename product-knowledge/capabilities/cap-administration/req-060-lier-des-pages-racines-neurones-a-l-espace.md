---
id: req-060
type: requirement
title: Lier des pages racines Neurones à l'espace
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

# req-060 · Lier des pages racines Neurones à l'espace

## Requirement

Quand un membre de l'espace lie une page Neurones par son adresse ou son identifiant, le système doit vérifier qu'il peut la lire avec son token Neurones, puis la déclarer dans la configuration d'agf-method du vault comme page racine liée, avec son titre, par une conversation relue et validée par « OK ».
Le système doit lister les pages racines liées de l'espace à tous ses membres, chacune avec son titre, relu dans Neurones à chaque affichage avec le token du membre qui consulte, ou le titre enregistré au lien quand ce membre ne peut pas la lire, et un lien vers Neurones, et permettre d'en délier une de la même façon.
Si l'adresse n'est pas une page de Neurones ou l'identifiant n'est pas un nombre, si la page est introuvable ou ne se lit pas avec le token du membre, si elle est déjà liée, ou si elle est la page fille ou la page parente d'une page racine déjà liée, alors le système doit le dire sans rien déclarer.
Si une autre conversation a lié la même page entre-temps, alors le système doit refuser le « OK » en disant que la page est déjà liée, sans rien déclarer en double.

## Critères d'acceptation

### ac1 · Lier une page lisible

```gherkin
Étant donné un membre de l'espace démo avec un token Neurones valide, et la page Neurones 12345 « Référentiel métier » qu'il peut lire
Quand il lie la page 12345, puis valide le changement par « OK »
Alors la configuration d'agf-method du vault déclare la page 12345 comme page racine liée
Et la liste des pages liées de l'espace montre « Référentiel métier » avec un lien vers Neurones, pour tous les membres
```

### ac2 · Une adresse hors de Neurones

```gherkin
Étant donné un membre de l'espace démo
Quand il lie l'adresse « https://exemple.com/page »
Alors le système dit que seule une page de Neurones peut être liée
Et rien n'est déclaré
```

### ac3 · Une page que le membre ne peut pas lire

```gherkin
Étant donné un membre dont le token Neurones ne donne pas accès à la page 67890
Quand il lie la page 67890
Alors le système dit que son token n'a pas le droit de lire cette page
Et rien n'est déclaré
```

### ac4 · Une page déjà liée

```gherkin
Étant donné l'espace démo dont la page 12345 est déjà liée
Quand un membre lie de nouveau la page 12345
Alors le système dit que la page est déjà liée
Et la configuration ne change pas
```

### ac5 · Délier une page

```gherkin
Étant donné l'espace démo dont la page 12345 est liée
Quand un membre la délie, puis valide le changement par « OK »
Alors la page 12345 n'est plus déclarée dans la configuration
Et les fichiers déjà importés de cette page restent dans l'inbox
```

### ac6 · Neurones injoignable

```gherkin
Étant donné que Neurones ne répond pas en 10 s
Quand un membre lie une page
Alors le système dit que Neurones est injoignable
Mais il ne dit pas que le membre n'a pas le droit de lire la page
```

### ac7 · Une page liée qu'un autre membre ne peut pas lire

```gherkin
Étant donné la page 12345 liée par un membre, et un autre membre dont le token ne donne pas accès à cette page
Quand l'autre membre affiche la liste des pages liées
Alors la page 12345 est listée avec son titre
Et elle est marquée illisible avec son token
```

### ac8 · Une page introuvable

```gherkin
Étant donné un membre de l'espace démo avec un token Neurones valide
Quand il lie la page 55555, que Neurones dit introuvable
Alors le système dit que la page est introuvable ou que son token n'a pas le droit de la lire
Et rien n'est déclaré
```

### ac9 · Deux liens de la même page en même temps

```gherkin
Étant donné deux membres de l'espace démo qui lient chacun la page 12345 dans leur propre conversation
Quand le premier valide par « OK », puis le second valide par « OK »
Alors le « OK » du second est refusé avec un message qui dit que la page est déjà liée
Et la configuration déclare la page 12345 une seule fois
```

### ac10 · Une page fille d'une page racine liée

```gherkin
Étant donné l'espace démo dont la page 12345 est liée, et sa page fille 12346
Quand un membre lie la page 12346
Alors le système dit que la page 12346 est déjà lue avec la page racine liée 12345
Et rien n'est déclaré
```

### ac11 · Une page parente d'une page racine liée

```gherkin
Étant donné l'espace démo dont la page 12345 est liée, et sa page parente 12000
Quand un membre lie la page 12000
Alors le système dit que la page 12000 contient la page racine liée 12345, qu'il faut délier d'abord
Et rien n'est déclaré
```

### ac12 · Une adresse sans « https:// »

```gherkin
Étant donné un membre de l'espace démo, et l'adresse de la page 12345 écrite sans « https:// » devant l'hôte de Neurones
Quand il lie cette adresse, puis valide le changement par « OK »
Alors la page 12345 est déclarée comme page racine liée, comme avec l'adresse complète
```

### ac13 · Un identifiant mal formé

```gherkin
Étant donné un membre de l'espace démo
Quand il lie l'identifiant « 12a45 »
Alors le système dit qu'un identifiant de page Neurones est un nombre, sans appel à Neurones
Et rien n'est déclaré
```

### ac14 · Le titre suit Neurones

```gherkin
Étant donné l'espace démo dont la page 12345 a été liée sous le titre « Référentiel métier », puis renommée « Référentiel métier 2027 » dans Neurones
Quand un membre qui peut la lire affiche la liste des pages liées
Alors la page 12345 est listée sous le titre « Référentiel métier 2027 »
Et un membre qui ne peut pas la lire la voit sous le titre « Référentiel métier »
```

### ac15 · Sans connexion

```gherkin
Étant donné le poste avec la connexion éteinte
Quand l'utilisateur veut lier une page Neurones dans agf-studio
Alors le système dit qu'agf-studio ne lit pas Neurones sans connexion, et que les pages se lisent depuis VS Code avec le token rangé dans « agf-method/.env »
Et rien n'est déclaré
```

## Hors périmètre

- Le token Neurones de chaque membre : `req-061`.
- La lecture des pages liées par le super agent : `req-062` ; leur import dans l'inbox : `req-063`.
- Neurones répond sans doute de la même façon à une page qui n'existe pas et à une page que le token ne peut pas voir `[hypothèse]` : le message d'ac8 couvre les deux causes ; ac3 vaut quand Neurones dit que le droit manque.
- Le délai de 10 s vaut pour chaque appel à Neurones.
- La déclaration se fait par un script d'agf-method, que la méthode n'a pas encore : la lacune est remontée à agf-method `[hypothèse]` (`ftr-009`).
