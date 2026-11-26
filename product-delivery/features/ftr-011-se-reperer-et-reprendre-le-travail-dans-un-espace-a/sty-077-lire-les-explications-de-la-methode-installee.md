---
id: sty-077
type: story
title: "Lire les explications de la méthode installée"
status: done
template_version: 1
requirements: [req-083]
depends_on: [sty-073, sty-084]
role: builder
repositories: [agf-studio-back, agf-studio-front]
---

# sty-077 · Lire les explications de la méthode installée

## Description

Permettre de comprendre les agents, les cycles et la personnalisation de la méthode réellement installée dans l'espace.

## Critères d'acceptation

- `req-083#ac1` — Comprendre le rôle d'un agent.
- `req-083#ac2` — Comprendre le cycle d'un artefact.
- `req-083#ac3` — Comprendre la personnalisation.
- `req-083#ac4` — Expliquer la méthode installée.

### c1 · Source indisponible

```gherkin
Étant donné une définition absente, illisible ou incohérente
Quand la rubrique est ouverte
Alors elle indique son indisponibilité et propose Réessayer sans contenu générique ni configuration brute
```

## À préserver

Les critères des requirements restent entiers. Cette story ne vaut ni acceptation de la feature ni preuve de ses autres tranches. Les décisions de navigation et de reprise déjà acceptées restent applicables.

## Références

- ftr-011 — découverte `local-spaces.yaml`, opération `listLocalSpaces` : utiliser le trigramme de la liaison exacte, jamais déduit du nom du vault.
- sc-017
- ftr-011 — contrat method-help.yaml

## Décisions

- **d1** · 2026-10-29 · Verdict global : bon pour la revue de spécification de mission 30. Structure correcte, tranche cohérente, critères cités ou vérifications propres décidables, références résolues et hypothèses couvertes par les choix explicites. La checklist documentaire passe ; statut draft conservé tant que la feature n'est pas acceptée.
  - Raison : [document] Cinq critères et vérifications ; explications Méthode et indisponibilité, sources installées vérifiées. Dépend de sty-073 ; aucune exécution de l'aide HTTP revendiquée. Aucune preuve d'exécution des critères ni autorisation de démarrage ne découle de ce verdict.
  - Décidé par : reviewer
- **d2** · 2026-10-29 · Passage au statut ready confirmé : Le titre dit ce qui existe ou fonctionne une fois la story terminée, et la description tient en une phrase. ; Le champ `requirements` n'est pas vide, ou la description dit pourquoi la story ne concerne que la livraison (migration, drapeau, mise en place). ; Les critères d'acceptation sont cités sous la forme `req-<nnn>#acN` (ils se résolvent dans les requirements liés, aucun n'est copié) ou sont des vérifications propres à la story écrites en Gherkin français ; l'un des deux au moins existe. ; La story est une tranche qu'une seule session peut planifier et terminer, et chaque critère est vérifiable sans avoir écrit le code. ; Chaque hypothèse est tranchée avec l'utilisateur ou gardée comme une décision étiquetée `[hypothèse]`. ; La checklist est validée.
  - Raison : confirmé par reviewer
  - Décidé par : reviewer
- **d3** · 2026-10-29 · Dépendance ajoutée à sty-084 : l’aide Méthode reçoit le trigramme par découverte locale de la liaison exacte, sans déduction du nom du vault. Les cinq critères et la revue historique restent inchangés ; retour draft mécanique après amendement de la feature.
  - Raison : L'interface method-help utilise l’espace ; le catalogue existant utilise un nom de vault distinct.
  - Décidé par : analyste, auteur mission 44
- **d4** · 2026-10-29 · Mission53, revue indépendante du périmètre local : Verdict global : bon. Structure et contenu corrects ; checklist de préparation satisfaite, critères finis/vérifiables et tranche bornée.
  - Raison : Cinq contrôles Méthode inchangés ; liaison explicite via084, preuve installée réutilisée40. Revue de spécification sous délégation, pas exécution des critères ni clôture.
  - Décidé par : reviewer
- **d5** · 2026-10-29 · Passage au statut ready confirmé : Le titre dit ce qui existe ou fonctionne une fois la story terminée, et la description tient en une phrase. ; Le champ `requirements` n'est pas vide, ou la description dit pourquoi la story ne concerne que la livraison (migration, drapeau, mise en place). ; Les critères d'acceptation sont cités sous la forme `req-<nnn>#acN` (ils se résolvent dans les requirements liés, aucun n'est copié) ou sont des vérifications propres à la story écrites en Gherkin français ; l'un des deux au moins existe. ; La story est une tranche qu'une seule session peut planifier et terminer, et chaque critère est vérifiable sans avoir écrit le code. ; Chaque hypothèse est tranchée avec l'utilisateur ou gardée comme une décision étiquetée `[hypothèse]`. ; La checklist est validée.
  - Raison : confirmé par reviewer
  - Décidé par : reviewer
- **d6** · 2026-11-01 · Passage en cours : les trois pages Méthode (Équipe des agents, Artefacts et cycles de vie, Personnalisation) remplacent l'entrée « Aide méthode à venir » et sont fusionnées sur main du front (1c5d761) après revue indépendante « mergeable » (rapport 03i) ; la route back GET /api/v1/spaces/{trigramme}/method-help/{topic} (projection du catalogue des agents, des types résolus et de l'aide installée, instantanés par empreinte des sources, 503 explicites, limite 1 Mio) est construite avec ses 13 tests et en revue indépendante (rapport 03k) avant fusion. Reste avant done : la fusion du back, la vérification front contre le vrai back, et les compléments de specs relevés par 03i (ambiguïté de liaison, contrôle du topic et des champs).
  - Raison : [observé] suites vertes : front 347 specs sur la branche, back 586 tests sur la branche ; sous le mandat du product owner pour les lignes de gate des stories.
  - Décidé par : coordinateur (sous mandat du product owner)
- **d7** · 2026-11-01 · Preuves réunies pour done, passage différé : les deux moitiés sont fusionnées et poussées (front 1c5d761 puis specs 839b431 ; back ba2a263 puis suites d1a3d59), revues indépendantes « mergeable » (03i, 03k, 03m/03n), et la route a répondu 200 depuis le vrai back dans l'aperçu local (rapport 11, round 2 : agents, puis lifecycles et customization au round 3). req-083#ac1–ac4 et c1 sont couverts par des specs et des tests exécutés des deux côtés. La porte done est refusée par le script tant que sty-073 (ftr-012), dont cette story dépend, n'est pas done ; reste aussi le contrôle visuel des trois pages dans un navigateur.
  - Raison : [observé] agf-method transition set sty-077 done --check-only : depends-on sty-073 in-progress ; sous le mandat du product owner pour les lignes de gate des stories.
  - Décidé par : coordinateur (sous mandat du product owner)
- **d8** · 2026-11-01 · Contrôle visuel fait dans un navigateur sur l'aperçu local (rapport 24, back 8603b72 / front aa23277) : Équipe des agents (six agents installés avec icône, titre, nom et description ; étiquette « superviseur » sur le seul superviseur), Artefacts et cycles de vie (une section par type, table de / vers / conditions, statuts tels que la méthode les écrit), Personnalisation (Markdown de l'aide installée rendu, aucun script), ligne « Méthode 0.11.0 » et phrase sur la méthode installée dans l'espace, aucun contrôle d'édition, chemin « indisponible » + Réessayer reproduit, trois liens atteignables au clavier. Point à confirmer : les titres de page ne sont pas des arrêts de tabulation. Il ne reste que la chaîne depends_on (sty-073) avant done.
  - Raison : [observé] rapport 24 ; sous le mandat du product owner pour les lignes de gate des stories.
  - Décidé par : coordinateur (sous mandat du product owner)
- **d9** · 2026-11-01 · Passage au statut done confirmé : Chaque critère cité et chaque vérification propre à la story a été vérifié, ou une exception acceptée est enregistrée dans une décision. ; La story n'est jamais remise au goût d'un template plus récent une fois `done`.
  - Raison : confirmé par coordinateur (sous mandat du product owner)
  - Décidé par : coordinateur (sous mandat du product owner)
