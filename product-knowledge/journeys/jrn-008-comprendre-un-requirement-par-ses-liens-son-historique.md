---
id: jrn-008
type: journey
title: "Comprendre un requirement par ses liens, son historique et ses décisions"
status: draft
template_version: 4
capabilities: [cap-consultation, cap-navigation, cap-historique]
---

# jrn-008 · Comprendre un requirement par ses liens, son historique et ses décisions

## Protagoniste et contexte

Un business analyst reprend un requirement qu'il n'a pas écrit et veut savoir pourquoi il dit ce qu'il dit : d'où il vient, ce qui en dépend, qui l'a modifié et quand, et quelles décisions l'ont façonné `[hypothèse]`.
Le produit doit lui permettre de « regarder la différence et voir l'historique d'un artefact au fil du temps », de « voir tous les artefacts reliés » et de lire les décisions `[déclaré]` (cadrage d'agf-studio, 2026-10-20, `src-001`, transcription et décision 3).
Il a déjà ouvert le vault de son produit et sait où est le requirement `[hypothèse]`.

## Objectif

Partir de la page du requirement et arriver à une explication : ses liens dans les deux sens, la suite de ses modifications avec leur auteur et leur date, le changement de texte entre deux versions, et, dans le journal des décisions, les entrées qui le concernent.
La journey réussit quand le business analyst peut dire pourquoi le requirement a sa forme actuelle sans ouvrir git ni un fichier markdown ; le journal liste toutes les entrées du vault, et il retrouve celles du requirement par l'artefact d'origine de chaque entrée, ce qui lui demande de parcourir la liste (`jrn-008#q1`).

## Étapes

| Étape | Action de l'utilisateur | Résultat visible | Requirements | Origine |
|---|---|---|---|---|
| s1 | Choisit le requirement dans la liste des artefacts du vault ouvert | La page du requirement s'affiche avec son titre et son type | req-016#ac1 | [document] req-016 |
| s2 | Lit le corps du requirement | L'énoncé et les critères d'acceptation sont rendus, avec le chemin du fichier source | req-018, req-019 | [document] req-018, req-019 |
| s3 | Lit les liens sortants | Les features, les opportunities et les autres artefacts que le requirement cite sont listés, chacun avec son ID, son titre et son statut | req-020#ac1 | [document] req-020 |
| s4 | Lit les liens entrants | Les artefacts qui citent le requirement sont listés, chacun avec son ID, son titre et son statut | req-021#ac1 | [document] req-021 |
| s5 | Ouvre l'historique du requirement | La liste des modifications s'affiche, de la plus récente à la plus ancienne, avec la date et l'auteur de chacune | req-024#ac1 | [document] req-024 |
| s6 | Choisit deux versions dans l'historique | Le diff en ligne s'affiche : les passages retirés et ajoutés se voient dans le texte, sans syntaxe technique | req-025#ac1, req-025#ac2 | [document] req-025 |
| **s7** | **Passe de l'historique au journal des décisions** | **Les décisions et les questions du vault s'affichent, du plus récent au plus ancien, chacune avec l'artefact dont elle vient, sa date, son texte, le rôle qui l'a écrite, son état ou sa raison, et la décision qu'elle remplace** | **req-026#ac1, req-026#ac2, req-026#ac3, req-026#ac5** | [document] req-026 |

## Moment clé

C'est s7 : le business analyst quitte l'historique du requirement (un écran) pour le journal des décisions (un autre écran), où il retrouve, parmi toutes les entrées du vault, celles dont l'artefact d'origine est le requirement.
Il lit alors ce qui a été décidé, quand, par quel rôle, et ce que cette décision remplace ; c'est ce que l'historique des modifications seul ne lui apprend pas, mais il doit parcourir la liste tant que le journal n'a pas de filtre.

## Variantes et échecs

- **s3 · Un lien pointe vers un ID absent** : l'ID apparaît marqué comme introuvable à côté des liens qui se résolvent ; le business analyst note l'ID à faire corriger par le responsable de l'artefact. Requirements : req-020#ac3.
- **s4 · Aucun artefact ne cite le requirement** : la page dit qu'aucun artefact ne pointe vers lui ; le business analyst passe à s5. Requirements : req-021#ac3.
- **s5 · Le requirement n'a aucune modification enregistrée** : le système dit qu'aucune modification n'est enregistrée pour cet artefact ; la lecture de s6 est impossible et le business analyst passe au journal des décisions (s7). Requirements : req-024#ac3.
- **s6 · Les deux versions ont le même contenu** : le système dit qu'il n'y a aucune différence ; le business analyst choisit deux autres versions. Requirements : req-025#ac3.
- **s7 · Le vault n'a aucune entrée d'historique** : le système dit que le journal est vide ; la journey se termine sans explication des décisions. Requirements : req-026#ac4.

## Questions ouvertes

- **q1** · 2026-10-20 · open · Le journal des décisions peut-il se limiter aux entrées d'un seul artefact ? req-026 liste toutes les entrées de product-delivery/history/ du vault, alors que cette journey cherche les décisions du requirement lu à l'étape s7 ; sans filtre ni lien depuis la page de l'artefact, il les cherche dans toute la liste [hypothèse].
  - Posée par : exécution headless
  - Responsable : business analyst
  - Bloquante : non
