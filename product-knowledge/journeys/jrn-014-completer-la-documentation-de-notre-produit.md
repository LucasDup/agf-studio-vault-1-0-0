---
id: jrn-014
type: journey
title: "Compléter la documentation de notre produit"
status: draft
template_version: 3
capabilities: [cap-acces, cap-administration, cap-super-agent]
---

# jrn-014 · Compléter la documentation de notre produit

## Protagoniste et contexte

Un business analyst du trigramme, dans les jours qui suivent la mise en route de l'espace (`jrn-012`) : l'espace a un premier PRD, et la progression montre ce qui manque `[déclaré]` (product owner d'agf-studio, 2026-10-20 ; `jrn-012#d1`).
Il avance avec ses collègues, chacun prenant un morceau ; le premier usage de la plateforme est de finir la documentation pour s'en servir dans une future feature `[déclaré]` (même source).

## Objectif

Au départ, la connaissance produit n'a qu'une partie de ses types d'artefacts.
À la fin, il existe au moins un artefact de chaque type de la connaissance produit, la progression dit « documentation complète », et le super agent oriente l'équipe vers la suite.

## Étapes

| Étape | Action de l'utilisateur | Résultat visible | Requirements |
|---|---|---|---|
| s1 | Entre dans l'espace | La progression : les types d'artefacts présents, ceux qui manquent, dans l'ordre conseillé par la méthode (PRD, capabilities, journeys, architecture…) | cap-acces, cap-administration |
| s2 | Choisit le prochain type manquant dans la progression | La conversation avec le super agent s'ouvre, qui prend la voix de l'agent qui écrit ce type | cap-super-agent, cap-administration |
| s3 | Travaille avec le super agent, qui s'appuie sur l'inbox, le PRD et le code des repositories liés | Les changements proposés, affichés pour relecture | cap-super-agent |
| s4 | Relit les changements et clique sur « OK » | L'artefact est fusionné dans le vault, et la progression avance | cap-super-agent, cap-administration |
| s5 | Recommence avec les types restants, ou laisse un collègue les prendre | La progression partagée de l'espace | cap-administration |
| s6 | Remplit le dernier type manquant | **La progression dit « documentation complète »** | cap-administration |
| s7 | Demande au super agent ce qu'il reste à livrer | Le super agent répond d'après les requirements encore proposed et propose une feature s'il en reste (`jrn-014#d1`, `jrn-014#d2`) ; la progression n'a pas changé d'état | cap-super-agent |

## Moment clé

À l'étape s6, l'équipe voit sa documentation complète, écrite à plusieurs avec les agents sans rien installer : elle a la base qu'il lui faut pour lancer sa première feature.

## Variantes et échecs

- **s3 · Type qui demande le tech lead (architecture)** : le business analyst invite le tech lead dans la conversation, qui répond à l'agent avec lui `[déclaré]` (product owner d'agf-studio, 2026-10-20). Requirements : cap-super-agent.
- **s2 · Type pris hors de l'ordre conseillé** : l'agent le permet et dit ce qui manque en amont `[hypothèse]`. Requirements : cap-super-agent.
- **s4 · Conflit avec la conversation d'un collègue** : rien n'est fusionné, l'agent le dit dans la conversation (`prd#d30`). Requirements : cap-super-agent.
- **s3 · Conversation abandonnée sans « OK »** : rien n'est fusionné ; la branche est gardée un temps pour y revenir (`jrn-013#q1`). Requirements : cap-super-agent.

## Questions ouvertes

## Décisions

- **d1** · 2026-10-20 · À l'étape s7, « toutes les capabilities sont activées » veut dire que leurs comportements sont livrés : aucun requirement n'est encore proposed, il ne reste rien à faire par rapport à l'état actuel du produit ; sinon, le super agent propose une feature pour livrer les requirements encore proposed.
  - Raison : Réponse du product owner d'agf-studio [déclaré] (2026-10-20) à jrn-014#q1 : « en gros, il ne reste rien à faire par rapport à l'état actuel du produit ».
  - Alternatives écartées : Le statut active des capabilities (description approuvée) : écarté, il ne dit pas ce qui reste à livrer.
  - Décidé par : product owner d'agf-studio
- **d2** · 2026-10-20 · L'étape s7 devient une question de l'utilisateur au super agent, qui répond d'après les requirements encore proposed ; la progression ne change pas d'état et l'espace n'a plus d'état « en attente de nouvelles opportunités ».
  - Raison : cap-administration#d6 : la progression guide et ne bloque rien [déclaré] (product owner d'agf-studio, 2026-10-20). Complète jrn-014#d1 sans la remplacer : ce que « reste à livrer » veut dire ne change pas.
  - Décidé par : product owner d'agf-studio
