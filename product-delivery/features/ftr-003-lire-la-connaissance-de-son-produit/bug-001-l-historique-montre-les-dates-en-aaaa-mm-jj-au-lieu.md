---
id: bug-001
type: bug
title: "L'historique montre les dates en AAAA-MM-JJ au lieu de JJ/MM/AAAA"
status: done
template_version: 2
severity: P3
requirements: [req-024]
depends_on: []
---

# bug-001 · L'historique montre les dates en AAAA-MM-JJ au lieu de JJ/MM/AAAA

## Description

Dans l'historique d'un artefact (sc-006), chaque version porte une date écrite en AAAA-MM-JJ, par exemple 2026-10-21, alors que l'expérience demande JJ/MM/AAAA, soit 21/10/2026, partout où l'interface montre une date `[document]` (`experience#d7`).
Un lecteur français lit la date à l'envers et la compare mal à celles du reste de l'interface.
Sévérité P3 `[hypothèse]` : l'information est juste, seul le format est faux, et le contournement est de lire la date telle qu'elle est écrite.

## Reproduction

1. Ouvrir l'application sur l'espace déclaré, puis l'historique d'un artefact qui a plusieurs versions (sc-006) `[observé]`.
2. Lire la date de chaque version dans la ligne du temps.
3. Obtenu : « 2026-10-21 ». Attendu : « 21/10/2026 ».
4. Le même format est attendu partout où l'interface montre une date, pas seulement dans l'historique.

La constatation vient de la lecture du code du front par la passe UX du 2026-10-21 `[observé]` (`agf-studio-front:src/app/artifacts/artifact-history.component.ts`, ligne 28 : la date est coupée à ses dix premiers caractères) ; elle n'a pas été rejouée dans un navigateur.

## Hypothèse de cause

La date reçue du back end est au format ISO et le front n'en garde que les dix premiers caractères, sans la mettre en forme `[hypothèse]`.
Les autres écrans qui montrent une date sont à relire avec la même règle.

## Critères d'acceptation

1. **Le comportement attendu est respecté**
   **Étant donné** un artefact dont la dernière version date du 21 octobre 2026
   **Quand** l'utilisateur ouvre son historique
   **Alors** la date de cette version s'affiche « 21/10/2026 », conformément à req-024#ac1, et toute autre date de l'interface suit le même format
2. **Des tests couvrent la condition trouvée et corrigée**
   **Étant donné** la suite de tests
   **Quand** elle s'exécute
   **Alors** un test qui échoue avant la correction et passe après couvre la date de l'historique, et un test couvre chaque autre écran qui montre une date
3. **Ou : aucun changement n'est nécessaire, preuve à l'appui**
   **Étant donné** la reproduction
   **Quand** elle est exécutée sur le code actuel
   **Alors** la date s'affiche déjà en JJ/MM/AAAA, ou le signalement était erroné, avec la preuve consignée dans une décision ; ce critère remplace 1 et 2

## Références

- experience#d7 — la date s'écrit JJ/MM/AAAA
- req-024#ac1 — l'historique d'un artefact
- agf-studio-front:src/app/artifacts/artifact-history.component.ts — `[observé]`
- Rapport de la passe UX du 2026-10-21, constat 1

## Décisions

- **d1** · 2026-11-01 · Passage au statut ready confirmé : La reproduction peut être suivie par quelqu'un qui n'était pas dans la conversation, avec les valeurs obtenues et attendues. ; L'hypothèse de cause nomme l'endroit où se trouve probablement le défaut et ne prescrit aucun correctif. ; La sévérité (`severity`) est renseignée, avec une raison en une ligne dans le corps. ; Le champ `requirements` liste le ou les requirements que le bug casse, ou la description dit que le comportement cassé n'est pas encore documenté. ; Les critères d'acceptation sont exécutables et incluent le critère que les tests couvrent le correctif et le critère qu'aucun changement n'est nécessaire.
  - Raison : confirmé par analyst (mandat du product owner, bug relu en entier)
  - Décidé par : analyst (mandat du product owner, bug relu en entier)
- **d2** · 2026-11-01 · Correction livrée et vérifiée [observé] : l'historique affiche les dates en JJ/MM/AAAA (front 7eeb615 spec rouge avant correction, 791d68e correction par le pipe date déjà utilisé ailleurs). La suite du front passe à 420 puis 424 specs, dont celles de l'historique (req-024#ac1, req-024#ac5, nouvelle spec du 21 octobre 2026). Les autres écrans à date (aperçu du vault, question résolue de la page d'un artefact, journal des décisions) étaient déjà en JJ/MM/AAAA et couverts par resumption.component.spec.ts et les specs du journal. Reste hors de ce bug : le journal des décisions garde son propre formatage de date (repli « inconnue »), à unifier plus tard.
  - Raison : Preuve du critère 1 (comportement attendu) et du critère 2 (tests de la condition corrigée) ; le critère 3 (aucun changement) ne s'applique pas.
  - Décidé par : analyst
- **d3** · 2026-11-01 · Passage au statut done confirmé : Soit les critères 1 et 2 sont tenus, soit le critère 3 est tenu et sa preuve est enregistrée dans une décision.
  - Raison : confirmé par analyst (mandat du product owner, après revue du diff et suite verte)
  - Décidé par : analyst (mandat du product owner, après revue du diff et suite verte)
