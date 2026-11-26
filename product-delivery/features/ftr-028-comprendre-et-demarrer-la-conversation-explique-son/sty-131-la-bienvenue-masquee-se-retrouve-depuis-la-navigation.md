---
id: sty-131
type: story
title: "La bienvenue masquée se retrouve depuis la navigation"
status: done
template_version: 1
requirements: [req-103]
depends_on: [sty-130]
role: builder
repositories: [agf-studio-front]
---

# sty-131 · La bienvenue masquée se retrouve depuis la navigation

## Description

Cette story laisse masquer le bloc de bienvenue, retient ce choix dans le navigateur de la personne pour l'espace, et le fait retrouver par le lien « Bienvenue » de la navigation, vers req-103.

## Critères d'acceptation

- `req-103#ac6` « Masqué, puis retrouvé »

## À préserver

- À ne pas modifier : le contenu du bloc et ses gestes, posés par la story précédente.
- Aucune écriture dans le vault ni dans le back end pour retenir le masquage : la mémoire est propre au navigateur et à l'espace (`prd#d54`).

## Références

- sc-002#st10 — bienvenue masquée ; sc-017#st21 — bienvenue retrouvée
- sc-002 — identifiant `vault-home-welcome-dismiss` ; sc-017 — identifiant `shell-welcome-link`
- ftr-028#d15 — « première fois » mémorisée par navigateur et par espace, un stockage bloqué revient à une première fois
- req-103#d1 — rechargement après le lien « Bienvenue »
- `agf-studio-front:src/app/workspace/workspace.component.html` — navigation de l'espace, où le lien est ajouté

## Décisions

- **d1** · 2026-11-05 · Passage au statut ready confirmé pour les stories de ftr-028 : Le titre dit ce qui existe ou fonctionne une fois la story terminée, et la description tient en une phrase. ; Le champ `requirements` n'est pas vide, ou la description dit pourquoi la story ne concerne que la livraison (migration, drapeau, mise en place). ; Les critères d'acceptation sont cités sous la forme `req-<nnn>#acN` (ils se résolvent dans les requirements liés, aucun n'est copié) ou sont des vérifications propres à la story écrites en Gherkin français ; l'un des deux au moins existe. ; La story est une tranche qu'une seule session peut planifier et terminer, et chaque critère est vérifiable sans avoir écrit le code. ; Chaque hypothèse est tranchée avec l'utilisateur ou gardée comme une décision étiquetée `[hypothèse]`. ; La checklist est validée.
  - Raison : confirmé par analyst (délégation du product owner, 2026-11-05)
  - Décidé par : analyst (délégation du product owner, 2026-11-05)
- **d3** · 2026-11-06 · Preuves et exceptions pour le passage à done. [observé] Front (agf-studio-front, commits cc65a9f, c4372c2, 550c764, b00ce7a et 03ac39a, fusionnés en 7e2132f) : req-103#ac6 (séquence) et d1 (stockage bloqué, aucun console.error) prouvés dans vault-welcome.component.spec.ts et src/app/shared/welcome-memory.spec.ts ; les tests de shell-welcome-link dans workspace.component.spec.ts (l.773-817 : depuis une page d'artefact, le lien montre le bloc sur l'accueil nouvellement créé) ; la reprise reste affichée dans vault-page.component.spec.ts. Portes du coordinateur sur main 7e2132f après la dernière fusion de la vague (2026-11-06 00:45Z) : ci/unit compact 1517 tests 0 échec, large 13 / 0, ci/lint rc=0, ci/build rc=0 (bundle initial 1,01 Mo) ; aucun worktree ni branche non fusionnée ; rien n'est poussé. Revue indépendante R10 : corriger d'abord deux fois (P1 : le lien effaçait la mémoire, le brief du coordinateur avait mal lu req-103#d1 ; P1 : depuis une autre page l'accueil se montait masqué) puis fusionner à 03ac39a. Conception : mémoire dans la clé localStorage agf-studio.welcome.dismissed.{coffre} (src/app/shared/welcome-memory.ts), chaque accès protégé ; le lien incrémente une époque et laisse une demande en mémoire « montrer à la prochaine affichage » à usage unique ; shell-welcome-link en dernier dans les actions du rail. Exceptions acceptées [déclaré] : le sélecteur du test du spectateur de sty-130 pour ac5 exclut maintenant le bouton de masquage ; une navigation annulée après le lien laisse la demande posée (P3) ; [hypothèse] les libellés « Bienvenue » (lien) et « Masquer » (bouton) sont à confirmer par le designer UX (l'id sc-017 est « proposé »).
  - Raison : Passage à done après fusion de front 7e2132f sur main, après revue indépendante R10 ; remplace sty-131#d2, dont le nom de clé portait un marqueur que la règle de texte à remplir refuse.
  - Remplace : sty-131#d2
  - Décidé par : analyst (délégation du product owner, 2026-11-06)
_1 décision remplacée, voir l'historique._

- **d4** · 2026-11-06 · Passage au statut done confirmé : Chaque critère cité et chaque vérification propre à la story a été vérifié, ou une exception acceptée est enregistrée dans une décision. ; La story n'est jamais remise au goût d'un template plus récent une fois `done`.
  - Raison : confirmé par analyst (délégation du product owner, 2026-11-06)
  - Décidé par : analyst (délégation du product owner, 2026-11-06)
