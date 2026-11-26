---
id: sty-125
type: story
title: "Le type et le statut de l'aperçu offrent leur explication, lue dans la méthode installée"
status: done
template_version: 1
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

## À préserver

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
- **d3** · 2026-11-05 · Preuves et exceptions pour le passage à done. [observé] Front (agf-studio-front, tracer bullet, commits 62f1892 et 948a567, fusionnés en 4a9ac79) : tests par critère dans src/app/artifacts/method-explanation.component.spec.ts (c1, c2, req-105#ac1 de D1 à D2 après un changement de session, #ac2, #ac4, #ac5 clavier avec Échap et pointeur avec clic extérieur, focus rendu, `aria-pressed` inchangé, `http.verify`), dans vault-page.component.spec.ts (libellés c1 sur l'accueil, ac5) et dans src/app/explanation-spaces.spec.ts (3 tests). Portes sur main après la fusion : profil compact `TOTAL: 1447 SUCCESS`, profil large `TOTAL: 13 SUCCESS`, lint 0, build 0 (bundle initial 998,38 kB). Revue indépendante R3 : fusionner, aucun P0 ni P1. Réutilisable : `app-method-explanation` (entrées `vault`, `type`, `status?` ; test ids method-explanation-trigger, method-explanation, method-explanation-text, method-explanation-source, method-explanation-unavailable, et method-explanation-reachable), `MethodExplanationService.lifecycles(vault)`, `StatusBadgeComponent.label?` (défaut inchangé). Hypothèse gardée : sty-125#d1 (le sens d'un statut est le `kind` de la route, ses portes d'entrée et les statuts atteignables). Exceptions acceptées [déclaré] : le panneau écrit les intertitres français « Genre : », « Conditions pour y entrer : » et « Statuts atteignables : » pour cadrer les données de la méthode (pas de table de libellés) ; la lecture des cycles de vie est clée par vault et révision de session, une méthode modifiée apparaît après rechargement ou changement de session ; les deux usages de l'accueil sont en `@defer (on idle)` pour le budget du bundle ; la recherche du trigramme est dupliquée de `MethodHelpComponent.load()` derrière un jeton `EXPLANATION_SPACES` (frontière d'import ESLint) ; R3 P2 : un clic extérieur redonne le focus au déclencheur même quand un autre contrôle ou un champ texte a été cliqué, à traiter par sty-127 qui réutilise le contrôle ; une lecture en échec reste « indisponible » jusqu'au rechargement.
  - Raison : Passage à done après fusion de front 4a9ac79 sur main, après revue indépendante.
  - Décidé par : analyst (délégation du product owner, 2026-11-05)
- **d4** · 2026-11-05 · Passage au statut done confirmé : Chaque critère cité et chaque vérification propre à la story a été vérifié, ou une exception acceptée est enregistrée dans une décision. ; La story n'est jamais remise au goût d'un template plus récent une fois `done`.
  - Raison : confirmé par analyst (délégation du product owner, 2026-11-05)
  - Décidé par : analyst (délégation du product owner, 2026-11-05)
