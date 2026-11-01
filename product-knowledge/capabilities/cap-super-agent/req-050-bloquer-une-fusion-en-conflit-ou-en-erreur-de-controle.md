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
  - adr-086
  - adr-084
  - adr-082
---

# req-050 · Bloquer une fusion en conflit ou en erreur de contrôle

## Requirement

Si, après « OK », la fusion rencontre un conflit avec la branche principale du vault, ou si le contrôle de cohérence trouve une erreur, identifiant en double compris, alors le système doit ne rien fusionner et dire dans la conversation la cause du blocage.
Quand le super agent a résolu un conflit, le système doit montrer les changements résolus en diff à relire et ne les faire entrer dans la branche principale qu'après l'approbation de l'utilisateur.

## Critères d'acceptation

### ac1 · Conflit non résolu

```gherkin
Étant donné une conversation qui modifie le requirement « Export »
Et une autre modification de « Export » fusionnée entre-temps dans la branche principale, en conflit avec celle de la conversation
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

### ac4 · Un conflit résolu demande l'approbation de l'utilisateur

```gherkin
Étant donné une conversation qui modifie le requirement « Export »
Et une autre modification de « Export » fusionnée entre-temps dans la branche principale, que le super agent concilie
Quand un participant clique « OK » et que le super agent a résolu le conflit
Alors aucun changement de la conversation n'est encore dans la branche principale
Et la conversation montre en diff le contenu résolu de « Export », à relire
Et les changements n'entrent dans la branche principale qu'après l'approbation de ce contenu par l'utilisateur
```

## Hors périmètre

- La fusion nominale après « OK » (voir req-049).
- Sur le poste, le conflit n'est pas résolu par l'agent : la fusion s'arrête et la conversation est libérée (adr-082, tranche locale) ; la résolution par le super agent est la tranche plateforme (adr-084, adr-086).

## Décisions

- **d1** · 2026-10-23 · Verdict global : excellent — seconde passe de la revue de spécification de ftr-002 : req-050#ac4 (nouveau « OK » après une résolution de conflit) est cité par sty-025, et la phrase EARS le porte. Un constat faible : la section « Hors périmètre » range encore le nouveau « OK » après résolution (ftr-002#d10), que req-050#ac4 met dans le périmètre ; la ligne est à retirer.
  - Raison : Revue de spécification de l'usine, seconde passe après la correction, exécution headless par le rôle reviewer, le 2026-10-23 (lentilles critique et cas limites).
  - Décidé par : reviewer
- **d2** · 2026-11-01 · Exigence, ac1 et ac4 amendés : un conflit arrête la fusion (sur le poste, adr-082, l'agent n'est pas sollicité et la conversation est libérée) ; quand le super agent a résolu un conflit (plateforme, adr-084, adr-086), les changements résolus sont montrés en diff et n'entrent dans la branche principale qu'après l'approbation de l'utilisateur, sans second « OK ». La décision ftr-002#d10 (nouveau « OK » après conflit résolu) ne vaut plus ; la ligne « Hors périmètre » qui la citait est remplacée. Les adr citées deviennent adr-086, adr-084, adr-082. Approuvé par le product owner le 2026-11-01 [déclaré].
  - Raison : Le parcours livré en local et la règle plateforme d'adr-084 ne demandent pas de second « OK » après une résolution de conflit.
  - Décidé par : analyst
- **d3** · 2026-11-01 · req-050 reste proposée à l'issue de sty-025 (done) : ses critères ac1, ac2 et ac3 sont livrés sur le poste, mais ac4 (le super agent résout le conflit, l'utilisateur approuve le contenu résolu) est la règle plateforme d'adr-084 et d'adr-086, que sty-025 ne livre pas (sty-025#d12). Le script d'activation compte ac4 comme cité par une story done ; l'activer maintenant serait faux. Elle sera activée quand une story de ftr-014 livrera ac4. À revoir par le product owner [hypothèse].
  - Raison : Une exigence active doit dire vrai : ac4 n'est pas livré.
  - Décidé par : analyst
