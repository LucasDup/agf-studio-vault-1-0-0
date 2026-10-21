---
id: sty-032
type: story
title: "Le squelette du front end se construit et sert une page vide"
status: draft
template_version: 3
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

## Limites

- À ne pas modifier : les scripts de CI, la configuration Karma de la CI, le Dockerfile de l'application et le modèle de configuration nginx du dépôt ; le projet s'y conforme.

## Références

- ftr-003#d14 — la décision qui ajoute cette story
- adr-032 — Angular 20.3
- adr-043 — le même conteneur en local et sur EKS, le front servi avec l'appel `/api` vers le back end
- architecture#q34 — les dossiers du front ne sont pas encore fixés ; cette story n'en choisit aucun au-delà de ce que ses critères demandent
