---
id: opp-010
type: opportunity
title: "Exécuter les scénarios d'acceptation réglementaires en CI sur un vrai runner"
status: new
template_version: 2
capabilities:
  - cap-nfr
  - cap-audit
  - cap-validation
kpis: []
---

# opp-010 · Exécuter les scénarios d'acceptation réglementaires en CI sur un vrai runner

## Besoin

Le sponsor doit démontrer à la Direction des Risques et de la Conformité quatre Scénarios d'acceptation réglementaires, dont la vérification de l'Export forensique hors du système.
Les tests existent dans le dépôt, mais aucune chaîne CI n'existe pour les exécuter comme porte bloquante, et l'exécution sur un vrai runner, sans OpenSSL préinstallé, n'est pas établie.
Sans cette exécution, la démonstration repose sur des tests que personne n'a vus passer dans le pipeline qui doit les garder.

## Demandes

- **2026-09-10** · Revue de code (développement), BMAD-IHM · revue de code, Story 4.6 : « le pipeline CI n'existe pas dans ce dépôt » ; le test `isVerifiableByRealOpenssl` prouve la vérifiabilité en JUnit mais la porte bloquante NFR46 (exécution sur un agent CI sans OpenSSL préinstallé) « reste ouverte ». [document]
- **2026-09-10** · Revue de code (développement), BMAD-IHM · revue de code, Story 4.7 (confirmée par la seconde revue) : le test Playwright du deuxième Scénario d'acceptation réglementaire (journal exploitable après suppression du dépôt) n'a « aucune pipeline CI » où se brancher en porte bloquante ; « à reprendre lors de la mise en place du pipeline CI ». [document]
- **2026-10-14** · CTO (sponsor du produit), banque régulée · PRD de planification, section Success Criteria : « 4 acceptance criteria régulateurs v1 obligatoires, démontrables sur banc de test » ; la séparation des tâches doit être couverte « par un test E2E bloquant en CI ». [document]
