---
id: req-067
type: requirement
title: Joindre un fichier à une conversation pour le déposer dans l'inbox
status: proposed
template_version: 3
kind: functional
provenance: null
opportunities: []
features:
  - ftr-004
replaces: null
adrs:
  - adr-048
  - adr-070
  - adr-072
---

# req-067 · Joindre un fichier à une conversation pour le déposer dans l'inbox

## Requirement

Quand un membre joint un fichier à une conversation avec le super agent, le système doit l'écrire dans le dossier `inbox/` du worktree de la conversation, le montrer dans les changements proposés, ne le faire entrer dans la branche principale du vault que par la relecture et « OK », puis le laisser suivre le parcours habituel de l'inbox, où `agf-inbox` écrit son résumé.
Quand le fichier joint est une archive ZIP, le système doit la décompresser dans `inbox/<nom de l'archive>/` en gardant son arborescence, et chaque document décompressé suit le même parcours.
Si le fichier n'est pas d'un format admis ou dépasse 20 Mo, alors le système doit le refuser, dire la cause et ne rien écrire.
Si un document de même nom est déjà dans `inbox/`, alors le système doit le dire avant le « OK », et le « OK » remplace l'ancien, que l'historique git garde.
Si une archive dépasse 100 Mo une fois décompressée ou contient plus de 500 fichiers, si un de ses chemins sort de son dossier (« ../ », chemin absolu, lien symbolique), ou si elle est chiffrée ou illisible, alors le système doit refuser toute l'archive, dire la cause et ne rien écrire.
Si les changements contiennent un secret, alors le système doit ne faire aucun commit et le dire sans montrer le secret.

## Critères d'acceptation

### ac1 · Un fichier joint entre dans l'inbox par « OK »

```gherkin
Étant donné une conversation avec le super agent dans l'espace « ABC »
Quand un membre y joint le fichier « compte-rendu.pdf » de 2 Mo
Alors les changements proposés montrent « inbox/compte-rendu.pdf »
Et « inbox/compte-rendu.pdf » n'est pas dans la branche principale du vault
Et après « OK », « inbox/compte-rendu.pdf » est dans la branche principale du vault
```

### ac2 · Un format refusé

```gherkin
Étant donné une conversation avec le super agent
Quand un membre y joint le fichier « outil.exe »
Alors la conversation dit que ce format n'est pas admis et donne les formats admis
Et aucun changement n'est proposé
```

### ac3 · La borne de taille

```gherkin
Étant donné une conversation avec le super agent
Quand un membre y joint « a.pdf » de 20 Mo, puis « b.pdf » de 20 Mo et 1 octet
Alors « inbox/a.pdf » est dans les changements proposés
Et la conversation dit que « b.pdf » dépasse 20 Mo
Et « inbox/b.pdf » n'est dans aucun changement
```

### ac4 · Un document de même nom

```gherkin
Étant donné « inbox/compte-rendu.pdf » déjà dans la branche principale du vault
Quand un membre joint un autre fichier « compte-rendu.pdf »
Alors la conversation dit, avant le « OK », que le document « inbox/compte-rendu.pdf » sera remplacé
Et après « OK », « inbox/compte-rendu.pdf » est le nouveau fichier, et l'ancien reste dans l'historique git
```

### ac5 · Abandonner avant « OK » n'écrit rien

```gherkin
Étant donné une conversation où un membre a joint « compte-rendu.pdf » et l'archive « ateliers.zip »
Quand il abandonne la conversation sans « OK »
Alors ni « inbox/compte-rendu.pdf » ni le dossier « inbox/ateliers/ » n'est dans la branche principale du vault
```

### ac6 · Un secret dans le fichier joint

```gherkin
Étant donné un fichier « notes.txt » qui contient le jeton du vault du poste
Quand un membre le joint à une conversation
Alors aucun commit n'est fait
Et la conversation dit qu'un secret a été trouvé dans les changements, sans le montrer
```

### ac7 · Une archive ZIP décompressée dans son dossier

```gherkin
Étant donné l'archive « ateliers.zip » qui contient « atelier-1.md » et « annexes/plan.pdf »
Quand un membre la joint à une conversation
Alors les changements proposés montrent « inbox/ateliers/atelier-1.md » et « inbox/ateliers/annexes/plan.pdf »
Et « inbox/ateliers.zip » n'est dans aucun changement
Et rien de « inbox/ateliers/ » n'est dans la branche principale du vault avant le « OK »
```

### ac8 · Une archive trop grande décompressée ou trop de fichiers

```gherkin
Étant donné l'archive « gros.zip » de 5 Mo qui fait 101 Mo une fois décompressée, et l'archive « nombreux.zip » de 501 fichiers
Quand un membre joint chacune à une conversation
Alors la conversation dit, pour « gros.zip », qu'elle dépasse 100 Mo une fois décompressée, et pour « nombreux.zip », qu'elle dépasse 500 fichiers
Et aucun de leurs fichiers n'est dans un changement proposé
```

### ac9 · Un chemin qui sort du dossier de l'archive

```gherkin
Étant donné trois archives : « a.zip » avec l'entrée « ../../agf-method/config.toml », « b.zip » avec l'entrée « /etc/passwd », « c.zip » avec un lien symbolique vers « ../../ »
Quand un membre joint chacune à une conversation
Alors chaque archive est refusée en entier, et la conversation dit qu'un chemin sort du dossier de l'archive
Et aucun fichier n'est écrit dans le worktree de la conversation, ni dans « inbox/ » ni ailleurs
```

### ac10 · Une archive chiffrée ou illisible

```gherkin
Étant donné l'archive « protegee.zip », chiffrée par un mot de passe, et l'archive « abimee.zip », illisible
Quand un membre joint chacune à une conversation
Alors la conversation dit que « protegee.zip » est chiffrée et que « abimee.zip » ne se lit pas
Et aucun de leurs fichiers n'est dans un changement proposé
```

### ac11 · Une archive dans l'archive reste un fichier

```gherkin
Étant donné l'archive « lot.zip » qui contient « notes.md » et « ancien.zip »
Quand un membre la joint à une conversation
Alors les changements proposés montrent « inbox/lot/notes.md » et le fichier « inbox/lot/ancien.zip »
Et « ancien.zip » n'est pas décompressé
```

### ac12 · Un secret dans un fichier décompressé

```gherkin
Étant donné l'archive « ateliers.zip » dont le fichier « annexes/env.txt » contient le jeton du code du poste
Quand un membre la joint à une conversation
Alors aucun commit n'est fait
Et la conversation dit qu'un secret a été trouvé dans les changements, sans le montrer
```

## Hors périmètre

- Les formats admis `[hypothèse]` : `.md`, `.txt`, `.csv`, `.pdf`, `.docx`, `.xlsx`, `.pptx`, `.png`, `.jpg` et `.zip` ; la taille de 20 Mo par fichier joint, les 100 Mo et les 500 fichiers d'une archive décompressée `[hypothèse]` ; une archive dans l'archive gardée comme fichier, sans être décompressée `[hypothèse]`.
- Ce qui écrit le fichier dans le worktree, le back end ou l'agent, est à l'architecte (`adr-042`, `adr-066`) `[hypothèse]`.
- Le contrôle des secrets du diff est celui d'`adr-070`, avant chaque commit, contre tous les jetons du poste.
- Le résumé lui-même : `agf-inbox` l'écrit selon la méthode.
- Le dépôt dans l'inbox d'une page Neurones (voir `req-063`).
</content>
</invoke>
