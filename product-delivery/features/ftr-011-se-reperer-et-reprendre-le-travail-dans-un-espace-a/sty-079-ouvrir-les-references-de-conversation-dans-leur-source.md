---
id: sty-079
type: story
title: "Ouvrir les références de conversation dans leur source"
status: done
template_version: 1
requirements: [req-081]
depends_on: [sty-078]
role: builder
repositories: [agf-studio-back, agf-studio-front]
---

# sty-079 · Ouvrir les références de conversation dans leur source

## Description

Ouvrir dans la lecture commune les références validées, y compris un artefact créé dans le worktree de conversation.

## Critères d'acceptation

- `req-081#ac1` — Suivre une référence.
- `req-081#ac2` — Suivre une référence à une question.
- `req-081#ac3` — Référence qui ne se résout plus.

### c1 · Source visible

```gherkin
Étant donné un artefact créé dans la conversation absent de main
Quand son lien est ouvert
Alors la lecture réussit depuis le worktree et indique sa source sans changer le contexte
```

### c2 · Question réelle

```gherkin
Étant donné une question q1 portée par une entrée de liste et un lien vers elle
Quand le lien est ouvert
Alors la question est visible sans dépendre des seuls titres Markdown
```

## À préserver

Les critères des requirements restent entiers. Cette story ne vaut ni acceptation de la feature ni preuve de ses autres tranches. Les décisions de navigation et de reprise déjà acceptées restent applicables.

## Références

- sc-010
- sc-017
- adr-021
- ftr-011 — conversations.yaml

## Décisions

- **d1** · 2026-10-29 · Verdict global : bon pour la revue de spécification de mission 30. Structure correcte, tranche cohérente, critères cités ou vérifications propres décidables, références résolues et hypothèses couvertes par les choix explicites. La checklist documentaire passe ; statut draft conservé tant que la feature n'est pas acceptée.
  - Raison : [document] Cinq critères et vérifications ; référence canonique, qN réel et source worktree. La règle 413 est explicite mais sa déclaration HTTP reste F1 ; confirmation de conversations et acceptation PM restent en attente. Aucune preuve d'exécution des critères ni autorisation de démarrage ne découle de ce verdict.
  - Décidé par : reviewer
- **d2** · 2026-10-29 · Passage au statut ready confirmé : Le titre dit ce qui existe ou fonctionne une fois la story terminée, et la description tient en une phrase. ; Le champ `requirements` n'est pas vide, ou la description dit pourquoi la story ne concerne que la livraison (migration, drapeau, mise en place). ; Les critères d'acceptation sont cités sous la forme `req-<nnn>#acN` (ils se résolvent dans les requirements liés, aucun n'est copié) ou sont des vérifications propres à la story écrites en Gherkin français ; l'un des deux au moins existe. ; La story est une tranche qu'une seule session peut planifier et terminer, et chaque critère est vérifiable sans avoir écrit le code. ; Chaque hypothèse est tranchée avec l'utilisateur ou gardée comme une décision étiquetée `[hypothèse]`. ; La checklist est validée.
  - Raison : confirmé par reviewer
  - Décidé par : reviewer
- **d3** · 2026-10-29 · Mission53, revue indépendante du périmètre local : Verdict global : bon. Structure et contenu corrects ; checklist de préparation satisfaite, critères finis/vérifiables et tranche bornée.
  - Raison : Cinq contrôles de références canoniques/cibles courant-historique et contexte, fondation40 conservée. Revue de spécification sous délégation, pas exécution des critères ni clôture.
  - Décidé par : reviewer
- **d4** · 2026-10-29 · Passage au statut ready confirmé : Le titre dit ce qui existe ou fonctionne une fois la story terminée, et la description tient en une phrase. ; Le champ `requirements` n'est pas vide, ou la description dit pourquoi la story ne concerne que la livraison (migration, drapeau, mise en place). ; Les critères d'acceptation sont cités sous la forme `req-<nnn>#acN` (ils se résolvent dans les requirements liés, aucun n'est copié) ou sont des vérifications propres à la story écrites en Gherkin français ; l'un des deux au moins existe. ; La story est une tranche qu'une seule session peut planifier et terminer, et chaque critère est vérifiable sans avoir écrit le code. ; Chaque hypothèse est tranchée avec l'utilisateur ou gardée comme une décision étiquetée `[hypothèse]`. ; La checklist est validée.
  - Raison : confirmé par reviewer
  - Décidé par : reviewer
- **d5** · 2026-11-01 · Preuves réunies, passage done différé : le chemin des références est implémenté de bout en bout et désormais testé : côté back, extraction et résolution des références (clé canonique, entrée q1, entry-not-found, artifact-not-found, liens non-agf refusés), lecture d'un artefact présent seulement dans le worktree avec sa source (kind conversation, headCommit, worktreeVersion, dirty) et ses cibles d'entrées, route HTTP avec le cookie de lancement (rapport 21b : 15 tests, fusionnés sur main du back) ; côté front, bouton de référence résolue et libellé « Référence indisponible » pour une référence non résolue, ouverture de l'onglet de conversation sans changer le contexte, bandeau de source et carte q1, artefact disparu → « Artefact introuvable » (rapport 21f, front main 30fa759). Reste : la démonstration dans un navigateur d'une référence réelle vers un artefact du worktree, impossible sans jeton Copilot (aucun message ne peut être envoyé dans l'aperçu local), et la lecture de req-081#ac3, dont la séquence littérale ne survient que pour un artefact supprimé après résolution.
  - Raison : [observé] rapports 20r, 21b, 21f ; sous le mandat du product owner pour les lignes de gate des stories.
  - Décidé par : coordinateur (sous mandat du product owner)
- **d6** · 2026-11-01 · Démonstration intégrée des références faite dans un navigateur sur l'aperçu local avec un vrai tour d'agent (rapport 28) : l'agent a émis des liens agf: ; les références résolues sont cliquables ; le clic ouvre l'onglet « · conversation » avec le bandeau de version de travail, sans changer le contexte de la conversation ; la référence #q1 ouvre la carte de la question ; la référence vers un artefact inexistant n'est pas cliquable. Les deux défauts observés sont corrigés et fusionnés sur main du front (ef667b7, rapport 30f, 405 specs) : les références sont rendues en ligne dans le corps du message sans syntaxe Markdown brute, et une référence non résolue est libellée « Référence indisponible (label) » avec sa raison. Reste : c1 (artefact créé dans la conversation et absent de main) non exercé dans le navigateur, le tour n'ayant rien écrit, mais prouvé par les tests back (rapport 21b) et les specs front (rapport 21f) ; et le bandeau « flux déconnecté » vu pendant le tour (D2), en cours d'enquête.
  - Raison : [observé] rapports 28, 30f, 21b, 21f ; sous le mandat du product owner pour les lignes de gate des stories.
  - Décidé par : coordinateur (sous mandat du product owner)
- **d7** · 2026-11-01 · Lecture acceptée de req-081#ac3 pour done : une référence que le back a signalée non résolue n'est pas cliquable et dit son indisponibilité (« Référence indisponible (label) » avec la raison) ; un artefact supprimé après la résolution de la référence donne « Artefact introuvable » dans le panneau central (chemin 404 de la lecture de conversation). C'est ce que le code fait et ce que prouvent les specs (rapport 21f, spec 4) et la démonstration (rapport 28, référence agf:zzz-999). La séquence littérale du critère (cliquer une référence vers un artefact déjà supprimé) ne peut pas se produire pour une référence que le back a déjà signalée. Le bandeau « flux déconnecté » vu pendant le tour (D2) n'est pas un critère de cette story ; il est suivi à part.
  - Raison : [observé] rapports 21b, 21f, 28, 30f ; sous le mandat du product owner pour les lignes de gate des stories.
  - Décidé par : coordinateur (sous mandat du product owner)
- **d8** · 2026-11-01 · Passage au statut done confirmé : Chaque critère cité et chaque vérification propre à la story a été vérifié, ou une exception acceptée est enregistrée dans une décision. ; La story n'est jamais remise au goût d'un template plus récent une fois `done`.
  - Raison : confirmé par coordinateur (sous mandat du product owner)
  - Décidé par : coordinateur (sous mandat du product owner)
