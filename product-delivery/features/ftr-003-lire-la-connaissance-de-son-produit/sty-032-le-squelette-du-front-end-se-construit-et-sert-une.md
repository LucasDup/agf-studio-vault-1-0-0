---
id: sty-032
type: story
title: "Le squelette du front end se construit et sert une page vide"
status: done
template_version: 1
requirements: []
depends_on: []
role: builder
repositories: [agf-studio-front]
---

# sty-032 · Le squelette du front end se construit et sert une page vide

## Description

Story de mise en place sans requirement propre : elle crée le projet Angular du front end, avec une page vide et un test, pour que la CI le construise, le teste et le serve, et que les autres stories de la feature l'enrichissent (ftr-003#d14).

## Critères d'acceptation

1. **La pile du front end suit l'architecture** (`sty-032#c1`)
   **Étant donné** le dépôt du front end
   **Quand** son fichier de dépendances est lu
   **Alors** il déclare Angular 20.3 et un fichier de verrouillage des versions est présent
   **Et** il déclare `karma-junit-reporter`, `axe-core` et `puppeteer-core` parmi les dépendances de développement
2. **Le projet se construit** (`sty-032#c2`)
   **Étant donné** le dépôt et un dossier `AGF_REPORTS_DIR`
   **Quand** `ci/build` est lancé
   **Alors** il se termine avec le code 0
   **Et** le dossier `dist` contient un fichier `index.html`
3. **Le test unitaire passe et laisse son rapport** (`sty-032#c3`)
   **Étant donné** le dépôt après `ci/build`
   **Quand** `ci/unit` est lancé
   **Alors** il se termine avec le code 0
   **Et** un rapport JUnit sous `AGF_REPORTS_DIR/junit` compte au moins un test sans échec
4. **La page vide s'affiche** (`sty-032#c4`)
   **Étant donné** la sortie de `ci/build`
   **Quand** la page d'accueil est ouverte dans un navigateur
   **Alors** elle a un titre de document, une langue déclarée et une zone principale sans contenu de lecture
5. **La page vide n'a aucune violation d'accessibilité grave** (`sty-032#c5`)
   **Étant donné** la sortie de `ci/build`
   **Quand** `ci/accessibility` est lancé
   **Alors** il se termine avec le code 0
6. **L'image sert la page, et le routage du navigateur retombe sur elle** (`sty-032#c6`)
   **Étant donné** le dépôt après `ci/build`
   **Quand** l'image décrite par `.agf/app.Dockerfile` est construite depuis la racine du dépôt, puis lancée
   **Alors** la page d'accueil répond 200 sur le port 80
   **Et** une route inconnue hors de `/api/` répond 200 avec la même page

## À préserver

- À ne pas modifier : les scripts de CI, la configuration Karma de la CI, le Dockerfile de l'application et le modèle de configuration nginx du dépôt ; le projet s'y conforme.

## Références

- ftr-003#d14 — la décision qui ajoute cette story
- adr-002 — Angular 20.3
- adr-015 — le même conteneur en local et sur EKS, le front servi avec l'appel `/api` vers le back end
- architecture#q34 — les dossiers du front ne sont pas encore fixés ; cette story n'en choisit aucun au-delà de ce que ses critères demandent

## Décisions

- **d1** · 2026-10-21 · The title says what exists or works when the story is done, and the description is one sentence.
  - Raison : Revue de conception de ftr-003 (ftr-003#d16) : la ligne tient pour cette story.
  - Décidé par : reviewer
- **d2** · 2026-10-21 · `requirements` is not empty, or the description says why the story is delivery-only (migration, flag, set-up).
  - Raison : Revue de conception de ftr-003 (ftr-003#d16) : la description dit « story de mise en place sans requirement propre », la ligne tient.
  - Décidé par : reviewer
- **d3** · 2026-10-21 · Acceptance criteria are cited as `req-<nnn>#acN` (they resolve in the linked requirements, none is copied) or are story-only checks written in French Gherkin; at least one of the two exists.
  - Raison : Revue de conception de ftr-003 (ftr-003#d16) : six vérifications propres à la story en Gherkin français, la ligne tient.
  - Décidé par : reviewer
- **d4** · 2026-10-21 · The story is one slice that a single working session can plan and finish, and each criterion is checkable without having written the code.
  - Raison : Revue de conception de ftr-003 (ftr-003#d16) : une page vide et un test, chaque critère se vérifie par un code de sortie, une réponse HTTP ou la page servie, la ligne tient.
  - Décidé par : reviewer
- **d5** · 2026-10-21 · Each assumption is an open question offered to the user; no blocking question is open; every reference resolves.
  - Raison : Revue de conception de ftr-003 (ftr-003#d16) : aucune [hypothèse], aucune question, adr-002, adr-015 et architecture#q34 se résolvent, la ligne tient.
  - Décidé par : reviewer
- **d6** · 2026-10-21 · The checklist passes, and for a story in a feature, the feature is not `dropped`.
  - Raison : Revue de conception de ftr-003 (ftr-003#d16) : ftr-003 est in-progress ; la taille au-delà de 8 tickets est décidée (ftr-003#d15) ; reste un constat faible, des Limites qui nomment des fichiers, la ligne tient.
  - Décidé par : reviewer
- **d7** · 2026-10-21 · Passage au statut ready confirmé pour les stories de ftr-003 : Le titre dit ce qui existe ou fonctionne une fois la story terminée, et la description tient en une phrase. ; Le champ `requirements` n'est pas vide, ou la description dit pourquoi la story ne concerne que la livraison (migration, drapeau, mise en place). ; Les critères d'acceptation sont cités sous la forme `req-<nnn>#acN` (ils se résolvent dans les requirements liés, aucun n'est copié) ou sont des vérifications propres à la story écrites en Gherkin français ; l'un des deux au moins existe. ; La story est une tranche qu'une seule session peut planifier et terminer, et chaque critère est vérifiable sans avoir écrit le code. ; Chaque hypothèse est une question ouverte proposée à l'utilisateur ; aucune question bloquante n'est ouverte ; chaque référence se résout. ; La checklist est validée, et pour une story d'une feature, la feature n'est pas `dropped`.
  - Raison : confirmé par coordinateur (délégation du product owner, 2026-10-21)
  - Décidé par : coordinateur (délégation du product owner, 2026-10-21)
- **d8** · 2026-10-21 · Revue du code : passed au tour 1 (run code-reviewer-4c214300) : Validé : le squelette Angular 20.3 répond aux six critères de sty-032. La capture montre une page blanche, ce que la story attend. Il reste deux retours minor : le composant racine n'est pas en OnPush, et la feuille de style globale garde le commentaire du gabarit.
  - Raison : Every cited criterion and every story-only check has been verified, or an accepted exception is recorded as a decision. | The story is never reshaped to a newer template once `done`.
  - Décidé par : reviewer
- **d9** · 2026-10-21 · Passage au statut done confirmé : Chaque critère cité et chaque vérification propre à la story a été vérifié, ou une exception acceptée est enregistrée dans une décision. ; La story n'est jamais remise au goût d'un template plus récent une fois `done`.
  - Raison : confirmé par reviewer
  - Décidé par : reviewer

## Trace

- 2026-10-21 · sandbox-product-20261021t083056z-ftr-003-build-sty-032/build-3 · agf-studio-front@5d004dc3f4a250108ab4708093dfe5cd2de2bbae · build passed, unit passed, contract skipped, accessibility passed, acceptance passed
