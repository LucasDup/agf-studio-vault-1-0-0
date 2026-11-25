---
id: jrn-012
type: journey
title: "Mettre en route notre espace"
status: draft
template_version: 4
capabilities: [cap-acces, cap-administration, cap-super-agent]
---

# jrn-012 · Mettre en route notre espace

## Protagoniste et contexte

Un product owner ou un business analyst du trigramme, juste après que l'utilisateur de l'espace a branché l'espace (`jrn-011`), avec les documents de son produit à portée de main `[déclaré]` (product owner d'agf-studio, 2026-10-20 ; `cap-administration#d5`).
Il ne veut ni VS Code ni configuration à faire sur son poste ; la mise en route est un travail collectif, qu'un collègue peut poursuivre `[déclaré]` (`prd#d12`, `cap-administration#d5`).
Chaque membre a son propre guide de premier usage, qui lui fait découvrir les fonctionnalités une à une ; une étape faite pour l'espace est montrée faite dans le guide de chacun `[déclaré]` (product owner d'agf-studio, 2026-10-22 ; `ftr-004#d15`).

## Objectif

Au départ, l'espace est branché mais vide de connaissance produit.
À la fin, l'équipe a un premier PRD fusionné dans le vault, toutes les étapes du guide sont faites, et la progression prend la place du guide pour montrer le chemin jusqu'à une documentation complète (`jrn-012#d2`).

## Étapes

| Étape | Action de l'utilisateur | Résultat visible | Requirements | Origine |
|---|---|---|---|---|
| s1 | Se connecte et entre dans l'espace, depuis le message de l'utilisateur de l'espace | Le super agent l'accueille et son guide s'ouvre sur la première étape non faite, avec celles que l'équipe a déjà faites montrées faites | cap-acces, cap-super-agent, req-046#ac1, req-046#ac2 | [document] req-046 |
| s2 | Suit l'étape « voici les repositories liés » | Les repositories liés à l'espace, avec le rôle de chacun ; l'étape est faite dès qu'un repository est lié | req-027, req-046#ac2 | [document] req-027, req-046 |
| s3 | Suit l'étape « voici ton inbox » et y dépose ses documents | Les documents déposés, puis un résumé de chacun par l'agent ; l'étape inbox est faite dès qu'un document y est déposé (`ftr-004#d16`) | cap-administration, cap-super-agent | [document] ftr-004#d16 |
| s4 | Ajuste avec l'agent la configuration d'agf-method de l'espace | La configuration de l'espace mise à jour par l'agent ; l'étape est faite quand le setup d'agf-method est enregistré (`ftr-004#d16`) | cap-administration, cap-super-agent | [document] ftr-004#d16 |
| s5 | Démarre avec l'agent la connaissance du produit | **Un premier PRD en brouillon, fusionné dans le vault ; toutes les étapes faites, la progression prend la place du guide** | cap-super-agent, req-046#ac7, req-047#ac7 | [document] req-046, req-047 |

## Moment clé

À l'étape s5, l'équipe voit son premier PRD écrit et fusionné sans avoir rien installé : la plateforme tient sa promesse, et la progression montre ce qui reste jusqu'à une documentation complète.

## Variantes et échecs

- **s1 · Un collègue poursuit la mise en route** : il ouvre son propre guide, où les étapes que l'équipe a déjà faites sont montrées faites, sur la première étape non faite. Requirements : req-046#ac2.
- **s1 · Guide sauté** : l'utilisateur saute son guide pour lui seul et va directement à la discussion avec l'agent ; le guide des autres membres ne change pas, et il le reprend plus tard depuis la navigation. Requirements : req-046#ac3, req-046#ac4.
- **s1 · Connexions pas encore faites** : le product owner ou le business analyst fait lui-même l'étape des connexions, comme n'importe quelle autre (`jrn-011`). Requirements : req-046#ac1.
- **s2 à s5 · Étapes dans un autre ordre** : il fait par exemple la configuration avant l'inbox ; l'étape faite est montrée faite et le guide revient à la première étape non faite. Requirements : req-046#ac6.
- **s1 à s5 · Une étape redevient à faire** : le jeton du vault expire, ou le dernier repository est délié ; l'étape est de nouveau à faire dans le guide de chaque membre. Requirements : req-046#ac5.
- **s5 · Conflit que l'agent ne sait pas résoudre** : rien n'est fusionné, l'agent le dit dans la conversation (`prd#d30`). Requirements : cap-super-agent.
- **s3 · Aucun document à déposer** : l'étape inbox reste à faire ; il passe à une autre étape, et l'agent démarre la connaissance du produit à partir d'une simple description (`ftr-004#d16`). Requirements : cap-super-agent, req-046#ac6.
- **s3 · Lier un espace Neurones** : l'étape n'est pas dans le guide tant que `ftr-009` n'est pas livrée ; elle s'y ajoutera ensuite (`ftr-004#d15`). Requirements : cap-administration.

## Décisions

- **d2** · 2026-10-22 · La documentation d'un espace est complète quand chacun des dix types de la connaissance produit (PRD, KPI, product glossary, capability, requirement, journey, design, experience, architecture, opportunity) a au moins un artefact et que tous ses artefacts comptés sont faits, d'après les statuts lus par les scripts d'agf-method ; un artefact retired ou dropped ne compte pas, un document vivant créé vide n'est pas fait, et les types de la livraison ne comptent pas.
  - Raison : ftr-004#d18 (réponse du product owner d'agf-studio, 2026-10-22) : la progression compte « faits / total » par type, sur les statuts ; req-047#ac2 et req-047#ac5. Le seuil « au moins un artefact de chaque type » de jrn-012#d1 ne suffit plus.
  - Alternatives écartées : Garder un type fait dès qu'il a un artefact (jrn-012#d1) : écarté par ftr-004#d18.
  - Remplace : jrn-012#d1
  - Décidé par : UX designer (agf-ux, séance du product owner d'agf-studio)
_1 décision remplacée, voir l'historique._

## Questions ouvertes
