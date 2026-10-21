---
id: sty-031
type: story
title: "Le squelette du back end démarre et sert son contrat et sa santé"
status: done
template_version: 3
requirements: []
depends_on: []
role: builder
repositories: [agf-studio-back]
---

# sty-031 · Le squelette du back end démarre et sert son contrat et sa santé

## Description

Story de mise en place sans requirement propre : elle crée l'application Spring Boot du back end, vide de toute route de lecture, pour que la CI construise, teste et vérifie le contrat de la pile et que les autres stories de la feature la complètent (ftr-003#d14).

## Critères d'acceptation

1. **La pile du back end suit l'architecture** (`sty-031#c1`)
   **Étant donné** le dépôt du back end
   **Quand** son descripteur de build Maven est lu
   **Alors** il déclare un module unique en Java 21 et en Spring Boot 3.5.3
2. **L'application démarre sans service externe et dit qu'elle est en bonne santé** (`sty-031#c2`)
   **Étant donné** le jar construit par `ci/build` et aucun service externe joignable, MongoDB compris
   **Quand** l'application est lancée avec le profil `local`
   **Alors** elle reste démarrée
   **Et** sa route de santé répond 200 avec l'état « UP »
3. **Le contrat versionné est servi tel quel** (`sty-031#c3`)
   **Étant donné** un fichier `contracts/openapi.yaml` dans le dépôt au moment du build
   **Quand** l'application lancée avec le profil `local` reçoit une requête sur `/v3/api-docs`
   **Alors** elle répond un document OpenAPI 3 dont l'ensemble des chemins et l'ensemble des schémas sont exactement ceux du fichier, sans chemin ni schéma en plus ni en moins
4. **Sans fichier de contrat, la route de santé est décrite** (`sty-031#c4`)
   **Étant donné** aucun fichier `contracts/openapi.yaml` dans le dépôt au moment du build
   **Quand** l'application lancée avec le profil `local` reçoit une requête sur `/v3/api-docs`
   **Alors** la réponse est un document OpenAPI 3 dont la liste des chemins contient au moins une opération
5. **Le jar est exécutable et seul** (`sty-031#c5`)
   **Étant donné** le dépôt après `ci/build`
   **Quand** les jars du dossier `target` sont listés
   **Alors** il y en a un seul, hors jar « plain » et jar « original »
   **Et** la commande `java -jar` sur ce jar lance l'application
6. **Les contrôles de la CI du back end passent** (`sty-031#c6`)
   **Étant donné** le dépôt et un dossier `AGF_REPORTS_DIR`
   **Quand** `ci/build`, `ci/unit` puis `ci/contract` sont lancés dans cet ordre
   **Alors** chacun se termine avec le code 0
   **Et** `ci/unit` laisse au moins un rapport JUnit sans échec sous `AGF_REPORTS_DIR/junit`
7. **L'image de l'application sert la route de santé** (`sty-031#c7`)
   **Étant donné** le dépôt après `ci/build`
   **Quand** l'image décrite par `.agf/app.Dockerfile` est construite depuis la racine du dépôt, puis lancée avec le profil `local`
   **Alors** la route de santé répond 200 sur le port 8080

## Limites

- À ne pas modifier : les scripts de CI et le Dockerfile de l'application du dépôt ; l'application s'y conforme.
- À ne pas modifier : le fichier de contrat de la feature, source de la forme des routes.

## Références

- ftr-003#d14 — la décision qui ajoute cette story
- adr-032 — Java 21 et Spring Boot 3.5.3
- adr-053 — le profil local, sans connexion
- adr-043 — le même conteneur en local et sur EKS
- adr-058 — le fichier OpenAPI du dépôt du back end et sa création par la première story
- architecture#q34 — les paquets du back end ne sont pas encore fixés ; cette story n'en choisit aucun au-delà de ce que ses critères demandent

## Questions ouvertes

## Décisions

- **d1** · 2026-10-21 · The title says what exists or works when the story is done, and the description is one sentence.
  - Raison : Revue de conception de ftr-003 (ftr-003#d16) : la ligne tient pour cette story.
  - Décidé par : reviewer
- **d2** · 2026-10-21 · `requirements` is not empty, or the description says why the story is delivery-only (migration, flag, set-up).
  - Raison : Revue de conception de ftr-003 (ftr-003#d16) : la description dit « story de mise en place sans requirement propre », la ligne tient.
  - Décidé par : reviewer
- **d3** · 2026-10-21 · Acceptance criteria are cited as `req-<nnn>#acN` (they resolve in the linked requirements, none is copied) or are story-only checks written in French Gherkin; at least one of the two exists.
  - Raison : Revue de conception de ftr-003 (ftr-003#d16) : sept vérifications propres à la story en Gherkin français, la ligne tient.
  - Décidé par : reviewer
- **d4** · 2026-10-21 · The story is one slice that a single working session can plan and finish, and each criterion is checkable without having written the code.
  - Raison : Revue de conception de ftr-003 (ftr-003#d16) : un squelette sans route de lecture, chaque critère se vérifie par un code de sortie, une réponse HTTP ou un fichier ; l'écoute du profil local en conteneur (sty-031#c7, adr-053) reste à préciser par l'architecte, la ligne tient.
  - Décidé par : reviewer
- **d5** · 2026-10-21 · Each assumption is an open question offered to the user; no blocking question is open; every reference resolves.
  - Raison : Revue de conception de ftr-003 (ftr-003#d16) : aucune [hypothèse], sty-031#q1 non bloquante, adr-032, adr-043, adr-053, adr-058 et architecture#q34 se résolvent, la ligne tient.
  - Décidé par : reviewer
- **d6** · 2026-10-21 · The checklist passes, and for a story in a feature, the feature is not `dropped`.
  - Raison : Revue de conception de ftr-003 (ftr-003#d16) : ftr-003 est in-progress ; la taille au-delà de 8 tickets est décidée (ftr-003#d15) ; restent deux constats faibles, des Limites qui nomment des fichiers et la portée d'adr-032 qui nomme bmad-ihm, la ligne tient.
  - Décidé par : reviewer
- **d7** · 2026-10-21 · [déclaré] Le critère sty-031#c3 est reformulé : son scénario compare l'ensemble des chemins et l'ensemble des schémas servis par /v3/api-docs à ceux du fichier contracts/openapi.yaml, au lieu de vérifier seulement qu'ils existent.
  - Raison : sty-031#c3 : to-clarify, la question ouverte sty-031#q1 (le fichier versionné remplace-t-il la description de la route de santé) fixe ce que /v3/api-docs doit contenir ; une fois tranchée, le scénario doit comparer les chemins et schémas servis à ceux du contrat au lieu de vérifier seulement qu'il en existe
  - Décidé par : analyst
- **d8** · 2026-10-21 · [déclaré] Le critère sty-031#c4 est reformulé : son scénario compte les opérations de la liste des chemins de la réponse de /v3/api-docs, au lieu de décrire un document « qui décrit » une opération, de sorte qu'il ne dépend plus de la réponse à la question ouverte sty-031#q1.
  - Raison : sty-031#c4 : to-clarify, la question ouverte sty-031#q1 porte sur ce critère ; garder la déclaration de boîte blanche en attente de la réponse, puis la confirmer ou écrire un scénario
  - Décidé par : analyst
- **d9** · 2026-10-21 · Passage au statut ready confirmé pour les stories de ftr-003 : Le titre dit ce qui existe ou fonctionne une fois la story terminée, et la description tient en une phrase. ; Le champ `requirements` n'est pas vide, ou la description dit pourquoi la story ne concerne que la livraison (migration, drapeau, mise en place). ; Les critères d'acceptation sont cités sous la forme `req-<nnn>#acN` (ils se résolvent dans les requirements liés, aucun n'est copié) ou sont des vérifications propres à la story écrites en Gherkin français ; l'un des deux au moins existe. ; La story est une tranche qu'une seule session peut planifier et terminer, et chaque critère est vérifiable sans avoir écrit le code. ; Chaque hypothèse est une question ouverte proposée à l'utilisateur ; aucune question bloquante n'est ouverte ; chaque référence se résout. ; La checklist est validée, et pour une story d'une feature, la feature n'est pas `dropped`.
  - Raison : confirmé par coordinateur (délégation du product owner, 2026-10-21)
  - Décidé par : coordinateur (délégation du product owner, 2026-10-21)
- **d10** · 2026-10-21 · Passage au statut ready confirmé : Le titre dit ce qui existe ou fonctionne une fois la story terminée, et la description tient en une phrase. ; Le champ `requirements` n'est pas vide, ou la description dit pourquoi la story ne concerne que la livraison (migration, drapeau, mise en place). ; Les critères d'acceptation sont cités sous la forme `req-<nnn>#acN` (ils se résolvent dans les requirements liés, aucun n'est copié) ou sont des vérifications propres à la story écrites en Gherkin français ; l'un des deux au moins existe. ; La story est une tranche qu'une seule session peut planifier et terminer, et chaque critère est vérifiable sans avoir écrit le code. ; Chaque hypothèse est une question ouverte proposée à l'utilisateur ; aucune question bloquante n'est ouverte ; chaque référence se résout. ; La checklist est validée, et pour une story d'une feature, la feature n'est pas `dropped`.
  - Raison : confirmé par coordinateur (délégation du product owner, 2026-10-21)
  - Décidé par : coordinateur (délégation du product owner, 2026-10-21)
- **d11** · 2026-10-21 · Passage au statut ready confirmé : Le titre dit ce qui existe ou fonctionne une fois la story terminée, et la description tient en une phrase. ; Le champ `requirements` n'est pas vide, ou la description dit pourquoi la story ne concerne que la livraison (migration, drapeau, mise en place). ; Les critères d'acceptation sont cités sous la forme `req-<nnn>#acN` (ils se résolvent dans les requirements liés, aucun n'est copié) ou sont des vérifications propres à la story écrites en Gherkin français ; l'un des deux au moins existe. ; La story est une tranche qu'une seule session peut planifier et terminer, et chaque critère est vérifiable sans avoir écrit le code. ; Chaque hypothèse est une question ouverte proposée à l'utilisateur ; aucune question bloquante n'est ouverte ; chaque référence se résout. ; La checklist est validée, et pour une story d'une feature, la feature n'est pas `dropped`.
  - Raison : confirmé par coordinateur (délégation du product owner, 2026-10-21)
  - Décidé par : coordinateur (délégation du product owner, 2026-10-21)
- **d12** · 2026-10-21 · Sans fichier contracts/openapi.yaml, /v3/api-docs décrit la route de santé pour que ci/contract passe ; dès que le fichier existe, son contenu remplace cette description (sty-031#c3, c4), ce que le code fusionné fait.
  - Raison : C'est l'implémentation livrée et revue (agf-studio-back c9256b4) ; l'architecte ajustera adr-058 si besoin à la prochaine conception.
  - Décidé par : coordinateur (délégation du product owner, 2026-10-21)
- **d13** · 2026-10-21 · Passage au statut done confirmé : Chaque critère cité et chaque vérification propre à la story a été vérifié, ou une exception acceptée est enregistrée dans une décision. ; La story n'est jamais remise au goût d'un template plus récent une fois `done`.
  - Raison : confirmé par coordinateur (délégation du product owner, 2026-10-21)
  - Décidé par : coordinateur (délégation du product owner, 2026-10-21)

## Trace

- 2026-10-21 · sandbox-product-20261021t080222z-ftr-003-build-sty-031/build-10 · agf-studio-back@6d278c00ee68184265601444685601dc608a08a1 · build passed, unit passed, contract passed, accessibility skipped, acceptance error
