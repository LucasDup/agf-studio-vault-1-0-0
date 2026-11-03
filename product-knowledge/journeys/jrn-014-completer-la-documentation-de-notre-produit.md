---
id: jrn-014
type: journey
title: "Compléter la documentation de notre produit"
status: draft
template_version: 4
capabilities: [cap-acces, cap-administration, cap-super-agent]
---

# jrn-014 · Compléter la documentation de notre produit

## Protagoniste et contexte

Un business analyst du trigramme, dans les jours qui suivent la mise en route de l'espace (`jrn-012`) : l'espace a un premier PRD, et la progression montre, type par type, ce qui reste à passer au vert `[déclaré]` (product owner d'agf-studio, 2026-10-20 et 2026-10-22 ; `jrn-012#d2`, `ftr-004#d18`).
Il avance avec ses collègues, chacun prenant un morceau ; le premier usage de la plateforme est de finir la documentation pour s'en servir dans une future feature `[déclaré]` (même source).

## Objectif

Au départ, la connaissance produit n'a qu'une partie de ses types d'artefacts.
À la fin, chaque type de la connaissance produit a au moins un artefact et tous ses artefacts comptés sont faits (`jrn-012#d2`), la progression dit « Documentation complète », et le super agent oriente l'équipe vers la suite.

## Étapes

| Étape | Action de l'utilisateur | Résultat visible | Requirements | Origine |
|---|---|---|---|---|
| s1 | Entre dans l'espace | La progression : pour chaque type de la connaissance produit, dans l'ordre de la méthode, un compte « faits / total » lu sur les statuts (« PRD complet », « 0/6 », « 30/50 ») | cap-acces, req-047#ac1, req-047#ac5 | [document] req-047 |
| s2 | Choisit le prochain type manquant dans la progression | La conversation avec le super agent s'ouvre, qui prend la voix de l'agent qui écrit ce type | cap-super-agent, req-047#ac4 | [document] req-047 |
| s3 | Travaille avec le super agent, qui s'appuie sur l'inbox, le PRD et le code des repositories liés | Les changements proposés, affichés pour relecture | cap-super-agent | [hypothèse] Travail collectif décrit dans le contexte |
| s4 | Relit les changements et clique sur « OK » | L'artefact est fusionné dans le vault, et la ligne de son type le compte dans la progression | cap-super-agent, req-047#ac7 | [document] req-047 |
| s5 | Recommence avec les types restants, ou laisse un collègue les prendre | La progression partagée de l'espace, mise à jour après chaque fusion d'un collègue | req-047#ac7 | [document] req-047 |
| s6 | Remplit le dernier type manquant | **Chaque type est au vert, et la progression dit « Documentation complète »** | req-047#ac2 | [document] req-047 |
| s7 | Demande au super agent ce qu'il reste à livrer | Le super agent répond d'après les requirements encore proposed et propose une feature s'il en reste (`jrn-014#d1`, `jrn-014#d2`) ; la progression n'a pas changé d'état | cap-super-agent | [document] jrn-014#d1, jrn-014#d2 |

## Moment clé

À l'étape s6, l'équipe voit sa documentation complète, écrite à plusieurs avec les agents sans rien installer : elle a la base qu'il lui faut pour lancer sa première feature.

## Variantes et échecs

- **s3 · Type qui demande le tech lead (architecture)** : le business analyst invite le tech lead dans la conversation, qui répond à l'agent avec lui `[déclaré]` (product owner d'agf-studio, 2026-10-20). Requirements : cap-super-agent.
- **s2 · Type pris hors de l'ordre conseillé** : l'agent le permet et dit ce qui manque en amont `[hypothèse]`. Requirements : cap-super-agent.
- **s1 · Progression indisponible** : le vault ne se lit pas ; la progression dit qu'elle est indisponible, sans marquer aucun type à faire, et se lit de nouveau à la réouverture de la page (`ftr-004#d19`). Requirements : req-047#ac6.
- **s2 · Une feature avant la documentation complète** : il ouvre une conversation ou crée une feature alors que des types sont à faire ; rien ne l'en empêche (`ftr-004#d14`). Requirements : req-047#ac4.
- **s4 · Artefact fusionné mais pas encore fait** : une capability fusionnée en draft entre dans le total de son type sans entrer dans les faits ; le type reste à passer au vert (`ftr-004#d18`). Requirements : req-047#ac1.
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
