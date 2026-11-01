---
id: ftr-014
type: feature
title: Faire évoluer son produit sur la plateforme partagée
status: draft
template_version: 7
slice: null
kpis: [kpi-001]
depends_on: [ftr-002]
---

# ftr-014 · Faire évoluer son produit sur la plateforme partagée

## Pourquoi

ftr-002 livre la conversation avec le super agent sur le poste (tranche locale, `prd#d32`). Ce qui n'a de sens qu'avec des utilisateurs, une persistance et un serveur partagé est séparé d'elle : la liste et la reprise des conversations avec leur rétention, la mesure de `kpi-001`, la conservation des journaux d'agf-method, et le parcours de plateforme d'`adr-083` à `adr-086` (un pod par conversation, une branche poussée après chaque commit approuvé, rebase en avance rapide seule, conflit résolu par le super agent et arbitré par l'utilisateur, contrôle de tout le vault comparé à la branche principale) `[déclaré]` (product owner, 2026-11-01).

## Résultat attendu

Les membres d'une équipe retrouvent leurs conversations sur le serveur partagé, reprennent celles qui sont abandonnées tant que leur rétention n'est pas échue, et l'équipe mesure `kpi-001` à partir de ces conversations.

| KPI | Valeur de départ | Cible | Date cible | Garde-fou |
|---|---|---|---|---|
| kpi-001 | référence de kpi-001 (0 par semaine) | chaque membre de l'équipe d'agf-studio actif avec le super agent chaque semaine, pendant quatre semaines consécutives `[déclaré]` (`kpi-001#d1`) | les quatre semaines consécutives comptées à partir de la première semaine entière qui suit le passage de ftr-014 à `done` | repris de ftr-002 (`kpi-001#d1`) |

## Périmètre

**Dans le périmètre**

- La liste des conversations avec leur état et la reprise d'une conversation abandonnée dont la rétention n'est pas échue (`req-053`).
- La mesure de `kpi-001` sur les conversations avec un pseudonyme stable (`req-054`, `cap-mesure-usage#d2`).
- La conservation des journaux d'agf-method d'une session après la fin de la conversation (`req-055`, `adr-054`).
- Le parcours de plateforme de la fin de workflow : pod par conversation pour toute sa vie, branche poussée après chaque commit approuvé, rebase et avance rapide seule, résolution de conflit par le super agent, contrôle de tout le vault (`adr-083`, `adr-084`, `adr-085`, `adr-086`) `[hypothèse]`, à découper à l'acceptation.

**Hors périmètre**

- La conversation locale et sa fin de workflow sur le poste : ftr-002.
- Inviter un membre dans une conversation (`req-052`), la connexion et l'habilitation : tranche partagée (`ftr-001`).

**Contraintes**

- Elle commence quand l'auxiliaire git et le pod Docker d'`adr-087` existent (`architecture#q43`, `architecture#q44`).
- Les accords de l'entreprise sur EKS, MongoDB et la sécurité sont attendus (`architecture#q27` à `architecture#q31`).

## Évolutions d'interface

Aucune évolution d'interface connue : les contrats de la conversation restent ceux de ftr-002 ; les évolutions de la tranche plateforme s'écrivent à l'acceptation.

## Terminé quand

1. Une conversation abandonnée se reprend depuis la liste des conversations tant que sa rétention n'est pas échue (`req-053#ac2`).
2. `kpi-001` de la semaine compte une fois un utilisateur qui a parlé au super agent, et les journaux d'agf-method de la session sont conservés après la fin de la conversation (`req-054#ac1`, `req-055#ac1`).

## Hypothèses

- Le contenu précis de la tranche plateforme (hors sty-028, sty-029, sty-030) se fixe à l'acceptation de la feature, quand l'auxiliaire git d'`adr-087` existera [hypothèse].

## Décisions

- **d1** · 2026-11-01 · ftr-014 est créée à partir de la tranche plateforme de ftr-002 (décision ftr-002 du 2026-11-01) : elle reçoit sty-028, sty-029, sty-030 et kpi-001. Elle reste en brouillon : son périmètre se fixe quand l'auxiliaire git et le pod Docker d'adr-087 existeront et que l'entreprise aura répondu sur EKS, MongoDB et la sécurité (architecture#q27 à q31).
  - Raison : Consigner l'origine de la feature et ce qu'elle attend avant son acceptation.
  - Décidé par : PM
