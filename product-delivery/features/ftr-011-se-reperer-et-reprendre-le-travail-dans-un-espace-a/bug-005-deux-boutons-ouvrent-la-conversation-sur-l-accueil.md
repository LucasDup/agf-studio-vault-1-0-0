---
id: bug-005
type: bug
title: "Deux boutons ouvrent la conversation sur l'accueil quand elle est disponible"
status: done
template_version: 3
severity: P3
requirements: []
depends_on: []
role: builder
repositories: [agf-studio-front]
---

# bug-005 · Deux boutons ouvrent la conversation sur l'accueil quand elle est disponible

## Description

Sur l'accueil d'un espace (sc-002) où la conversation éphémère est disponible, deux boutons font la même chose : « Ouvrir la conversation » dans la page, sous « Quelle est la suite ? », et « Conversation » dans le coin `[observé]`.
Un nouveau venu se demande si les deux diffèrent.
Attendu : une seule entrée vers la conversation sur l'accueil `[hypothèse]` ; le design écrit qu'une même chose écrite deux fois avec deux styles est un défaut, pour les pastilles, les lignes et les messages d'état, et ne dit rien des boutons `[document]` (« Principes de design », `design#d7`).
Sévérité P3 `[hypothèse]` : rien n'est bloqué, la confusion est mineure.

## Reproduction

1. Démarrer le back end avec la conversation éphémère allumée (`agf-studio.runtime=local-ephemeral`) et ouvrir l'accueil d'un espace (`/vaults/<vault>`).
2. Compter les éléments qui ouvrent la conversation : le bouton « Ouvrir la conversation » de la page, sous « Quelle est la suite ? », et le lanceur « Conversation » du coin (`data-testid="conversation-open"`).
3. Obtenu : deux éléments ouvrent la conversation `[observé]`. Attendu : un seul (`bug-005#c1`).

La revue du 2026-10-31 a vu les deux boutons ; la lecture du code du front sur `main` montre que la page affiche son bouton quand la conversation est éphémère et que la conversation latérale pose son lanceur dans le coin, sans qu'aucun des deux ne cède la place à l'autre `[observé]`.
Elle n'a pas été rejouée dans un navigateur, la conversation éphémère demandant Docker et un jeton ; le test de composant la rejoue en simulant le mode `local-ephemeral` des capacités.
Dans le profil local par défaut, où la conversation est éteinte, la page affiche sa zone de saisie (`data-testid="home-message"`) et le coin ne porte pas de bouton : le cas de la revue ne se reproduit pas à l'identique `[observé]`.

## Hypothèse de cause

La page d'accueil et la conversation latérale décident chacune de leur propre entrée vers la conversation, sans règle commune sur l'accueil `[hypothèse]`.

## Critères d'acceptation

1. **Le comportement attendu est respecté**
   **Étant donné** l'accueil d'un espace dont la conversation éphémère est disponible
   **Quand** l'utilisateur l'ouvre
   **Alors** un seul bouton ouvre la conversation `[hypothèse]`
2. **Des tests couvrent la condition trouvée et corrigée**
   **Étant donné** la suite de tests
   **Quand** elle s'exécute
   **Alors** un test qui échoue avant la correction et passe après compte les entrées vers la conversation sur l'accueil dans chaque mode (éphémère, durable, indisponible), et un test couvre une page autre que l'accueil
3. **Ou : aucun changement n'est nécessaire, preuve à l'appui**
   **Étant donné** la reproduction
   **Quand** elle est exécutée sur le code actuel
   **Alors** l'accueil n'a déjà qu'une entrée vers la conversation dans chaque mode, ou le design autorise les deux, avec la preuve consignée dans une décision ; ce critère remplace 1 et 2

## Références

- design#d7 — « Principes de design », « Un composant par chose » : pastilles, lignes et messages d'état, pas les boutons `[document]`
- sc-002 — accueil du vault
- src-014 (§ 5) — les deux boutons vus à la revue
- agf-studio-front:src/app/artifacts/vault-page.component.ts — le bouton de la page, mode éphémère `[observé]`
- agf-studio-front:src/app/conversation/side-chat.component.html — le lanceur du coin `[observé]`

## Décisions

- **d1** · 2026-11-05 · Lignes de la porte ready confirmées après lecture indépendante du ticket : The reproduction can be followed by someone who was not in the conversation, with actual and expected values. | The cause hypothesis names where the defect likely lives and prescribes no fix. | `severity` is set, with a one-line reason in the body. | `requirements` lists the requirement(s) the bug breaks, or the description says the broken behaviour is not documented yet. | The acceptance criteria are runnable and include the tests-cover-the-fix criterion and the no-change-needed criterion.
  - Raison : lecture indépendante du ticket, critères observables, repository et rôle nommés
  - Décidé par : reviewer
- **d2** · 2026-11-05 · Passage au statut ready confirmé : La reproduction peut être suivie par quelqu'un qui n'était pas dans la conversation, avec les valeurs obtenues et attendues. ; L'hypothèse de cause nomme l'endroit où se trouve probablement le défaut et ne prescrit aucun correctif. ; La sévérité (`severity`) est renseignée, avec une raison en une ligne dans le corps. ; Le champ `requirements` liste le ou les requirements que le bug casse, ou la description dit que le comportement cassé n'est pas encore documenté. ; Les critères d'acceptation sont exécutables et incluent le critère que les tests couvrent le correctif et le critère qu'aucun changement n'est nécessaire.
  - Raison : confirmé par reviewer
  - Décidé par : reviewer
- **d3** · 2026-11-05 · [observé] Critère 3 : aucun changement du code n'est nécessaire. Le lanceur du coin est masqué sur l'accueil quand la conversation est fermée depuis le front c586f80 (2026-11-03), postérieur à la revue du 2026-10-31 (front 65ea5cb) ; l'accueil en mode local-ephemeral n'a que le bouton « Ouvrir la conversation » de la page, avant l'ouverture et après « Masquer », et une page autre que l'accueil garde le lanceur seul. Rejoué sur la branche fix/bug-005-006 (commit 90fb460), preuve : workspace-chat-layout.spec.ts, deux tests « bug-005 », qui passent sur le code actuel. Le design garde l'entrée de l'accueil (sc-002 : l'accueil commence par une demande de conversation) et le lanceur fixe des autres pages (sc-017#d2).
  - Raison : Le bug 005 décrit un état antérieur à c586f80 ; les tests verrouillent l'état actuel.
  - Décidé par : analyste
- **d4** · 2026-11-05 · Ligne de la porte done confirmée, critère 3 (aucun changement nécessaire, preuve dans la décision d3) : specs « bug-005 » de workspace-chat-layout.spec.ts, fusionnées sur la branche principale du front au commit 8a78296. Either criteria 1 and 2 hold, or criterion 3 holds with its evidence recorded as a decision.
  - Raison : relecture indépendante du coordinateur (diff html/css + specs), fusion 8a78296, gates ci/lint, Karma 1430, build et csp verts
  - Décidé par : reviewer
- **d5** · 2026-11-05 · Passage au statut done confirmé : Soit les critères 1 et 2 sont tenus, soit le critère 3 est tenu et sa preuve est enregistrée dans une décision.
  - Raison : confirmé par reviewer
  - Décidé par : reviewer
- **d6** · 2026-11-05 · Ligne de la porte done confirmée, critère 3 (aucun changement nécessaire, preuve dans la décision d3) : specs « bug-005 » de workspace-chat-layout.spec.ts, fusionnées sur la branche principale du front au commit 8a78296. Either criteria 1 and 2 hold, or criterion 3 holds with its evidence recorded as a decision.
  - Raison : relecture indépendante du coordinateur (diff html/css + specs), fusion 8a78296, gates ci/lint, Karma 1430, build et csp verts
  - Décidé par : reviewer
- **d7** · 2026-11-05 · Corrigé et clos. [observé] Le main du front à 8a78296 échouait à son propre ci/unit au profil large (1400 px) sur le test « bug-005: the home has a single entry to the conversation, before and after the panel is hidden » (workspace-chat-layout.spec.ts:628, « home, panel open: Expected 1 to be 0 »), reproduit par le coordinateur sur main intact. Cause : le bouton propre de l'accueil (vault-page.component.ts:28) reste visible à côté du lecteur en largeur large. Correctif : commit 67554b0 (une règle CSS dans workspace-layout.css), fusionné en db2a665 ; profil large `13 of 13 SUCCESS` ensuite.
  - Raison : Régression du critère de ce bug au profil large, corrigée sur le front.
  - Décidé par : analyst (délégation du product owner, 2026-11-05)
