---
id: ftr-004
type: feature
title: Mettre en route et compléter sa documentation, guidé
status: draft
template_version: 4
kpis: [kpi-001]
depends_on: [ftr-001, ftr-002]
---

# ftr-004 · Mettre en route et compléter sa documentation, guidé

## Pourquoi

Le premier usage de la plateforme est de finir la documentation du produit pour s'en servir dans une future feature, et la prise en main doit être ultra facile, sans configuration `[déclaré]` (product owner d'agf-studio, 2026-10-20 ; `cap-administration#d4`, `cap-administration#d5`).
Les product owners et les business analysts d'un trigramme font ce travail ensemble, après que le tech lead a branché l'espace.

## Résultat attendu

L'équipe d'un trigramme passe d'un espace branché à une documentation complète en suivant le setup guidé et la progression, sans aide extérieure.

| KPI | Valeur de départ | Cible | Date cible | Garde-fou |
|---|---|---|---|---|
| kpi-001 | référence de kpi-001 | chaque membre de l'équipe d'agf-studio actif avec un agent pendant la mise en route `[hypothèse]` | à préciser | rétention à 4 semaines, nommée dans kpi-001 |

## Périmètre

**Dans le périmètre**

- Le setup guidé en deux temps, collectif et reprenable, qui peut être sauté (`jrn-012`).
- La progression de l'espace sur l'accueil et dans la navigation, dans l'ordre de la méthode, jusqu'à « Documentation complète » ; elle guide et ne bloque rien (`cap-administration#d6`, `jrn-014`).

**Hors périmètre**

- Les connexions elles-mêmes (jetons, repositories) : feature du branchement de l'espace.
- Les types de la livraison dans la progression : seuls ceux de la connaissance produit comptent (`jrn-012#d1`).
- Un état de l'espace « en attente de nouvelles opportunités » ou une question automatique du super agent à la fin : retirés (`jrn-014#d2`).
- Cette feature est de la tranche partagée (`prd#d32`).

**Contraintes**

- Chaque étape qui écrit un artefact passe par une conversation et « OK » (feature de la discussion avec un agent, `adr-042`).

## Évolutions de contrat

À définir par l'architecte : les contrats du setup et de la progression ne sont pas encore listés (`architecture#q33`).

## Terminé quand

1. Le setup guidé propose d'abord les connexions au tech lead, puis les étapes collectives dans l'ordre (`req-046#ac1`).
2. Le setup reprend à la première étape non faite, et une étape faite l'est pour tous les membres (`req-046#ac2`).
3. La progression marque chaque type de la connaissance produit fait ou à faire (`req-047#ac1`).
4. Quand chaque type a au moins un artefact, la progression affiche « Documentation complète », et une conversation ou une feature reste possible à tout moment (`req-047#ac2`).
5. L'équipe d'agf-studio passe de l'espace branché au premier PRD fusionné en suivant le setup (`jrn-012#s5`).

## Décisions

- **d1** · 2026-10-20 · La feature est de la tranche partagée ; la progression y est simplifiée : elle guide et ne bloque rien, sans état « en attente de nouvelles opportunités » ni question automatique du super agent.
  - Raison : prd#d32 et cap-administration#d6, décisions du product owner d'agf-studio [déclaré] (2026-10-20) ; jrn-014#d2.
  - Décidé par : product owner d'agf-studio
