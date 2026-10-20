---
id: ftr-002
type: feature
title: Faire évoluer son produit en discutant avec un agent
status: draft
template_version: 4
kpis: [kpi-001]
depends_on: [ftr-001]
---

# ftr-002 · Faire évoluer son produit en discutant avec un agent

## Pourquoi

C'est la promesse du produit : les product owners et les business analysts quittent VS Code, lourd et configuré différemment sur chaque poste, pour travailler la méthode avec ses agents dans agf-studio (`prd#d12`, `prd#d13`) `[déclaré]`.
Elle porte le north star `kpi-001`, qui reste à zéro tant qu'aucune conversation n'est possible.

## Résultat attendu

Un product owner fait écrire un artefact par un agent, le relit, clique sur « OK » et le retrouve dans le vault de son espace, sans avoir ouvert VS Code ni un terminal.

| KPI | Valeur de départ | Cible | Date cible | Garde-fou |
|---|---|---|---|---|
| kpi-001 | référence de kpi-001 (0 par semaine) | au moins un product owner ou business analyst de l'équipe d'agf-studio actif avec un agent chaque semaine `[hypothèse]` | à préciser | taux de bonnes réponses des agents et rétention à 4 semaines, nommés dans kpi-001 |

## Périmètre

**Dans le périmètre**

- La conversation avec les agents de la méthode, en panneau à côté de l'artefact ou en page entière, chacune dans son propre conteneur (`cap-super-agent`, `adr-046`).
- La relecture des changements et « OK », cliquable par tout participant, puis la fusion dans le vault après le contrôle de cohérence (`cap-super-agent#d4`, `adr-048`, `adr-049`).
- Le conflit ou le contrôle en échec signalés sans fusion, l'interruption d'un agent qui fait attendre, l'invitation d'un membre, la liste « mes conversations » et la reprise d'une conversation abandonnée (`jrn-013`).

**Hors périmètre**

- Construire un harnais d'agents : agf-studio réutilise Copilot CLI par le Copilot SDK (`prd#d13`).
- Éditer un artefact à la main.
- L'analyse des conversations (feature de la mesure d'usage).

**Contraintes**

- Prérequis : le spike qui prouve le Copilot SDK comme harnais, dont le chargement des agents d'agf-method et le CLI en conteneur (`architecture#q30`).
- Isolation des sessions (`req-031`), aucun secret exposé (`req-032`), conversations chiffrées (`req-033`), aucune fusion en erreur (`req-036`), temps de réponse (`req-039`).

## Évolutions de contrat

À définir par l'architecte : les contrats des conversations et de la relecture ne sont pas encore listés (`architecture#q33`).

## Terminé quand

1. Une demande faite dans une conversation devient un artefact écrit par l'agent concerné (`req-048#ac1`).
2. Rien n'est fusionné avant « OK », et après « OK » le changement est dans la branche principale du vault avec l'identité de celui qui a cliqué (`req-049#ac3`, `req-049#ac2`).
3. Deux conversations qui créent le même identifiant ne fusionnent pas toutes les deux, et la conversation bloquée dit pourquoi (`req-050#ac2`).
4. Au-delà de 10 s sans réponse, « Interrompre » arrête l'agent sans rien fusionner (`req-051#ac2`, `req-051#ac3`).
5. Une conversation abandonnée se reprend depuis la liste des conversations (`req-053#ac2`).

## Décisions
