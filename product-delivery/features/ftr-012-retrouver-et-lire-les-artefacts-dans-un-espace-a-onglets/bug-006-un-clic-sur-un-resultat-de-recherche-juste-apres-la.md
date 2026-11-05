---
id: bug-006
type: bug
title: "Un clic sur un résultat de recherche juste après la saisie n'ouvre rien"
status: done
template_version: 3
severity: P3
requirements: [req-077]
depends_on: []
role: builder
repositories: [agf-studio-front]
---

# bug-006 · Un clic sur un résultat de recherche juste après la saisie n'ouvre rien

## Description

Dans la recherche d'un artefact par son titre ou son ID, un clic sur un résultat fait juste après la saisie n'a rien ouvert, deux fois sur la revue ; un second clic, ou un clic quand le champ n'avait plus le focus, a fonctionné `[observé]`.
Attendu : un clic sur un résultat affiché ouvre l'artefact, quel que soit le moment où il est fait (req-077) `[hypothèse]`.
Sévérité P3 `[hypothèse]` : un second clic suffit, mais un nouveau venu peut croire la recherche en panne.

## Reproduction

1. Ouvrir un espace, puis la recherche (`data-testid="shell-artifact-search-action"`) ; saisir un fragment de titre ou d'ID dans `data-testid="shell-artifact-search-input"`.
2. Cliquer sans attendre, le champ gardant le focus, sur le premier `data-testid="shell-artifact-search-result"`.
3. Obtenu : rien ne s'ouvre, deux fois sur la revue `[observé]`. Attendu : l'artefact s'ouvre à son adresse (`bug-006#c1`).

La cause n'est pas établie et la reproduction est irrégulière : la revue ne dit ni le nombre d'essais ni le délai entre la saisie et le clic.
Elle n'a pas été rejouée sur le `main` d'aujourd'hui. Le premier geste est de la rejouer avec un clic immédiat après chaque frappe (test de composant du front), et de noter le résultat.

## Hypothèse de cause

La liste de résultats se redessine entre la saisie et le clic (lecture d'ac8 de req-077, attente et nouvelle tentative), si bien que le clic vise un élément remplacé `[hypothèse]`.
Le focus du champ ou la fermeture du panneau au moment du clic peut aussi absorber le premier clic `[hypothèse]`.

## Critères d'acceptation

1. **Le comportement attendu est respecté**
   **Étant donné** une recherche dont les résultats viennent de s'afficher après une saisie
   **Quand** l'utilisateur clique sur un résultat sans attendre
   **Alors** l'artefact s'ouvre à son adresse, conformément à req-077
2. **Des tests couvrent la condition trouvée et corrigée**
   **Étant donné** la suite de tests
   **Quand** elle s'exécute
   **Alors** un test qui échoue avant la correction et passe après couvre un clic immédiatement après la saisie, champ encore focalisé, et un test couvre le clic après une nouvelle frappe pendant l'attente des résultats
3. **Ou : aucun changement n'est nécessaire, preuve à l'appui**
   **Étant donné** la reproduction
   **Quand** elle est exécutée sur le code actuel
   **Alors** le clic ouvre toujours l'artefact, ou le signalement ne se reproduit pas, avec les essais consignés dans une décision ; ce critère remplace 1 et 2

## Références

- req-077 — rechercher un artefact par son titre ou son ID (ac1, ac2, ac8)
- ftr-012, sty-074 — la recherche dans l'espace à onglets
- src-014 (§ 5) — les deux échecs observés
- agf-studio-front:src/app/workspace/workspace.component.html — la fenêtre de recherche et sa liste de résultats `[observé]`

## Décisions

- **d1** · 2026-11-05 · Lignes de la porte ready confirmées après lecture indépendante du ticket : The reproduction can be followed by someone who was not in the conversation, with actual and expected values. | The cause hypothesis names where the defect likely lives and prescribes no fix. | `severity` is set, with a one-line reason in the body. | `requirements` lists the requirement(s) the bug breaks, or the description says the broken behaviour is not documented yet. | The acceptance criteria are runnable and include the tests-cover-the-fix criterion and the no-change-needed criterion.
  - Raison : lecture indépendante du ticket, critères observables, repository et rôle nommés
  - Décidé par : reviewer
- **d2** · 2026-11-05 · Passage au statut ready confirmé : La reproduction peut être suivie par quelqu'un qui n'était pas dans la conversation, avec les valeurs obtenues et attendues. ; L'hypothèse de cause nomme l'endroit où se trouve probablement le défaut et ne prescrit aucun correctif. ; La sévérité (`severity`) est renseignée, avec une raison en une ligne dans le corps. ; Le champ `requirements` liste le ou les requirements que le bug casse, ou la description dit que le comportement cassé n'est pas encore documenté. ; Les critères d'acceptation sont exécutables et incluent le critère que les tests couvrent le correctif et le critère qu'aucun changement n'est nécessaire.
  - Raison : confirmé par reviewer
  - Décidé par : reviewer
- **d3** · 2026-11-05 · [observé] Critère 3 : le signalement ne se reproduit pas sur le front ba8e2b2. Trois rejouements au pointeur réel (test à la souris dans Chrome, résultat touché au point où il est dessiné, mousedown puis mouseup puis click, le focus passant du champ au lien) ouvrent l'artefact : clic juste après la frappe, le champ focalisé ; clic après trois frappes enchaînées ; clic sur un résultat arrivé alors que la liste des artefacts se chargeait encore. Sur la branche fix/bug-005-006 (commit 245c693), preuve : workspace.component.spec.ts, trois tests « bug-006 ». Pas de nombre d'essais ni de délai dans la revue ; une piste non traitée : seuls le titre et l'ID du résultat sont dans le lien, un clic sur le type, la pastille de statut ou le remplissage de la ligne n'ouvre rien .
  - Raison : Aucun changement n'est justifié sans reproduction ; la piste de la ligne cliquable est à décider par le product owner.
  - Décidé par : analyste
- **d4** · 2026-11-05 · [observé] Corrigé : la ligne entière ouvre l'artefact (commit 23f6da0, branche fix/bug-005-006). Le lien de la ligne contient maintenant le titre, l'ID, le type et la pastille ; le remplissage appartient au lien, qui reste le seul élément focalisable du résultat. Preuve : workspace.component.spec.ts, test « bug-006 : un clic sur le remplissage ou la pastille de la ligne ouvre l'artefact », qui échoue sur l'ancien balisage et passe après. Critère 1 ; les trois rejouements de d3 restent verts. Ceci remplace le critère 3 retenu en d3 pour bug-006.
  - Raison : La piste de d3 (seuls titre et ID dans le lien) est traitée à la demande du coordinateur.
  - Décidé par : analyste
- **d5** · 2026-11-05 · Ligne de la porte done confirmée, critère 1 (les tests couvrent la correction, d4) : la ligne entière ouvre l'artefact, commit 8a78296 sur la branche principale du front ; le test de la ligne échoue sur l'ancien balisage. Either criteria 1 and 2 hold, or criterion 3 holds with its evidence recorded as a decision.
  - Raison : relecture indépendante du coordinateur (diff html/css + specs), fusion 8a78296, gates ci/lint, Karma 1430, build et csp verts
  - Décidé par : reviewer
- **d6** · 2026-11-05 · Passage au statut done confirmé : Soit les critères 1 et 2 sont tenus, soit le critère 3 est tenu et sa preuve est enregistrée dans une décision.
  - Raison : confirmé par reviewer
  - Décidé par : reviewer
- **d7** · 2026-11-05 · Ligne de la porte done confirmée, critère 1 (les tests couvrent la correction, d4) : la ligne entière ouvre l'artefact, commit 8a78296 sur la branche principale du front ; le test de la ligne échoue sur l'ancien balisage. Either criteria 1 and 2 hold, or criterion 3 holds with its evidence recorded as a decision.
  - Raison : relecture indépendante du coordinateur (diff html/css + specs), fusion 8a78296, gates ci/lint, Karma 1430, build et csp verts
  - Décidé par : reviewer
