---
id: req-050
type: requirement
title: Bloquer une fusion en conflit ou en erreur de contrôle
status: proposed
template_version: 3
kind: functional
provenance: null
opportunities: []
features:
  - ftr-002
replaces: null
adrs:
  - adr-049
  - adr-048
---

# req-050 · Bloquer une fusion en conflit ou en erreur de contrôle

## Requirement

Si, après « OK », l'agent ne sait pas résoudre un conflit avec la branche principale du vault ou le contrôle de cohérence trouve une erreur, identifiant en double compris, alors le système doit ne rien fusionner et dire dans la conversation la cause du blocage.
Quand l'agent a résolu un conflit après « OK », le système doit montrer de nouveau les changements résolus en diff à relire et ne les fusionner qu'après un nouveau « OK » sur ce contenu.

## Critères d'acceptation

### ac1 · Conflit non résolu

```gherkin
Étant donné une conversation qui modifie le requirement « Export »
Et une autre modification de « Export » fusionnée entre-temps dans la branche principale, que l'agent ne sait pas concilier
Quand un participant clique « OK »
Alors aucun changement de la conversation n'est fusionné
Et la conversation dit que « Export » est en conflit
```

### ac2 · Identifiant en double

```gherkin
Étant donné une conversation qui crée un requirement req-050
Et un autre req-050 fusionné entre-temps dans la branche principale
Quand un participant clique « OK »
Alors aucun changement de la conversation n'est fusionné
Et la conversation dit que l'identifiant req-050 est en double
```

### ac3 · Autre erreur du contrôle de cohérence

```gherkin
Étant donné une conversation dont un changement fait échouer le contrôle de cohérence d'agf-method
Quand un participant clique « OK »
Alors aucun changement de la conversation n'est fusionné
Et la conversation affiche l'erreur trouvée par le contrôle
```

### ac4 · Un conflit résolu demande un nouveau « OK »

```gherkin
Étant donné une conversation qui modifie le requirement « Export »
Et une autre modification de « Export » fusionnée entre-temps dans la branche principale, que l'agent concilie
Quand un participant clique « OK » et que l'agent a résolu le conflit
Alors aucun changement de la conversation n'est encore fusionné
Et la conversation montre en diff le contenu résolu de « Export », à relire
Et les changements ne sont fusionnés qu'après un nouveau « OK » sur ce contenu
```

## Hors périmètre

- La fusion nominale après « OK » (voir req-049).
- Le nouveau « OK » après une résolution de conflit est la décision `ftr-002#d10`.

## Décisions

- **d1** · 2026-10-23 · Verdict global : excellent — seconde passe de la revue de spécification de ftr-002 : req-050#ac4 (nouveau « OK » après une résolution de conflit) est cité par sty-025, et la phrase EARS le porte. Un constat faible : la section « Hors périmètre » range encore le nouveau « OK » après résolution (ftr-002#d10), que req-050#ac4 met dans le périmètre ; la ligne est à retirer.
  - Raison : Revue de spécification de l'usine, seconde passe après la correction, exécution headless par le rôle reviewer, le 2026-10-23 (lentilles critique et cas limites).
  - Décidé par : reviewer
