---
id: sty-041
type: story
title: "Une progression incomplète laisse ouvrir une conversation et créer une feature"
status: done
template_version: 1
requirements: [req-047]
depends_on: [sty-039, sty-092]
role: builder
repositories: [agf-studio-back, agf-studio-front]
---

# sty-041 · Une progression incomplète laisse ouvrir une conversation et créer une feature

## Description

Un utilisateur de l'espace peut ouvrir une conversation et créer une feature même quand la progression est incomplète (`req-047#ac4`).

## Critères d'acceptation

- `req-047#ac4` — La progression ne bloque rien

1. **Un type à faire n'empêche pas d'ouvrir une conversation** (`sty-041#c1`)
   **Étant donné** l'espace « ABC » dont le vault a un PRD et aucun artefact des autres types
   **Quand** un membre de l'espace ouvre une conversation avec le super agent
   **Alors** la conversation s'ouvre
   **Et** la progression montre toujours les neuf autres types à faire
2. **Un type à faire n'empêche pas de créer une feature** (`sty-041#c2`)
   **Étant donné** l'espace « ABC » dont le vault a un PRD et aucun artefact des autres types
   **Quand** un membre de l'espace demande la création d'une feature
   **Alors** la conversation reçoit la demande et la feature créée par l'agent apparaît dans les changements proposés
   **Et** la progression incomplète n'ajoute aucun refus ni aucune approbation automatique
3. **Un type à faire ouvre une conversation sur ce type** (`sty-041#c3`)
   **Étant donné** l'espace « ABC » dont le type journey est à faire
   **Quand** un membre de l'espace choisit le type journey dans la progression
   **Alors** une conversation avec le super agent s'ouvre, dont le sujet nomme le type journey (`[hypothèse]`)

## À préserver

- À ne pas modifier : l'ouverture d'une conversation et la création d'une feature de `ftr-002`, que cette tranche ne fait que laisser ouvertes.

## Références

- ftr-027#d16 — extension compatible knowledgeType et sujet stocké, sans envoi automatique
- ftr-027 — interface space-progress (`space-progress.yaml`), opération createConversation

- `sc-015`, `sc-015#st4`
- jrn-014 — compléter la documentation de notre produit
- `req-047#ac4` — critère désormais présent, contrairement à la question historique ftr-004#q1
- ftr-027 — interface space-progress (`space-progress.yaml`), opération getSpaceProgress ; état affiché sans conditionner les commandes existantes

## Décisions

- **d1** · 2026-10-22 · The title says what exists or works when the story is done, and the description is one sentence.
  - Raison : Revue de spec de ftr-004 (ftr-004#d7) : la ligne tient pour cette story ; check.py ne relève rien sur le dossier de la feature.
  - Décidé par : reviewer
- **d2** · 2026-10-22 · `requirements` is not empty, or the description says why the story is delivery-only (migration, flag, set-up).
  - Raison : Revue de spec de ftr-004 (ftr-004#d7) : la ligne tient pour cette story ; check.py ne relève rien sur le dossier de la feature.
  - Décidé par : reviewer
- **d3** · 2026-10-22 · Acceptance criteria are cited as `req-<nnn>#acN` (they resolve in the linked requirements, none is copied) or are story-only checks written in French Gherkin; at least one of the two exists.
  - Raison : Revue de spec de ftr-004 (ftr-004#d7) : la ligne tient pour cette story ; check.py ne relève rien sur le dossier de la feature.
  - Décidé par : reviewer
- **d4** · 2026-10-22 · Each assumption is settled with the user or kept as a decision tagged `[hypothèse]`; no question is open; every reference resolves.
  - Raison : Revue de spec de ftr-004 (ftr-004#d7) : la ligne tient pour cette story ; check.py ne relève rien sur le dossier de la feature.
  - Décidé par : reviewer
- **d5** · 2026-10-22 · [déclaré] Le critère sty-041#c3 est reformulé : ni la story ni sc-015#st4 ne disent ce qui montre qu une conversation est ouverte « pour ce type », et le test vérifie seulement qu une nouvelle conversation s ouvre.
  - Raison : Le juge de test marque sty-041#c3 à clarifier : ni la story ni sc-015#st4 ne disent ce qui montre qu une conversation est ouverte « pour ce type », et le test vérifie seulement qu une nouvelle conversation s ouvre ; faire préciser l observable attendu (premier message, sujet ou champ de la conversation), puis l asserter.
  - Décidé par : analyst
- **d6** · 2026-11-01 · Transfert autorisé vers ftr-027 ; req-047#ac4 existe désormais et l'observable de la demande de feature remplace la comparaison vague avec une documentation complète. [déclaré]
  - Raison : Remise en cohérence explicitement demandée par le coordinateur ; les décisions historiques restent traçables et une nouvelle revue est requise.
  - Décidé par : exécution headless
- **d7** · 2026-11-01 · Verdict global : bon — la tranche et ses critères sont vérifiables, ses références se résolvent, ses prérequis sont réels et le périmètre reste celui de req-047 ou de son interface. La readiness ne vaut pas preuve d'implémentation.
  - Raison : Revue indépendante du découpage ftr-027 et décision explicite du coordinateur d'accepter les corrections bornées ; titre, description, critères, taille, hypothèses et checklist relus. La preuve de fraîcheur distante reste sty-093 et n'est pas déclarée prête.
  - Décidé par : reviewer
- **d8** · 2026-11-01 · Passage au statut ready confirmé : Le titre dit ce qui existe ou fonctionne une fois la story terminée, et la description tient en une phrase. ; Le champ `requirements` n'est pas vide, ou la description dit pourquoi la story ne concerne que la livraison (migration, drapeau, mise en place). ; Les critères d'acceptation sont cités sous la forme `req-<nnn>#acN` (ils se résolvent dans les requirements liés, aucun n'est copié) ou sont des vérifications propres à la story écrites en Gherkin français ; l'un des deux au moins existe. ; La story est une tranche qu'une seule session peut planifier et terminer, et chaque critère est vérifiable sans avoir écrit le code. ; Chaque hypothèse est tranchée avec l'utilisateur ou gardée comme une décision étiquetée `[hypothèse]`. ; La checklist est validée.
  - Raison : confirmé par reviewer
  - Décidé par : reviewer
- **d9** · 2026-11-01 · Revue finale partielle : c1 et c3 sont vérifiés avec création réelle de conversation et sujet de type conservé ; req-080#ac3 reste respecté après retour explicite au type, annulation et refus CAS. c2 et req-047#ac4 ne sont pas encore prouvés jusqu’à la feature réellement créée par l’agent ; la story demeure in-progress. [observé] [mesure]
  - Raison : Six contrôles navigateur indépendants ont utilisé le front de production, Spring, agf-method et deux vaults Git isolés : garde-fou avant 304, annulation sans mutation, type vers espace puis type, type vers artefact puis type, version persistée et absence d’envoi automatique, refus des versions périmées et des sélections ambiguës. Preuve /tmp/agf-progression-final-verification/runtime-evidence.json ; back e3e4a71 et front 3c3640a intégrés. Aucun appel d’agent externe ni création de feature par cet agent n’a été exécuté dans cette preuve.
  - Décidé par : reviewer
- **d10** · 2026-11-02 · Verdict de réalisation : accepté dans la tranche locale vérifiée. c1 et c3 restent établis par d9 ; c2 est désormais prouvé par le tour réel sur le vault PRD seul, avec feature dans les changements proposés, progression toujours incomplète, aucun consentement automatique et têtes inchangées. req-047#ac4 est vérifié séparément sur la condition littérale capability 0/6 : conversation ouverte et feature effectivement créée. [observé] [mesure]
  - Raison : Preuves retenues dans agf-studio-front:ci/evidence/sty-041/2026-11-02, commit c2d4440 sur proof/sty-041-agent-feature, sans intégration de cette preuve dans main. Le résultat original du second harness reste acceptance:false : timeout avant tout POST staged-reviews ; son écran de relecture n'est pas validé. Le fichier de feature non suivi est conservé séparément, sans modifier le final-diff.patch vide. Le premier tour établit seul la visibilité du diff de c2. L'avertissement de portée cumulative demeure une limite explicite : aucune acceptation de publication, d'autorisation partagée, de reprise durable ou de ftr-027 entière. Vérification hors ligne de 24 fichiers, empreintes, absence de secrets usuels, requêtes, têtes, nettoyage retenu et syntaxes Python/Node ; aucun nouveau tour fournisseur. sty-039 et sty-092 sont done ; aucune question ouverte sur sty-041. L'autorisation conditionnelle du coordinateur couvre sa clôture si ces critères et prérequis sont établis.
  - Décidé par : reviewer
- **d11** · 2026-11-02 · Passage au statut done confirmé : Chaque critère cité et chaque vérification propre à la story a été vérifié, ou une exception acceptée est enregistrée dans une décision. ; La story n'est jamais remise au goût d'un template plus récent une fois `done`.
  - Raison : confirmé par reviewer
  - Décidé par : reviewer
