---
id: ftr-003
type: feature
title: Lire la connaissance de son produit
status: validated
template_version: 4
kpis: []
depends_on: []
---

# ftr-003 · Lire la connaissance de son produit

## Pourquoi

Les product owners et les business analysts relisent ce que les agents écrivent : sans une lecture confortable, ils retournent au markdown et au YAML `[déclaré]` (cadrage d'agf-studio, 2026-10-20 ; `prd#d12`).
Les requirements de la lecture sont déjà écrits (`cap-consultation`, `cap-navigation`, `cap-historique`) ; ils parlent encore d'un « vault ouvert », qui est désormais l'espace du trigramme. Cette feature est de la tranche locale (`prd#d32`) : l'espace est déclaré dans la configuration du poste, sans connexion (`req-028`).

## Résultat attendu

Un product owner retrouve un artefact de son espace et le lit avec son frontmatter en tags et en pastilles, son corps rendu, son fichier source et ses liens, sans markdown ni terminal.

## Périmètre

**Dans le périmètre**

- L'aperçu de l'espace par type et par statut, la liste des artefacts, la page d'un artefact (frontmatter, corps rendu assaini, fichier source) (`cap-consultation`).
- Les liens sortants et entrants d'un artefact (`cap-navigation`).
- L'historique d'un artefact avec la date et l'auteur de chaque modification, et le diff en ligne entre deux versions (`cap-historique`, `req-024`, `req-025`).

**Hors périmètre**

- Les graphes local et global et le journal des décisions : tranche partagée (`req-022`, `req-023`, `req-026`, `prd#d32`).
- La connexion : aucune dans la tranche locale (`prd#d32`).
- L'édition d'un artefact : elle passe par une conversation (feature de la discussion avec un agent).

**Contraintes**

- Le vault se lit par les scripts d'agf-method (`adr-018`) ; le corps est assaini avant affichage (`ck:7-securite#7-5-securite-frontend-typescript` · `43cd2ce`).
- Performance et accessibilité : `req-037`, `req-038`.

## Évolutions de contrat

| Contrat | Fichier | Nature |
|---|---|---|
| `vaults` | `vaults.yaml` | compatible |
| `artifact-list` | `artifact-list.yaml` | compatible |
| `artifact` | `artifact.yaml` | compatible |
| `artifact-links` | `artifact-links.yaml` | compatible |
| `artifact-history` | `artifact-history.yaml` | compatible |
| `artifact-diff` | `artifact-diff.yaml` | compatible |
| `vault-overview` | `vault-overview.yaml` | compatible |

Les fichiers de lecture reprennent ceux écrits pour l'ancienne feature de lecture, supprimée (`prd#d35`) ; `vault-overview` (`req-030`) et `artifact-diff` (`req-025`) sont écrits pour cette feature, sur la route que l'architecture leur donne (« Contrats »).

## Terminé quand

1. L'aperçu de l'espace montre le nombre d'artefacts par type et par statut (`req-030#ac1`).
2. La liste montre les artefacts classés par type puis par titre, avec leur statut et leur fichier source (`req-015#ac1`, `req-015#ac4`, `req-019#ac1`).
3. La page d'un artefact montre son frontmatter en tags et en pastille de statut, sans YAML (`req-017#ac1`).
4. Un script dans le corps d'un artefact ne s'exécute pas (`req-018#ac4`).
5. La page montre les liens sortants et entrants, un ID absent marqué introuvable (`req-020#ac1`, `req-020#ac3`, `req-021#ac1`).
6. L'historique d'un artefact liste ses modifications avec leur date et leur auteur, et le diff en ligne entre deux versions ne montre aucun signe de git (`req-024#ac1`, `req-025#ac2`).

## Hypothèses

- Les requirements de lecture valent pour un espace comme pour un vault : un espace a un seul vault (`prd#d25`) [hypothèse].

## Décisions

- **d1** · 2026-10-20 · La feature est de la tranche locale, sans dépendance à ftr-001 ; elle ajoute l'historique d'un artefact et le diff en ligne (req-024, req-025) et laisse les graphes et le journal des décisions à la tranche partagée ; ses contrats de lecture reprennent les fichiers écrits pour l'ancienne feature de lecture, supprimée (prd#d35).
  - Raison : Revue du MVP du 2026-10-20 et décisions du product owner d'agf-studio [déclaré] : prd#d32, prd#d33 ; l'historique avec son auteur est la gouvernance simplifiée du cadrage (décision 3).
  - Décidé par : product owner d'agf-studio
- **d2** · 2026-10-20 · Revue cas limites (lentille edge-case-hunter) de la feature et de req-025, req-030, les requirements de lecture restants (req-015 à req-021, req-024, req-028) ayant été revus le matin même pour l'ancienne feature de lecture : verdict passable ; un constat moyen (le diff d'un frontmatter autre que le statut n'est pas défini, ftr-003#q1), et quatre faibles sans correction : deux versions choisies dans le mauvais ordre se remettent dans l'ordre de l'historique avant l'appel du contrat artifact-diff ; un vault dont tous les artefacts sont hors des trois groupes (retired, dropped) montre des groupes à zéro et des comptes par type, ce que req-030#ac1 et le contrat vault-overview permettent ; un statut inconnu de la méthode compte par statut sans groupe, comme le dit req-030 ; le diff d'un document vivant long (ARCHITECTURE.md) relève du délai de req-037. La hypothèse « un espace a un seul vault » (prd#d25) couvre le mot « vault » encore employé par req-030.
  - Raison : Gate de la feature : la lentille edge-case-hunter doit avoir tourné avant validated ; revue faite par le coordinateur le 2026-10-20. La feature ne touche pas l'architecture : ses six contrats suivent les routes de lecture déjà décidées (adr-018, adr-019, adr-033, adr-035, adr-036) ; le contrat vault-overview, que la feature attendait, a été écrit sur la route de la section « Contrats ». Aucune question bloquante.
  - Décidé par : coordinateur
- **d3** · 2026-10-20 · Passage au statut validated confirmé : 3 à 6 contrôles « terminé quand » sont écrits, chacun observable sans ouvrir une story. ; Le périmètre a au moins une entrée sous « hors périmètre ». ; La checklist de la feature est validée. ; Chaque requirement qui nomme cette feature dans son champ `features` passe la checklist des requirements. ; La revue cas limites (`edge-case-hunter`) du skill review a été exécutée sur la feature et ses requirements et son verdict est enregistré dans les décisions ; l'architecte l'a aussi relue si elle touche l'architecture. ; Aucune question ouverte ne bloque le découpage en stories.
  - Raison : confirmé par coordinateur
  - Décidé par : coordinateur
- **d4** · 2026-10-21 · Découpage en 16 stories : sept stories de contrat en tête (sty-001 crée le fichier OpenAPI et porte vaults, sty-002 à sty-007 ajoutent une route chacune, toutes dans agf-studio-back), puis la tranche traçante sty-008 (liste des artefacts, back et front), l aperçu sty-009, la page sty-010, puis frontmatter sty-011 et corps sty-012 en parallèle, liens sortants sty-013 puis entrants sty-014, historique sty-015 puis diff sty-016. Aucune portée déplacée : les graphes, le journal et la connexion restent hors périmètre. Verdict du contrôle du découpage : couverture complète des critères des 10 requirements, chaque ticket dit comment il se vérifie, dépendances sans cycle.
  - Raison : Les repositories viennent de config.toml (agf-studio-back, agf-studio-front) [hypothèse], l architecture n en nomme qu un (ftr-003#q3). Au-delà de huit tickets : ftr-003#q2, pas de scission.
  - Décidé par : exécution headless
- **d5** · 2026-10-21 · Revue de la conception (revue critique, angles Developer, UX Designer, Product Manager et Architect) de la feature, de ses sept contrats et de ses 16 stories : verdict passable. Developer mince, UX Designer correcte, Product Manager correcte, Architect mince. Deux constats élevés : le contrat artifact-diff ne porte pas le changement de statut de req-025#ac4 (des segments de texte seulement, le front devrait lire le YAML, que adr-018 réserve au back end), et sty-013 cite adr-022, remplacée par adr-031 (une mention id#dN du corps n'est pas un lien). Cinq constats moyens : artifact-diff sans 400, sans schéma Problem ni 503 alors que sty-007#c1 demande la forme de l'erreur ; artifact et artifact-history sans réponse pour un script qui échoue ou dépasse le délai (req-028) ; les sept stories de contrat ont deux critères au lieu de 3 à 8, et sty-001#c1 demande une forme d'erreur que vaults.yaml n'a pas ; le fichier OpenAPI est dans bmad-ihm pour adr-036, dans agf-studio-back pour les stories (ftr-003#q3) ; req-028 sert vaults et les erreurs de trois contrats sans nommer ftr-003. Quatre constats faibles : adr-033 citée au lieu d'adr-043, la route vaults de l'architecture dit quels vaults ne s'ouvrent pas et le contrat non, sty-012 porte un [hypothèse] sans question, la première version de req-025#ac5 n'est pas écrite dans artifact-diff. Aucune correction appliquée : les constats sont rendus à l'appelant. Lignes confirmées pour ready : le découpage, l'absence d'évolution cassante ; non confirmées : la confirmation des contrats par les quatre rôles (constats sur artifact-diff) et la revue des décisions dans le verdict d'acceptation.
  - Raison : Revue de conception de l'usine, exécution headless du skill review au rôle reviewer, 2026-10-21 ; contrôle de cohérence sans erreur sur le dossier de la feature.
  - Décidé par : reviewer
- **d6** · 2026-10-21 · The breakdown workflow has cut the feature's stories.
  - Raison : Revue de conception : ftr-003#d4 consigne le découpage en 16 stories ; la couverture de transition.py passe.
  - Décidé par : reviewer
- **d7** · 2026-10-21 · Each breaking change has a decision saying why a compatible change was not possible, with the architect's analysis of the impact on the consumers.
  - Raison : Revue de conception : les sept lignes des Évolutions de contrat sont compatibles, aucune évolution cassante n'appelle de décision.
  - Décidé par : reviewer

## Questions ouvertes

- **q1** · 2026-10-20 · open · Le diff en ligne de req-025 ne dit pas comment s'affiche un changement du frontmatter autre que le statut (une liste `features` qui gagne un ID, un `adrs` qui change, un titre renommé) : req-025#ac4 ne couvre que le statut, et req-017#ac1 interdit le YAML brut. Faut-il montrer ces changements en tags ajoutés et retirés, comme les pastilles de statut, ou les laisser hors du diff ?
  - Posée par : coordinateur
  - Responsable : business analyst
  - Bloquante : non
  - À revoir le : 2026-11-05
- **q2** · 2026-10-21 · open · La feature se coupe en 16 tickets (7 stories de contrat, une par ligne des Évolutions de contrat, et 9 stories de lecture), au-delà de huit. Faut-il la scinder en deux features (par exemple la page d'un artefact d'un côté, l'historique de l'autre) ou garder une seule feature ? [hypothèse] : les 7 stories de contrat sont minces et la coupe reste lisible ; aucune scission n'est faite.
  - Posée par : exécution headless
  - Responsable : coordinateur
  - Bloquante : non
- **q3** · 2026-10-21 · open · L'architecture (section Repositories) nomme un seul repository, bmad-ihm, alors que config.toml déclare agf-studio-back et agf-studio-front. Les stories prennent les repositories déclarés : le back end pour les contrats et la lecture, le front pour les écrans [hypothèse]. L'architecture doit-elle être alignée sur la configuration ?
  - Posée par : exécution headless
  - Responsable : architecte
  - Bloquante : non
- **q4** · 2026-10-21 · open · l'étape devops est bloquée : aucune raison donnée
  - Posée par : exécution headless
  - Responsable : product
  - Bloquante : oui
