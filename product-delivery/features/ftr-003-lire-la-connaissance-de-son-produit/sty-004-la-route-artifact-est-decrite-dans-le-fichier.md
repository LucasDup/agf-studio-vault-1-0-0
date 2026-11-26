---
id: sty-004
type: story
title: "La route artifact est décrite dans le fichier OpenAPI"
status: done
template_version: 1
requirements: []
depends_on: [sty-001]
role: builder
repositories: [agf-studio-back]
---

# sty-004 · La route artifact est décrite dans le fichier OpenAPI

## Description

Story de livraison sans requirement propre : elle ajoute au fichier OpenAPI du back end la route d'un artefact (frontmatter typé, corps markdown, statut, famille, fichier source), que les stories de la page lisent.

## Critères d'acceptation

1. **Le fichier OpenAPI décrit la route de l'artefact** (`sty-004#c1`)
   **Étant donné** le fichier de contrat `artifact` du dossier `contracts/` de la feature, évolution compatible
   **Quand** le fichier OpenAPI du back end est ouvert
   **Alors** il décrit la route d'un artefact avec son frontmatter typé, son corps markdown, son statut, sa famille de pastille, son fichier source et la forme de l'erreur du fichier de contrat
2. **Le fichier OpenAPI reste valide** (`sty-004#c2`)
   **Étant donné** le fichier OpenAPI du back end avec la route de l'artefact
   **Quand** un outil de validation OpenAPI le lit
   **Alors** il le déclare valide
   **Et** les routes déjà décrites n'ont pas changé

## À préserver

- À ne pas modifier : le fichier de contrat de la feature, ni les autres routes du fichier OpenAPI.

## Références

- adr-004 — chaque feature écrit son fichier de contrat, le code reste la référence
- adr-016 — le back end envoie un type, un statut, une famille et des liens typés
- contrat artifact (`artifact.yaml`) — un artefact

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
- **d4** · 2026-10-21 · The story is one slice that a single working session can plan and finish, and each criterion is checkable without having written the code.
  - Raison : Revue de conception de ftr-003 (ftr-003#d5) : la ligne tient pour cette story.
  - Décidé par : reviewer
- **d5** · 2026-10-21 · Each assumption is an open question offered to the user; no blocking question is open; every reference resolves.
  - Raison : Revue de conception de ftr-003 (ftr-003#d5) : la ligne tient pour cette story.
  - Décidé par : reviewer
- **d6** · 2026-10-21 · Passage au statut ready confirmé pour les stories de ftr-003 : Le titre dit ce qui existe ou fonctionne une fois la story terminée, et la description tient en une phrase. ; Le champ `requirements` n'est pas vide, ou la description dit pourquoi la story ne concerne que la livraison (migration, drapeau, mise en place). ; Les critères d'acceptation sont cités sous la forme `req-<nnn>#acN` (ils se résolvent dans les requirements liés, aucun n'est copié) ou sont des vérifications propres à la story écrites en Gherkin français ; l'un des deux au moins existe. ; La story est une tranche qu'une seule session peut planifier et terminer, et chaque critère est vérifiable sans avoir écrit le code. ; Chaque hypothèse est une question ouverte proposée à l'utilisateur ; aucune question bloquante n'est ouverte ; chaque référence se résout. ; La checklist est validée, et pour une story d'une feature, la feature n'est pas `dropped`.
  - Raison : confirmé par coordinateur (délégation du product owner, 2026-10-21)
  - Décidé par : coordinateur (délégation du product owner, 2026-10-21)
- **d7** · 2026-10-21 · Revue du code : passed au tour 1 (run code-reviewer-0f50841b) : Réussite : aucun retour. La route getArtifact et les schémas Artifact et Field ajoutés à contracts/openapi.yaml reprennent à l'identique le fichier de contrat artifact.yaml de la feature, la route des vaults n'a pas changé, et les tests sty-004#c1 et sty-004#c2 couvrent les deux critères. Le customizer sert désormais aussi les étiquettes du contrat versionné, ce qui va dans le sens de sa règle, et un test le vérifie.
  - Raison : Every cited criterion and every story-only check has been verified, or an accepted exception is recorded as a decision. | The story is never reshaped to a newer template once `done`.
  - Décidé par : reviewer
- **d8** · 2026-10-21 · Passage au statut done confirmé : Chaque critère cité et chaque vérification propre à la story a été vérifié, ou une exception acceptée est enregistrée dans une décision. ; La story n'est jamais remise au goût d'un template plus récent une fois `done`.
  - Raison : confirmé par reviewer
  - Décidé par : reviewer

## Trace

- 2026-10-21 · sandbox-product-20261021t094412z-ftr-003-build-sty-004/build-5 · agf-studio-back@35b0dd7a7c15ac27b520bd8780ef5620330d9357 · build passed, unit passed, contract passed, accessibility skipped, acceptance passed
