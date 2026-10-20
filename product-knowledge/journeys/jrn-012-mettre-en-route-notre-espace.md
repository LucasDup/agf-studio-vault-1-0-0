---
id: jrn-012
type: journey
title: "Mettre en route notre espace"
status: draft
template_version: 3
capabilities: [cap-acces, cap-administration, cap-super-agent]
---

# jrn-012 · Mettre en route notre espace

## Protagoniste et contexte

Un product owner ou un business analyst du trigramme, juste après que le tech lead a branché l'espace (`jrn-011`), avec les documents de son produit à portée de main `[déclaré]` (product owner d'agf-studio, 2026-10-20 ; `cap-administration#d5`).
Il ne veut ni VS Code ni configuration à faire sur son poste ; la mise en route est un travail collectif, qu'un collègue peut poursuivre `[déclaré]` (`prd#d12`, `cap-administration#d5`).

## Objectif

Au départ, l'espace est branché mais vide de connaissance produit.
À la fin, l'équipe a un premier PRD fusionné dans le vault et voit sa progression vers une documentation complète.

## Étapes

| Étape | Action de l'utilisateur | Résultat visible | Requirements |
|---|---|---|---|
| s1 | Se connecte et entre dans l'espace, depuis le message du tech lead | Le super agent l'accueille, propose le setup guidé et montre la progression de l'espace | cap-acces, cap-super-agent, cap-administration |
| s2 | Suit l'étape « voici les repositories liés » | Les repositories liés à l'espace, avec le rôle de chacun | cap-administration |
| s3 | Suit l'étape « voici ton inbox » et y dépose ses documents | Les documents déposés, puis un résumé de chacun par l'agent | cap-administration, cap-super-agent |
| s4 | Ajuste avec l'agent la configuration d'agf-method de l'espace | La configuration de l'espace mise à jour par l'agent | cap-administration, cap-super-agent |
| s5 | Démarre avec l'agent la connaissance du produit | **Un premier PRD en brouillon, fusionné dans le vault, et la progression qui avance** | cap-super-agent, cap-administration |

## Moment clé

À l'étape s5, l'équipe voit son premier PRD écrit et fusionné sans avoir rien installé : la plateforme tient sa promesse, et la progression montre ce qui reste jusqu'à une documentation complète.

## Variantes et échecs

- **s1 · Un collègue reprend le setup** : il retrouve le setup là où l'équipe l'a laissé, avec la même progression, puisque la mise en route est collective. Requirements : cap-administration.
- **s1 · Setup sauté** : l'utilisateur va directement à la discussion avec l'agent ; la progression reste visible et le setup peut reprendre. Requirements : cap-administration.
- **s5 · Conflit que l'agent ne sait pas résoudre** : rien n'est fusionné, l'agent le dit dans la conversation (`prd#d30`). Requirements : cap-super-agent.
- **s3 · Aucun document à déposer** : l'étape passe ; l'agent démarre la connaissance du produit à partir d'une simple description. Requirements : cap-super-agent.

## Questions ouvertes

- **q1** · 2026-10-20 · open · La progression de l'espace va jusqu'à une documentation complète, jamais finie mais considérée complète quand il existe au moins un artefact de chaque type [déclaré] (product owner d'agf-studio, 2026-10-20) : quels types comptent (PRD, KPI, glossaire, capability, requirement, journey, design, experience, architecture, opportunity, et ceux de la livraison ?) et quelles étapes du setup y figurent avant ?
  - Posée par : product owner d'agf-studio
  - Responsable : product owner d'agf-studio
  - Bloquante : non
  - À revoir le : 2026-11-20

## Décisions
