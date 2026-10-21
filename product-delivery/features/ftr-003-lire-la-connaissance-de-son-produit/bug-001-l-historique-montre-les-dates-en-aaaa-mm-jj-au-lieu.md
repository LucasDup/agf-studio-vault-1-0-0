---
id: bug-001
type: bug
title: "L'historique montre les dates en AAAA-MM-JJ au lieu de JJ/MM/AAAA"
status: draft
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
