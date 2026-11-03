---
id: req-055
type: requirement
title: Conserver les journaux d'agf-method écrits dans une session d'agent
status: retired
template_version: 4
kind: functional
provenance: null
slice: null
opportunities: []
features:
  - ftr-002
replaces: null
adrs:
  - adr-018
---

# req-055 · Conserver les journaux d'agf-method écrits dans une session d'agent

## Requirement

Quand une session d'agent se termine, le système doit conserver les journaux qu'agf-method a écrits dans `agf-method/logs/` de son worktree (usage, feedbacks, snapshots), tels quels, rattachés à l'espace et à la date, pour que les responsables de la méthode puissent les lire.
Si la session se termine sans avoir écrit de journal, alors le système ne doit rien conserver ni signaler d'erreur.

## Critères d'acceptation

### ac1 · Les journaux d'une session sont conservés

```gherkin
Étant donné une conversation dont la session d'agent a écrit un fichier d'usage et un fichier de feedback dans agf-method/logs/ de son worktree
Quand la conversation se termine et son conteneur est détruit
Alors les deux fichiers sont conservés par la plateforme avec le trigramme de l'espace et la date du jour
Et leur contenu est identique à celui écrit par agf-method
```

### ac2 · Une session sans journal

```gherkin
Étant donné une conversation dont la session d'agent n'a rien écrit dans agf-method/logs/
Quand la conversation se termine
Alors rien n'est conservé pour cette conversation
Et aucune erreur n'est affichée
```

### ac3 · Les journaux ne sont pas dans le vault

```gherkin
Étant donné une conversation fusionnée par « OK »
Quand la branche principale du vault est lue
Alors elle ne contient aucun fichier de agf-method/logs/
```

## Hors périmètre

- Lire, agréger ou exploiter ces journaux : ils sont destinés aux responsables de la méthode, hors d'agf-studio.
- Le format des journaux, qui appartient à agf-method (`agf-method/help/privacy.md`).

## Décisions

- **d1** · 2026-11-01 · Exigence retirée : aucun journal d'agf-method n'est copié dans MongoDB ni conservé par agf-studio (architecture#d56, confirmé par le product owner le 2026-11-01). sty-030, qui la portait, est abandonnée.
  - Raison : Réponse du product owner [déclaré] (2026-11-01) : « pas de copie dans Mongo ».
  - Décidé par : product owner d'agf-studio
- **d2** · 2026-11-01 · Passage au statut retired confirmé : Soit elle est remplacée par un requirement `active` (qui la nomme dans `replaces`), soit chaque feature de `features` est `dropped`, soit le comportement a été supprimé par une feature `done`. ; Le fichier est conservé, jamais supprimé.
  - Raison : confirmé par product owner d'agf-studio
  - Décidé par : product owner d'agf-studio
