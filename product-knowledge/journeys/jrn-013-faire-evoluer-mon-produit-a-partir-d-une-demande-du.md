---
id: jrn-013
type: journey
title: "Faire évoluer mon produit à partir d'une demande du métier"
status: draft
template_version: 4
capabilities: [cap-acces, cap-consultation, cap-navigation, cap-super-agent, cap-historique]
---

# jrn-013 · Faire évoluer mon produit à partir d'une demande du métier

## Protagoniste et contexte

Un product owner qui sort d'une réunion où le métier lui a demandé une évolution ; il veut la noter et voir ce qu'elle touche, sans ouvrir VS Code `[déclaré]` (product owner d'agf-studio, 2026-10-20 ; `prd#d12`).
La situation précise (le moment, la réunion) est une illustration `[hypothèse]`.

## Objectif

Au départ, la demande n'existe que dans les notes du product owner.
À la fin, elle est écrite dans le vault par un agent, relue et validée par le product owner, et reliée à la capability qu'elle touche.

## Étapes

| Étape | Action de l'utilisateur | Résultat visible | Requirements | Origine |
|---|---|---|---|---|
| s1 | Entre dans l'espace de son trigramme | L'aperçu du produit et la progression de l'espace | cap-acces, cap-consultation | [hypothèse] Situation illustrative décrite dans le contexte |
| s2 | Ouvre la capability concernée | Sa page, ses requirements, ses liens et son graphe local | cap-consultation, cap-navigation | [hypothèse] Situation illustrative décrite dans le contexte |
| s3 | Ouvre la discussion à côté de la capability et décrit la demande au super agent | Le super agent prend la voix de l'agent qui note les demandes du métier et pose ses questions (`prd#d34`) | cap-super-agent | [document] prd#d34 |
| s4 | Répond aux questions de l'agent (qui demande, pourquoi, quelle échéance) | Les changements que l'agent propose, affichés très simplement pour être relus | cap-super-agent | [hypothèse] Situation illustrative décrite dans le contexte |
| s5 | Relit les changements et clique sur « OK » | **La demande est écrite et fusionnée dans le vault, et elle apparaît dans les liens de la capability** | cap-super-agent, cap-navigation | [document] cap-super-agent, cap-navigation |
| s6 | Ouvre l'historique du nouvel artefact | Le changement, avec son auteur et sa date | cap-historique | [document] cap-historique |

## Moment clé

À l'étape s5, la demande du métier est dans le vault, reliée à ce qu'elle touche, après une simple relecture et un clic : le product owner n'a rien édité ni installé.

## Variantes et échecs

- **s5 · Le product owner veut corriger avant de valider** : il le dit à l'agent dans la conversation, l'agent propose de nouveaux changements, et la relecture recommence. Requirements : cap-super-agent.
- **s5 · Conflit que l'agent ne sait pas résoudre** : rien n'est fusionné, l'agent le dit dans la conversation (`prd#d30`). Requirements : cap-super-agent.
- **s3 à s5 · Conversation abandonnée sans « OK »** : rien n'est fusionné ; la branche de la conversation est gardée 7 jours, une valeur de configuration de la plateforme, et le product owner peut y revenir pour la terminer ; passé ce délai, la branche est supprimée et la conversation ne peut plus être reprise (`jrn-013#d2`). Requirements : cap-super-agent.
- **s4 · Information que le product owner n'a pas** : l'agent l'écrit en question ouverte dans l'artefact, et la demande est quand même notée. Requirements : cap-super-agent.

## Décisions

- **d1** · 2026-10-20 · À l'étape s3, le super agent prend la voix de l'agent qui note les demandes du métier au lieu d'orienter vers lui.
  - Raison : prd#d34 : un seul agent dans agf-studio [déclaré] (product owner d'agf-studio, 2026-10-20).
  - Décidé par : product owner d'agf-studio
- **d2** · 2026-10-21 · Une conversation abandonnée sans « OK » garde sa branche 7 jours, une valeur de configuration de la plateforme ; passé ce délai, la branche est supprimée et la conversation ne peut plus être reprise `[déclaré]` (product owner d'agf-studio, 2026-10-21)
  - Raison : Réponse à jrn-013#q1 : la durée de conservation de la branche d'une conversation abandonnée et son sort ensuite n'étaient pas fixés
  - Décidé par : coordinateur (délégation du product owner, 2026-10-21)

## Questions ouvertes
