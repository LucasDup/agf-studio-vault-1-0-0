---
id: sty-008
type: story
title: "La liste montre les artefacts de l'espace"
status: done
template_version: 3
requirements: [req-015, req-019]
depends_on: [sty-001, sty-003, sty-032]
role: builder
repositories: [agf-studio-back, agf-studio-front]
---

# sty-008 · La liste montre les artefacts de l'espace

## Description

Un product owner ou un business analyst voit, de l'écran du vault au back end, la liste des artefacts classés par type puis par titre, avec leur statut et leur fichier source ; c'est la première tranche, qui traverse le front, l'API et la lecture du vault par les scripts d'agf-method.

## Critères d'acceptation

- `req-015#ac1` — liste de chaque artefact, classée par type puis par titre
- `req-015#ac2`
- `req-015#ac3`
- `req-015#ac4`
- `req-019#ac1` — chemin du fichier source dans la liste

1. **Un vault absent de la configuration ne renvoie aucun artefact** (`sty-008#c1`)
   **Étant donné** une clé de vault qui n'est pas dans la configuration du poste
   **Quand** la liste de ce vault est demandée
   **Alors** la réponse est une erreur qui nomme le vault
   **Et** aucun artefact d'un autre vault n'est renvoyé

## Limites

- À ne pas modifier : les fichiers du vault, qui ne se lisent que par les scripts d'agf-method.

## Références

- adr-018 — le vault se lit par les scripts d'agf-method
- adr-033 — le vault de l'URL est validé contre la configuration avant tout appel
- adr-035 — le type, le statut et la famille viennent de la méthode
- contrat vaults (`vaults.yaml`) — liste des vaults configurés, lue pour valider la clé du vault
- contrat artifact-list (`artifact-list.yaml`) — liste des artefacts d'un vault
- `experience#sc3`, `experience#st5`, `design#cp3`, `design#cp16`
- `req-037` — seuils d'ouverture d'une page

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
- **d5** · 2026-10-21 · The checklist passes, and for a story in a feature, the feature is not `dropped`.
  - Raison : Revue de conception de ftr-003 (ftr-003#d5) : la ligne tient pour cette story.
  - Décidé par : reviewer
- **d6** · 2026-10-21 · Passage au statut ready confirmé pour les stories de ftr-003 : Le titre dit ce qui existe ou fonctionne une fois la story terminée, et la description tient en une phrase. ; Le champ `requirements` n'est pas vide, ou la description dit pourquoi la story ne concerne que la livraison (migration, drapeau, mise en place). ; Les critères d'acceptation sont cités sous la forme `req-<nnn>#acN` (ils se résolvent dans les requirements liés, aucun n'est copié) ou sont des vérifications propres à la story écrites en Gherkin français ; l'un des deux au moins existe. ; La story est une tranche qu'une seule session peut planifier et terminer, et chaque critère est vérifiable sans avoir écrit le code. ; Chaque hypothèse est une question ouverte proposée à l'utilisateur ; aucune question bloquante n'est ouverte ; chaque référence se résout. ; La checklist est validée, et pour une story d'une feature, la feature n'est pas `dropped`.
  - Raison : confirmé par coordinateur (délégation du product owner, 2026-10-21)
  - Décidé par : coordinateur (délégation du product owner, 2026-10-21)
- **d7** · 2026-10-21 · Passage au statut ready confirmé : Le titre dit ce qui existe ou fonctionne une fois la story terminée, et la description tient en une phrase. ; Le champ `requirements` n'est pas vide, ou la description dit pourquoi la story ne concerne que la livraison (migration, drapeau, mise en place). ; Les critères d'acceptation sont cités sous la forme `req-<nnn>#acN` (ils se résolvent dans les requirements liés, aucun n'est copié) ou sont des vérifications propres à la story écrites en Gherkin français ; l'un des deux au moins existe. ; La story est une tranche qu'une seule session peut planifier et terminer, et chaque critère est vérifiable sans avoir écrit le code. ; Chaque hypothèse est une question ouverte proposée à l'utilisateur ; aucune question bloquante n'est ouverte ; chaque référence se résout. ; La checklist est validée, et pour une story d'une feature, la feature n'est pas `dropped`.
  - Raison : confirmé par coordinateur (délégation du product owner, 2026-10-21)
  - Décidé par : coordinateur (délégation du product owner, 2026-10-21)
- **d8** · 2026-10-21 · Passage au statut ready confirmé : Le titre dit ce qui existe ou fonctionne une fois la story terminée, et la description tient en une phrase. ; Le champ `requirements` n'est pas vide, ou la description dit pourquoi la story ne concerne que la livraison (migration, drapeau, mise en place). ; Les critères d'acceptation sont cités sous la forme `req-<nnn>#acN` (ils se résolvent dans les requirements liés, aucun n'est copié) ou sont des vérifications propres à la story écrites en Gherkin français ; l'un des deux au moins existe. ; La story est une tranche qu'une seule session peut planifier et terminer, et chaque critère est vérifiable sans avoir écrit le code. ; Chaque hypothèse est une question ouverte proposée à l'utilisateur ; aucune question bloquante n'est ouverte ; chaque référence se résout. ; La checklist est validée, et pour une story d'une feature, la feature n'est pas `dropped`.
  - Raison : confirmé par coordinateur (délégation du product owner, 2026-10-21)
  - Décidé par : coordinateur (délégation du product owner, 2026-10-21)
- **d9** · 2026-10-21 · Passage au statut ready confirmé : Le titre dit ce qui existe ou fonctionne une fois la story terminée, et la description tient en une phrase. ; Le champ `requirements` n'est pas vide, ou la description dit pourquoi la story ne concerne que la livraison (migration, drapeau, mise en place). ; Les critères d'acceptation sont cités sous la forme `req-<nnn>#acN` (ils se résolvent dans les requirements liés, aucun n'est copié) ou sont des vérifications propres à la story écrites en Gherkin français ; l'un des deux au moins existe. ; La story est une tranche qu'une seule session peut planifier et terminer, et chaque critère est vérifiable sans avoir écrit le code. ; Chaque hypothèse est une question ouverte proposée à l'utilisateur ; aucune question bloquante n'est ouverte ; chaque référence se résout. ; La checklist est validée, et pour une story d'une feature, la feature n'est pas `dropped`.
  - Raison : confirmé par coordinateur (délégation du product owner, 2026-10-21)
  - Décidé par : coordinateur (délégation du product owner, 2026-10-21)
- **d10** · 2026-10-21 · Revue du code : passed au tour 2 (run code-reviewer-289c4308) : Réussi : aucun blocker ni major ; 1 minor (la clé de vault venue de l'URL est écrite telle quelle dans les journaux). Le front et le back respectent adr-018 (lecture provisoire nommée), adr-021 et adr-033, les critères ont des tests, et les cinq captures sont conformes à sc3, st5, cp3 et cp16.
  - Raison : Every cited criterion and every story-only check has been verified, or an accepted exception is recorded as a decision. | The story is never reshaped to a newer template once `done`.
  - Décidé par : reviewer
- **d11** · 2026-10-21 · Passage au statut done confirmé : Chaque critère cité et chaque vérification propre à la story a été vérifié, ou une exception acceptée est enregistrée dans une décision. ; La story n'est jamais remise au goût d'un template plus récent une fois `done`.
  - Raison : confirmé par reviewer
  - Décidé par : reviewer

## Questions ouvertes

## Trace

- 2026-10-21 · sandbox-product-20261021t120743z-ftr-003-build-sty-008/build-9 · agf-studio-acceptance@94b3a9911837642e24a0bd43a50334a60b1ff4bd, agf-studio-front@7d1851acbfb5a9f3f382284329acf6362fb2a70e · build passed, unit passed, contract passed, accessibility passed, acceptance failed
- 2026-10-21 · sandbox-product-20261021t122645z-ftr-003-build-sty-008/build-8 · agf-studio-front@35186b8ecdf09d13511f63dce08b6eb83404fe67 · build passed, unit passed, contract passed, accessibility passed, acceptance passed
