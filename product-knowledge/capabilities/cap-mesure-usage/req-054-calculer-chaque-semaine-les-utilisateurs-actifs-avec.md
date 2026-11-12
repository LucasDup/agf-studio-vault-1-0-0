---
id: req-054
type: requirement
title: Calculer chaque semaine les utilisateurs actifs avec un agent
status: proposed
template_version: 4
kind: functional
provenance: null
slice: null
opportunities: []
features: [ftr-002, ftr-014]
replaces: null
adrs:
  - adr-018
  - adr-019
---

# req-054 · Calculer chaque semaine les utilisateurs actifs avec un agent

## Requirement

Le système doit calculer out-001 pour chaque semaine calendaire à partir des événements d'usage que le UsageEventPort d'adr-018 écrit pour chaque message d'utilisateur, chacun avec un pseudonyme stable de l'utilisateur, sans rôle et sans qu'aucune identité n'apparaisse dans les données d'usage ; out-001 compte les pseudonymes distincts, sans distinguer de rôle ; les autres événements d'usage (connexion, ouverture d'un espace, « OK ») viennent avec la tranche partagée (`cap-mesure-usage#d2`).
Le décompte d'un utilisateur présent dans plusieurs espaces est `req-057`, de la tranche partagée (`prd#d32`).

## Critères d'acceptation

### ac1 · Un utilisateur compte une fois par semaine

```gherkin
Étant donné un utilisateur qui envoie un message à un agent dans deux conversations de l'espace « ABC », l'une le lundi et l'autre le jeudi de la même semaine calendaire
Et un second utilisateur qui ouvre l'application cette semaine-là sans envoyer de message à un agent
Quand out-001 est calculé pour cette semaine
Alors out-001 vaut 1 pour cette semaine
```

### ac2 · Le pseudonyme est stable et aucune identité n'apparaît

```gherkin
Étant donné un utilisateur « dev-a » qui envoie un message à un agent pendant deux semaines calendaires
Quand les données d'usage de ces deux semaines sont consultées
Alors ses événements portent le même pseudonyme et aucun rôle
Et ni « dev-a » ni aucune autre identité n'apparaît dans les données d'usage
```

### ac3 · Une semaine sans donnée est signalée manquante

```gherkin
Étant donné une semaine calendaire pour laquelle aucune conversation n'est enregistrée et la mesure n'a pas tourné
Quand out-001 est consulté pour cette semaine
Alors la semaine est signalée comme manquante et n'est pas comptée à zéro
```

**ac4 · retiré.** « Un utilisateur présent dans deux espaces compte une fois » passe à `req-057#ac1`, de la tranche partagée (`prd#d32`). Son numéro n'est pas réutilisé.

## Décisions

_3 décisions remplacées, voir l'historique._

- **d4** · 2026-11-03 · [document] Conséquence de la décision du product owner (ftr-014#d4, out-001#d3 : out-001 abandonne le rôle, [déclaré] 2026-11-03) : le requirement et ses critères ac1 et ac2 sont réécrits pour un décompte par pseudonyme seul, sans distinction entre product owner et business analyst, à partir des événements d'usage écrits par le UsageEventPort d'adr-018 (cap-mesure-usage#d3). ac1 : un utilisateur qui envoie un message à un agent dans deux conversations de la semaine et un second utilisateur qui ouvre l'application sans message donnent toujours out-001 = 1. ac2 : les événements portent le même pseudonyme, sans rôle ni identité. ac3 est inchangé. Le libellé d'ac1 de req-054#d2 est remplacé ; le retrait d'ac4 et la création de req-057 qu'elle consignait restent acquis.
  - Raison : Correction d'un requirement non draft (proposed) : le texte d'un critère ne change que par remplacement, donc par une décision. La substance est la décision du product owner ; le libellé est le travail de l'analyste, exécution headless [hypothèse] : ac1 garde sa forme (un compte à 1) avec un second utilisateur sans rôle. req-054#d3, écrite par erreur avec une attribution au product owner, est remplacée par cette décision.
  - Alternatives écartées : Garder le rôle dans les événements : écarté par le product owner.
  - Remplace : req-054#d3
  - Décidé par : exécution headless
