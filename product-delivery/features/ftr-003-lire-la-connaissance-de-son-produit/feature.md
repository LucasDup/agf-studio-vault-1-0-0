---
id: ftr-003
type: feature
title: Lire la connaissance de son produit
status: in-progress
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
- **d6** · 2026-10-21 · The breakdown workflow has cut the feature's stories.
  - Raison : Revue de conception : ftr-003#d4 consigne le découpage en 16 stories ; la couverture de transition.py passe.
  - Décidé par : reviewer
- **d7** · 2026-10-21 · Each breaking change has a decision saying why a compatible change was not possible, with the architect's analysis of the impact on the consumers.
  - Raison : Revue de conception : les sept lignes des Évolutions de contrat sont compatibles, aucune évolution cassante n'appelle de décision.
  - Décidé par : reviewer
- **d8** · 2026-10-21 · La feature reste entière avec ses 16 tickets : les sept stories de contrat sont des copies de YAML comptées à part du plafond de 8 ; pas de scission.
  - Raison : Scinder ajouterait une feature sans valeur propre.
  - Décidé par : coordinateur (délégation du product owner, 2026-10-21)
- **d9** · 2026-10-21 · L'architecture est alignée sur agf-method/config.toml : les repositories du produit sont agf-studio-back et agf-studio-front ; la section Repositories de ARCHITECTURE.md est à corriger par l'architecte à la prochaine conception.
  - Raison : La configuration est la source que le découpage lit ; l'architecture a pris du retard sur le pivot.
  - Décidé par : coordinateur (délégation du product owner, 2026-10-21)
_4 décisions remplacées, voir l'historique._

- **d11** · 2026-10-21 · Each contract change in « Évolutions de contrat » is confirmed by the developer, the UX designer, the PM and the architect, and each confirmation is recorded in the decisions.
  - Raison : Revue de conception (ftr-003#d10), angles Developer, UX Designer, Product Manager et Architect : les sept contrats compatibles revus par l architecte portent les réponses et les erreurs que les requirements et les stories attendent ; restent des citations d ADR remplacées, de gravité faible.
  - Décidé par : reviewer
- **d13** · 2026-10-21 · Passage au statut ready confirmé : Le skill breakdown a découpé les stories de la feature. ; Chaque évolution de contrat de « Évolutions de contrat » est confirmée par le développeur, le UX designer, le PM et l'architecte, et chaque confirmation est enregistrée dans les décisions. ; Chaque changement cassant a une décision qui dit pourquoi un changement compatible n'était pas possible, avec l'analyse de l'architecte sur l'impact pour les consommateurs. ; Chaque décision enregistrée depuis que la feature est `validated`, y compris les changements de périmètre du découpage, est relue dans le verdict d'acceptation.
  - Raison : confirmé par coordinateur (délégation du product owner, 2026-10-21)
  - Décidé par : coordinateur (délégation du product owner, 2026-10-21)
- **d14** · 2026-10-21 · Deux stories de mise en place sont ajoutées en tête de ftr-003, parce que agf-studio-back et agf-studio-front sont vides et que l'étape d'acceptation de la CI construit toute la pile : une story « squelette du back end » (application Spring Boot démarrable avec le profil local sans service externe, qui sert contracts/openapi.yaml sur /v3/api-docs, ci/build, ci/unit et ci/contract verts sans repli) et une story « squelette du front end » (projet Angular avec package.json et angular.json, une page vide, ci/build, ci/unit et ci/accessibility verts). sty-001 dépend de la story du back ; toute story qui touche agf-studio-front dépend de la story du front. Le périmètre fonctionnel ne change pas.
  - Raison : sty-001 est bloquée : l'étape d'acceptation échoue sur agf-studio-front, sans package.json, qu'aucune story ne met en place (sty-001#q1) ; le découpage permet les stories de mise en place (agf-breakdown, rôle et repositories d'une story).
  - Décidé par : coordinateur (délégation du product owner, 2026-10-21)
- **d15** · 2026-10-21 · Les deux stories de mise en place sty-031 et sty-032 sont comptées à part du plafond de 8, comme les sept copies de contrat : ftr-003 garde 18 tickets, dont 9 comptés, et reste entière.
  - Raison : Une story de mise en place ne porte pas de valeur fonctionnelle ; la scinder dans une autre feature ajouterait une feature sans valeur propre (même raison que ftr-003#d8).
  - Décidé par : coordinateur (délégation du product owner, 2026-10-21)
- **d16** · 2026-10-21 · Revue de la conception (revue critique, angles Developer, UX Designer, Product Manager et Architect) de ftr-003 après l'ajout des stories de mise en place sty-031 et sty-032 (ftr-003#d14, ftr-003#d15) : verdict passable. Developer correcte, UX Designer correcte, Product Manager correcte, Architect correcte. Les deux stories tiennent : titre de résultat, description d'une phrase qui dit pourquoi elles ne servent que la livraison, 7 et 6 critères en Gherkin, références résolues, sty-031#q1 non bloquante ; sty-001 dépend de sty-031 et toutes les stories qui touchent agf-studio-front (sty-008 à sty-016) dépendent de sty-032, sans cycle ; la couverture des 10 requirements ne change pas. Un constat élevé reste de ftr-003#d10 : sty-013 et sty-014, déjà ready, citent adr-022, remplacée par adr-031. Constats moyens : sty-031#c7 lance l'image au profil local et attend la route de santé sur le port 8080, alors qu'adr-053 fait écouter le profil local sur 127.0.0.1 seulement, à préciser par l'architecte pour un conteneur ; sty-031#c1 fixe Spring Boot 3.5.3 (adr-032) alors qu'architecture#q32 demande s'il faut passer à Spring Boot 4 avant la première story ; restent de ftr-003#d10 les citations d'adr-036 et les deux critères de sty-001 à sty-007, et req-028 qui ne nomme pas ftr-003. Constats faibles : les Limites de sty-031 et sty-032 nomment des fichiers et non des comportements ; la portée de l'exception adr-032 nomme encore le repository bmad-ihm ; aucun critère ni requirement n'exige les en-têtes de sécurité des Conventions sur les réponses des squelettes ; restent de ftr-003#d10 les citations d'adr-033, l'[hypothèse] de sty-012, sty-007#c1 et le 400 d'artifact-diff pour deux versions égales. Aucune correction appliquée : les constats sont rendus à l'appelant. Lignes confirmées pour ready : les six lignes [review] de sty-031 et de sty-032.
  - Raison : Revue de conception de l'usine, exécution headless du skill review au rôle reviewer, 2026-10-21, après ftr-003#d15 ; transition.py stories ftr-003 ready --check-only ne relève aucun contrôle en échec pour sty-031 et sty-032.
  - Remplace : ftr-003#d10
  - Décidé par : reviewer
- **d17** · 2026-10-21 · Les tests d'acceptation de agf-studio-acceptance au commit courant sont acceptés pour sty-031 et sty-032 (couverture et dry run passés, lignes de revue confirmées par le reviewer) ; le constat du juge sur TC-sty-016-04 (deux pastilles de statut, req-025#ac4) est à corriger par le testeur avant la construction de sty-016, par un retour en conception de cette story.
  - Raison : Le troisième tour du juge a soulevé un constat nouveau sur un scénario inchangé et accepté aux tours précédents ; bloquer les squelettes pour l'oracle d'une story de fin de feature coûte plus qu'un retour en conception ciblé.
  - Décidé par : coordinateur (délégation du product owner, 2026-10-21)
- **d19** · 2026-10-21 · Acceptation de la feature pour le build, au retour en conception (feature in-progress, périmètre du build figé), avec les tests d'acceptation au nouveau commit : la lecture de l'espace tient toujours le résultat attendu de la tranche locale. Verdict global passable. Dimensions : valeur et résultat attendu correcte ; périmètre et hors périmètre solide (inchangés) ; terminé quand correcte (six contrôles, chacun cite son critère) ; couverture du découpage solide (18 tickets, couverture des 10 requirements inchangée) ; contrats correcte (sept évolutions compatibles, confirmées ftr-003#d11) ; décisions et questions depuis le verdict précédent correcte. Relu depuis ftr-003#d18 : aucune décision nouvelle ; la question ftr-003#q7 (constat du testeur transmis à devops). Constats : élevée · l'écran sc6 de l'expérience n'a pas de test ID pour le groupe de pastilles d'un changement de statut dans le diff ni pour chaque pastille (ftr-003#q7, experience#sc6, req-025#ac4) : le scénario de sty-016 sur req-025#ac4 ne peut pas localiser les pastilles, Correction : agf-ux ajoute les deux test IDs à sc6 en conception (noms suggérés artifact-history-diff-status-change et artifact-history-diff-status-pill), puis le builder les place dans sty-016 ; ftr-003#q7 passe au UX designer ; moyenne · req-028 ne nomme toujours pas ftr-003 dans features, Correction : agf-capability ajoute ftr-003 à req-028 ; moyenne · sty-013 et sty-014 citent adr-022, remplacée par adr-031, Correction : corriger la référence ; moyenne · le commit accepté n'est pas vérifiable depuis le vault (agf-studio-acceptance n'est pas cloné dans repositories/), Correction : le testeur confirme que TC-sty-016-04 (ftr-003#d17) est corrigé à ce commit ; faible · ftr-003#q1 (diff du frontmatter hors statut) reste ouverte, non bloquante ; faible · aucun KPI lié (recommandé). Tests d'acceptation acceptés : agf-studio-acceptance@fbffdbd1cac6332cd3cd79808996e1bef2447a88.
  - Raison : Revue d'acceptation du Product Manager, exécution headless au rôle product, 2026-10-21 : rien depuis ftr-003#d18 ne change la valeur, le périmètre ni les contrats ; le constat élevé est un manque de test ID dans l'expérience, qui se corrige par un retour en conception ciblé de sty-016 sans remettre en cause le résultat attendu.
  - Remplace : ftr-003#d18
  - Décidé par : product
  - Verdict : acceptée
  - Tests d'acceptation : agf-studio-acceptance@fbffdbd1cac6332cd3cd79808996e1bef2447a88

## Questions ouvertes

- **q1** · 2026-10-20 · open · Le diff en ligne de req-025 ne dit pas comment s'affiche un changement du frontmatter autre que le statut (une liste `features` qui gagne un ID, un `adrs` qui change, un titre renommé) : req-025#ac4 ne couvre que le statut, et req-017#ac1 interdit le YAML brut. Faut-il montrer ces changements en tags ajoutés et retirés, comme les pastilles de statut, ou les laisser hors du diff ?
  - Posée par : coordinateur
  - Responsable : business analyst
  - Bloquante : non
  - À revoir le : 2026-11-05
- **q7** · 2026-10-21 · open · l'étape devops est bloquée : Je n'ai rien changé. La demande n'en est pas une pour la pile de test : il manque deux test IDs dans l'expérience du vault, et ce n'est pas un fichier devops. Je n'ai pas non plus audité compose.yaml, ci/ ni stack/. | Dans l'écran sc6 de l'expérience, aucun test ID n'existe pour le groupe de pastilles d'un changement de statut dans le diff, ni pour chaque pastille. Un grep de `artifact-history-diff-status` ne trouve rien, ni dans /agf/work/vault ni dans agf-studio-acceptance. | À faire en conception : ajouter ces deux test IDs à sc6. Noms suggérés : `artifact-history-diff-status-change` pour le groupe et `artifact-history-diff-status-pill` pour chaque pastille. La conception décide des noms définitifs. | À faire ensuite par le builder : placer ces IDs dans l'application une fois la conception faite. | Aucun fichier de la pile (compose.yaml, ci/, stack/, stubs/contracts/) n'est en cause, et les scénarios du testeur n'ont pas été touchés. Le testeur doit signaler le test ID manquant, pas le contourner. ; constat du testeur : DEVOPS: ce n'est pas une demande de stack (compose, ci, stubs) : le test ID manque dans l'expérience du vault. Il faut ajouter à l'écran sc6 de l'expérience un test ID pour le groupe de pastilles d'un changement de statut dans le diff (par ex. artifact-history-diff-status-change) et un pour chaque pastille (par ex. artifact-history-diff-status-pill), puis que le builder place ces IDs dans l'application. La conception décide des noms.
  - Posée par : exécution headless
  - Responsable : devops
  - Bloquante : non
