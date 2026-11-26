---
id: sty-053
type: story
title: "La session se ferme à la déconnexion, à l'arrêt du back end, après 8 heures ou à un jeton révoqué"
status: done
template_version: 1
requirements: [req-058]
depends_on: [sty-047, sty-051]
role: builder
repositories: [agf-studio-back, agf-studio-front]
---

# sty-053 · La session se ferme à la déconnexion, à l'arrêt du back end, après 8 heures ou à un jeton révoqué

## Description

Un membre connecté voit sa session se fermer et revient à l'écran de connexion dès que le jeton ne vaut plus, ou qu'il choisit de partir (`req-058`).

## Critères d'acceptation

- `req-058#ac5` « La déconnexion oublie le jeton »
- `req-058#ac6` « L'arrêt du back end oublie le jeton »
- `req-058#ac7` « Une session a une durée maximale »
- `req-058#ac8` « Un jeton révoqué pendant la session »
- `req-058#ac10` « Une nouvelle connexion remplace la précédente »
- `req-058#ac11` « Une session perdue ramène à la connexion »
- `req-058#ac13` « GitHub injoignable à une revérification »

## À préserver

- À ne pas modifier : la connexion par un jeton valide (sty-051) et les refus à la connexion (sty-052).
- À ne pas modifier : les routes de lecture ouvertes connexion éteinte, qui ne vérifient aucune session.

## Références

- adr-005 — la durée de session et la revérification du jeton
- contrat session (`session.yaml`) — suppression de la session, codes `session-required` et `session-expired`
- `sc-011`, `sc-011#st7`, `sc-011#st8`, `sc-011#st11`
- ftr-007, section Hypothèses, et adr-005 — le délai de revérification de 15 minutes et la durée maximale absolue de 8 heures ; une indisponibilité GitHub conserve la session et refuse seulement l'action.
- `agf-studio-back:src/test/java/fr/bpifrance/agfstudio/domain/login/LoginSessionsTest.java` — refus après fermeture, oubli au redémarrage du registre, durée absolue, révocation, remplacement dev-a par dev-b et indisponibilité GitHub (`req-058#ac5`, `req-058#ac6`, `req-058#ac7`, `req-058#ac8`, `req-058#ac10`, `req-058#ac13`).
- `agf-studio-back:src/test/java/fr/bpifrance/agfstudio/domain/login/LoginSessionLifecycleTest.java` — arrêt associé à la session, effacement des credentials et absence de faux succès lors d'un arrêt non prouvé.
- `agf-studio-back:src/test/java/fr/bpifrance/agfstudio/domain/login/LoginSessionRetirementRaceTest.java` — retrait atomique de session et exclusion des arrêts concurrents.
- `agf-studio-back:src/test/java/fr/bpifrance/agfstudio/infrastructure/login/LoginApplicationTest.java` — refus HTTP de l'ancienne session, migration des cookies et retry honnête (`req-058#ac5`, `req-058#ac11`).
- `agf-studio-back:src/test/java/fr/bpifrance/agfstudio/infrastructure/login/LoginRuntimeSessionConfigurationTest.java` — fermeture des sessions avant les dépendances du runtime (`req-058#ac6`).
- `agf-studio-back:src/test/java/fr/bpifrance/agfstudio/infrastructure/login/LoginSessionMaintenanceTest.java` — expiration autonome sans requête du navigateur (`req-058#ac7`).
- `agf-studio-front:src/app/session/login.component.spec.ts` — champ vide, messages de session expirée ou de GitHub indisponible et retrait du contenu (`req-058#ac5`, `req-058#ac7`, `req-058#ac8`, `req-058#ac11`, `req-058#ac13`).
- `agf-studio-front:src/app/session/session-state.spec.ts` — effacement des données et rejet des événements tardifs après perte de session, retry de déconnexion et maintien de session sur indisponibilité GitHub.
- `agf-studio-front:src/app/session/session.service.spec.ts` — changement de compte, réponse de session perdue et refus de l'action sans fermeture sur indisponibilité GitHub (`req-058#ac10`, `req-058#ac11`, `req-058#ac13`).
- sty-053#d4 — correspondance des sept critères avec les preuves, résultats exécutés, provenance et limites de la recette conservés dans l'historique.

## Décisions

- **d2** · 2026-11-01 · Verdict global : bon — Sept critères de fermeture/revérification sont couverts : durée absolue, remplacement du seul cookie reçu, panne GitHub conservant la session et refusant l'action ; référence d'hypothèse corrigée.
  - Raison : Revue indépendante de la préparation existante, checklist et références lues. Corrections bornées de cette séance explicitement déclarées dans ftr-007#d17 et acceptées par l'orchestrateur ; aucune preuve d'implémentation prétendue.
  - Remplace : sty-053#d1
  - Décidé par : reviewer
_2 décisions remplacées, voir l'historique._

- **d3** · 2026-11-01 · Passage au statut ready confirmé pour les stories de ftr-007 : Le titre dit ce qui existe ou fonctionne une fois la story terminée, et la description tient en une phrase. ; Le champ `requirements` n'est pas vide, ou la description dit pourquoi la story ne concerne que la livraison (migration, drapeau, mise en place). ; Les critères d'acceptation sont cités sous la forme `req-<nnn>#acN` (ils se résolvent dans les requirements liés, aucun n'est copié) ou sont des vérifications propres à la story écrites en Gherkin français ; l'un des deux au moins existe. ; La story est une tranche qu'une seule session peut planifier et terminer, et chaque critère est vérifiable sans avoir écrit le code. ; Chaque hypothèse est tranchée avec l'utilisateur ou gardée comme une décision étiquetée `[hypothèse]`. ; La checklist est validée.
  - Raison : confirmé par reviewer
  - Décidé par : reviewer
- **d6** · 2026-11-02 · [déclaré] Clôture de sty-053 autorisée après le verdict indépendant completion_reports_review : les sept critères exacts req-058#ac5, req-058#ac6, req-058#ac7, req-058#ac8, req-058#ac10, req-058#ac11 et req-058#ac13 disposent de preuves exécutées suffisantes ; aucune exception acceptée n’est nécessaire.
  - Raison : [document] La correspondance des critères avec les preuves, les résultats et les limites est conservée dans sty-053#d4. Backend main 8724ff302a2b47d218e4161d11eeba08e1504baf ; frontend intégré e7f9ccd0638cc5c1d3d29d0620f18c54018b94d7, sources conservées dans main 6197b68f0691b35fa6b7037e3ab17c578dc2ab57. [observé] Le candidat backend 426f854 n’est pas un ancêtre de main ; ses sources de production de session sont identiques octet pour octet. Les candidats frontend d685812 et e7f9ccd sont des ancêtres de 6197b68. Le redémarrage Spring/UI historique a réellement été exécuté mais ne fige pas ses SHA : aucun nouveau redémarrage sur main n’est revendiqué. Le changement dev-a vers dev-b est prouvé par composition des tests backend/frontend, et non par le navigateur à jeton identique. La perte de session ac11 est prouvée par composition des refus et du retrait de contenu, et non par un navigateur réel à deux onglets. GitHub HTTP et l’horloge sont contrôlés ; aucun appel fournisseur réel, aucune activation complète de production ni acceptation de toute ftr-007 n’est revendiqué. Le demandeur confirme les gates normales sur cette base sans affaiblir les critères. Aucun suivi vers req-058 active ni modification de sty-051, sty-052 ou du bilan ftr-007 n’est appliqué. Cette décision remplace sty-053#d5 uniquement pour préciser le terme de correspondance des critères et éviter une confusion avec le graphe global du glossaire.
  - Remplace : sty-053#d5
  - Décidé par : analyste, sur verdict du reviewer indépendant et autorisation du demandeur racine
- **d7** · 2026-11-02 · Passage au statut done confirmé : Chaque critère cité et chaque vérification propre à la story a été vérifié, ou une exception acceptée est enregistrée dans une décision. ; La story n'est jamais remise au goût d'un template plus récent une fois `done`.
  - Raison : confirmé par analyste, confirmation du demandeur racine après revue indépendante
  - Décidé par : analyste, confirmation du demandeur racine après revue indépendante
