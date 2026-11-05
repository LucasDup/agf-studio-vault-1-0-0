---
id: sty-125
type: story
title: "Le type et le statut de l'aperçu offrent leur explication, lue dans la méthode installée"
status: in-progress
template_version: 4
requirements: [req-105]
depends_on: []
role: builder
repositories: [agf-studio-front]
---

# sty-125 · Le type et le statut de l'aperçu offrent leur explication, lue dans la méthode installée

## Description

Cette story est la balle traçante : elle lit le libellé et l'explication d'un type et d'un statut dans la méthode installée, par la route des cycles de vie que la rubrique Méthode lit déjà, et les offre à la demande sur le type et le statut de l'aperçu de l'accueil, par un contrôle et un panneau partagés que les autres écrans reprennent, vers req-105.

## Critères d'acceptation

- `req-105#ac1` « L'explication d'un type vient de la définition installée »
- `req-105#ac2` « L'explication d'un statut dit son sens et d'où l'on y arrive » — la part livrée est celle de l'aperçu de l'accueil.
- `req-105#ac4` « Une explication absente est dite indisponible »
- `req-105#ac5` « Ouvrir l'explication ne change rien d'autre »

1. **Le libellé et l'explication viennent de la seule méthode installée** (`sty-125#c1`)
   **Étant donné** une méthode installée qui donne à un statut un libellé et des conditions d'entrée
   **Quand** l'aperçu de l'accueil écrit ce statut et que la personne ouvre son explication
   **Alors** le libellé écrit et le texte de `method-explanation-text` sont ceux que la route des cycles de vie renvoie pour ce type et ce statut
   **Et** aucune table de libellés ni aucun texte d'explication n'est écrit dans le front
   **Et** un type ou un statut que la route ne décrit pas s'écrit par son identifiant, sans libellé inventé
2. **Une seule lecture sert tous les écrans** (`sty-125#c2`)
   **Étant donné** deux écrans qui affichent le même statut d'un même type dans un même espace
   **Quand** la personne ouvre son explication sur l'un, puis sur l'autre
   **Alors** `method-explanation-text` écrit le même texte sur les deux
   **Et** la rubrique est lue une fois par espace et par version de la méthode, avec les mêmes reprises que la rubrique Méthode quand la lecture est en préparation

## Limites

- À ne pas modifier : le choix d'un statut par la pastille de l'aperçu (`req-072`), qui reste son propre bouton.
- À ne pas modifier : la rubrique Méthode et sa lecture des cycles de vie.
- Cette tranche pose le contrôle et le panneau ; la liste, la page et l'historique les reprennent dans leur propre story.

## Références

- sc-017#st18 — explication ouverte ; sc-017#st19 — explication indisponible ; identifiants `method-explanation`, `method-explanation-trigger`, `method-explanation-text`, `method-explanation-source`, `method-explanation-unavailable`
- sc-002 — aperçu de l'accueil : `vault-home-type-status-count`, `vault-home-status-badge`, `vault-home-status-filter`
- ftr-028#d13 — le libellé du statut est le `label` de la méthode, l'identifiant technique est dans le panneau
- prd#d54 — aucune table propre au produit
- interface method-help (`openapi.yaml`) — `getMethodHelp`, rubrique `lifecycles` : `label` du type, `description`, `statusDetails` (`label`, `kind`), transitions et conditions (`gates`, tirées de `gates_fr`)
- `agf-studio-front:src/app/artifacts/method-help.service.ts` — lecture existante de la rubrique des cycles de vie
- `agf-studio-front:src/app/artifacts/status-badge.component.ts` — pastille de statut partagée, qui écrit aujourd'hui l'identifiant

## Décisions

- **d1** · 2026-11-05 · [hypothèse] Pour un statut, « le sens que la méthode donne » (req-105#ac2) est ce que la route des cycles de vie renvoie : le genre du statut (`kind`), les conditions pour y entrer (`gates`, tirées de `gates_fr`) et les statuts atteignables depuis lui ; la méthode installée ne donne pas de phrase de définition par statut. Le front n'ajoute aucune phrase.
  - Raison : Lecture de MethodHelpProjection (agf-studio-back) et de agf-method/help/cycles-de-vie.md au découpage de ftr-028 : aucune définition par statut n'y est écrite, seulement les portes d'entrée par transition. À confirmer par le product owner à la lecture de la découpe.
  - Décidé par : analyste
- **d2** · 2026-11-05 · Passage au statut ready confirmé pour les stories de ftr-028 : Le titre dit ce qui existe ou fonctionne une fois la story terminée, et la description tient en une phrase. ; Le champ `requirements` n'est pas vide, ou la description dit pourquoi la story ne concerne que la livraison (migration, drapeau, mise en place). ; Les critères d'acceptation sont cités sous la forme `req-<nnn>#acN` (ils se résolvent dans les requirements liés, aucun n'est copié) ou sont des vérifications propres à la story écrites en Gherkin français ; l'un des deux au moins existe. ; La story est une tranche qu'une seule session peut planifier et terminer, et chaque critère est vérifiable sans avoir écrit le code. ; Chaque hypothèse est tranchée avec l'utilisateur ou gardée comme une décision étiquetée `[hypothèse]`. ; La checklist est validée.
  - Raison : confirmé par analyst (délégation du product owner, 2026-11-05)
  - Décidé par : analyst (délégation du product owner, 2026-11-05)
