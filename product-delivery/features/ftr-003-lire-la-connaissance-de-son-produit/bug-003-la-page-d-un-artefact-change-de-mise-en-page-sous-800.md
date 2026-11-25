---
id: bug-003
type: bug
title: "La page d'un artefact change de mise en page sous 800 px"
status: dropped
template_version: 1
severity: P3
requirements: [req-016]
depends_on: []
---

# bug-003 · La page d'un artefact change de mise en page sous 800 px

## Description

Quand la fenêtre fait moins de 800 px de large, la page d'un artefact (sc-004) passe ses colonnes en une seule `[observé]`.
L'expérience décide que rien ne s'adapte sous la largeur minimale de 1280 px : la page garde sa mise en page de poste de travail `[document]` (`experience#d6`, « Fondations »).
Sévérité P3 `[hypothèse]` : l'application est faite pour un poste de travail, et seule une fenêtre très étroite voit la différence.
Le lien `requirements: [req-016]` (la page d'un artefact) est une `[hypothèse]`.

## Reproduction

1. Ouvrir la page d'un artefact dans une fenêtre de navigateur de poste, puis la réduire sous 800 px de large.
2. Observer la mise en page de la page.
3. Obtenu : les colonnes se replient en une seule sous 800 px. Attendu : aucun changement de mise en page sous 1280 px.

La constatation vient de la lecture du code du front par la passe UX du 2026-10-21 `[observé]` (`agf-studio-front:src/app/artifacts/artifact-page.component.css`, ligne 21) ; elle n'a pas été rejouée dans un navigateur.

## Hypothèse de cause

Une règle de largeur propre à la page replie la grille sous 800 px, alors que l'expérience n'en prévoit aucune `[hypothèse]`.

## Critères d'acceptation

1. **Le comportement attendu est respecté**
   **Étant donné** la page d'un artefact ouverte dans une fenêtre de moins de 1280 px de large
   **Quand** la fenêtre est réduite sous 800 px
   **Alors** la mise en page de la page ne change pas, conformément à `experience#d6` et à req-016
2. **Des tests couvrent la condition trouvée et corrigée**
   **Étant donné** la suite de tests
   **Quand** elle s'exécute
   **Alors** un test qui échoue avant la correction et passe après couvre la mise en page sous 800 px, et un test couvre chaque autre écran qui change de mise en page sous 1280 px
3. **Ou : aucun changement n'est nécessaire, preuve à l'appui**
   **Étant donné** la reproduction
   **Quand** elle est exécutée sur le code actuel
   **Alors** la mise en page ne change déjà pas sous 1280 px, ou le signalement était erroné, avec la preuve consignée dans une décision ; ce critère remplace 1 et 2

## Références

- experience#d6 — navigateurs, poste de travail, 1280 px minimum, rien ne s'adapte en dessous
- req-016 — ouvrir la page d'un artefact depuis la liste `[hypothèse]`
- agf-studio-front:src/app/artifacts/artifact-page.component.css — `[observé]`

## Décisions

- **d1** · 2026-11-01 · bug-003 est abandonné : la page d'un artefact adapte sa mise en page sous 1280 px, ce que experience#d28 (2026-10-29) autorise, et le seul reste du code est un ajustement de remplissage à 800 px sans test de rupture. Le signalement décrit un état dépassé par la décision d'expérience. Décidé par le product owner le 2026-11-01 [déclaré].
  - Raison : Le comportement signalé comme défaut est devenu le comportement voulu (experience#d28).
  - Décidé par : analyst
