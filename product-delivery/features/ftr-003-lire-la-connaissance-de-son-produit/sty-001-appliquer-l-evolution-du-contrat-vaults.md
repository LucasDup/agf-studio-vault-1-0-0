---
id: sty-001
type: story
title: "Le fichier OpenAPI du back end existe et porte le contrat vaults"
status: in-progress
template_version: 3
requirements: []
depends_on: [sty-031]
role: builder
repositories: [agf-studio-back]
---

# sty-001 · Le fichier OpenAPI du back end existe et porte le contrat vaults

## Description

Story de livraison sans requirement propre : elle crée le fichier OpenAPI du back end à partir du fichier de contrat de la feature et y met la route des vaults configurés, que les autres stories de la feature lisent.

## Critères d'acceptation

1. **Le fichier OpenAPI existe et décrit la route des vaults** (`sty-001#c1`)
   **Étant donné** le fichier de contrat `vaults` du dossier `contracts/` de la feature, évolution compatible
   **Quand** le fichier OpenAPI du back end est ouvert
   **Alors** il décrit la route de liste des vaults configurés avec les paramètres, la forme de la réponse et la forme de l'erreur du fichier de contrat
2. **Le fichier OpenAPI est valide** (`sty-001#c2`)
   **Étant donné** le fichier OpenAPI du back end
   **Quand** un outil de validation OpenAPI le lit
   **Alors** il le déclare valide

## Limites

- À ne pas modifier : le fichier de contrat de la feature, qui reste la source de la forme du contrat.

## Références

- adr-036 — la première story copie le contrat de la feature dans le fichier OpenAPI du code
- contrat vaults (`vaults.yaml`) — liste des vaults configurés

## Décisions

- **d1** · 2026-10-21 · The title says what exists or works when the story is done, and the description is one sentence.
  - Raison : Revue de conception de ftr-003 (ftr-003#d5) : la ligne tient pour cette story.
  - Décidé par : reviewer
- **d2** · 2026-10-21 · `requirements` is not empty, or the description says why the story is delivery-only (migration, flag, set-up).
  - Raison : Revue de conception de ftr-003 (ftr-003#d5) : la ligne tient pour cette story.
  - Décidé par : reviewer
- **d3** · 2026-10-21 · Acceptance criteria are cited as `req-<nnn>#acN` (they resolve in the linked requirements, none is copied) or are story-only checks written in French Gherkin; at least one of the two exists.
  - Raison : Revue de conception de ftr-003 (ftr-003#d5) : la ligne tient pour cette story.
  - Décidé par : reviewer
- **d4** · 2026-10-21 · Each assumption is an open question offered to the user; no blocking question is open; every reference resolves.
  - Raison : Revue de conception de ftr-003 (ftr-003#d5) : la ligne tient pour cette story.
  - Décidé par : reviewer
- **d5** · 2026-10-21 · The story is one slice that a single working session can plan and finish, and each criterion is checkable without having written the code.
  - Raison : Revue de conception de ftr-003 (ftr-003#d10) : le contrat revu par l architecte porte ce que les critères demandent, la ligne tient pour cette story.
  - Décidé par : reviewer
- **d6** · 2026-10-21 · Passage au statut ready confirmé pour les stories de ftr-003 : Le titre dit ce qui existe ou fonctionne une fois la story terminée, et la description tient en une phrase. ; Le champ `requirements` n'est pas vide, ou la description dit pourquoi la story ne concerne que la livraison (migration, drapeau, mise en place). ; Les critères d'acceptation sont cités sous la forme `req-<nnn>#acN` (ils se résolvent dans les requirements liés, aucun n'est copié) ou sont des vérifications propres à la story écrites en Gherkin français ; l'un des deux au moins existe. ; La story est une tranche qu'une seule session peut planifier et terminer, et chaque critère est vérifiable sans avoir écrit le code. ; Chaque hypothèse est une question ouverte proposée à l'utilisateur ; aucune question bloquante n'est ouverte ; chaque référence se résout. ; La checklist est validée, et pour une story d'une feature, la feature n'est pas `dropped`.
  - Raison : confirmé par coordinateur (délégation du product owner, 2026-10-21)
  - Décidé par : coordinateur (délégation du product owner, 2026-10-21)
- **d7** · 2026-10-21 · Passage au statut ready confirmé : Le titre dit ce qui existe ou fonctionne une fois la story terminée, et la description tient en une phrase. ; Le champ `requirements` n'est pas vide, ou la description dit pourquoi la story ne concerne que la livraison (migration, drapeau, mise en place). ; Les critères d'acceptation sont cités sous la forme `req-<nnn>#acN` (ils se résolvent dans les requirements liés, aucun n'est copié) ou sont des vérifications propres à la story écrites en Gherkin français ; l'un des deux au moins existe. ; La story est une tranche qu'une seule session peut planifier et terminer, et chaque critère est vérifiable sans avoir écrit le code. ; Chaque hypothèse est une question ouverte proposée à l'utilisateur ; aucune question bloquante n'est ouverte ; chaque référence se résout. ; La checklist est validée, et pour une story d'une feature, la feature n'est pas `dropped`.
  - Raison : confirmé par coordinateur (délégation du product owner, 2026-10-21)
  - Décidé par : coordinateur (délégation du product owner, 2026-10-21)

## Questions ouvertes

- **q2** · 2026-10-21 · open · the devops step reported blocked: I changed nothing in agf-studio-back. The acceptance failure comes from the repo having no application code, which is not a CI-file problem. In `ci-failure.json` the stack came up with mongo and wiremock healthy, then `agf-studio-back` exited with code 1 before it could report healthy. The stack logs have no lines from the back container, so I inferred the cause. The repo has no `src/main`, only `contracts/openapi.yaml` and a contract test. `ci/build` therefore produces a jar with no `Main-Class`, and `.agf/app.Dockerfile` runs it with `java -jar`, which fails at once with "no main manifest attribute". I did not invent an application or a stub server to get around this. The back needs a Spring Boot application with a health route (builder work). The acceptance repo's `compose.yaml` should probably not start the back for sty-001 (tester/devops of that repo). I audited the files that exist, and none needed a fix. | Audit of agf-studio-back, files written: `ci/build`, `ci/unit` and `ci/contract` are executable (100755) and follow the contract. Exit codes are 0, 1 or 2. `AGF_REPORTS_DIR` is guarded with exit 2. Maven runs with the wagon transport and proxy properties, and `ci/unit` excludes the `testcontainers` group. `ci/contract` uses `oasdiff` and `yq` and falls back to the versioned contract while the jar has no main class. | Audit, files not written: there is no `ci/accessibility` because the repo has no `angular.json`. No Jenkinsfile was created, and the repo has no GitLab CI or GitHub workflow files. There are no legacy `ci/*` scripts to remove. | Audit of the runner image: `.agf/runner.Dockerfile` has exactly one `FROM` (`FROM ${AGF_BASE_IMAGE}` after `ARG AGF_BASE_IMAGE`). It imports the company CA into the JDK, installs Maven 3.9.9 from Maven Central, writes `/etc/mavenrc`, adds `oasdiff` and `yq`, and ends on `USER agf`. A `grep -x` on the FROM line returned nothing because of regex quoting; `grep -Fx` finds it. | Audit of the app image: `.agf/app.Dockerfile` copies `target/*.jar` and starts it with `java -jar`. This is correct once the jar is executable, but today it exits 1, which stops `docker compose up` for the whole stack. | Maven wrapper: the repo has no `mvnw`, so the scripts use the image's `mvn`, as designed. The wrapper checks (mode 100755, `distributionUrl`) do not apply. | Not run: the Docker image build, `shellcheck` (not installed here) and the `ci/*` scripts (no `mvn` or `java` in this environment). Nothing was executed. | Open point for the tester or the orchestrator: criteria sty-001#c1 and #c2 are judged on the OpenAPI file, and #c2 is declared white-box. They do not need the back running, but the acceptance stack still starts it, so the stage errors.
  - Posée par : exécution headless
  - Responsable : pilote métier
  - Bloquante : oui

## Trace

- 2026-10-21 · sandbox-product-20261021t072714z-ftr-003-build-sty-001/build-7 · agf-studio-back@ce2748946a29f7785ea10a29446754f5e07d5254 · build passed, unit passed, contract passed, accessibility skipped, acceptance error
