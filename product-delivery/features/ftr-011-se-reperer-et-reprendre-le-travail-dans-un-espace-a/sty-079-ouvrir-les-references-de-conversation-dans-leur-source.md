---
id: sty-079
type: story
title: "Ouvrir les références de conversation dans leur source"
status: in-progress
template_version: 4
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

## Limites

Les critères des requirements restent entiers. Cette story ne vaut ni acceptation de la feature ni preuve de ses autres tranches. Les décisions de navigation et de reprise déjà acceptées restent applicables.

## Références

- sc-010
- sc-017
- adr-077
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
