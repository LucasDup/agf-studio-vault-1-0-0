---
id: sty-055
type: story
title: "Deux jetons GitLab valides sont enregistrés chiffrés, les autres sont refusés sans rien enregistrer"
status: done
template_version: 4
requirements: [req-043]
depends_on: [sty-049, sty-054, sty-089, sty-091]
role: builder
repositories: [agf-studio-back, agf-studio-front]
---

# sty-055 · Deux jetons GitLab valides sont enregistrés chiffrés, les autres sont refusés sans rien enregistrer

## Description

Un utilisateur de l'espace démo saisit le jeton du vault et le jeton du code dans l'écran d'administration, et lit pourquoi un jeton est refusé quand il l'est (`req-043`).

## Critères d'acceptation

- `req-043#ac1` « Deux jetons valides sont enregistrés sans être réaffichés »
- `req-043#ac2` « Un jeton du code avec droit d'écriture est refusé »
- `req-043#ac3` « Un jeton refusé par GitLab »
- `req-043#ac4` « Un jeton du vault sans droit d'écriture est refusé »
- `req-043#ac5` « Un jeton du vault qui n'ouvre pas le repository du vault est refusé »
- `req-043#ac6` « Le jeton du code se juge sur ses portées »
- `req-043#ac9` « Un jeton vide »

1. **Les jetons sont chiffrés au repos** (`sty-055#c1`)
   **Étant donné** deux jetons GitLab valides enregistrés pour l'espace démo
   **Quand** le stockage de l'espace est inspecté
   **Alors** aucun des deux jetons n'y figure en clair
   **Et** chaque jeton porte la version de la clé qui l'a chiffré

## Limites

- À ne pas modifier : l'espace démo s'ouvre sans jeton GitLab, et les jetons déjà enregistrés ne changent que par une saisie qui réussit.
- À ne pas modifier : la valeur d'un jeton n'est ni renvoyée par l'API ni journalisée.

## Références

- adr-019 — les jetons GitLab sont chiffrés au repos, avec la version de leur clé
- adr-024 — le jeton du code est en lecture seule (la version locale suit encore la règle remplacée telle qu'écrite : ARCHITECTURE.md, Écarts)
- contrat space-gitlab-tokens (`space-gitlab-tokens.yaml`) — saisie des jetons, codes 400, 422 et 503
- `sc-013`, `sc-013#st1`, `sc-013#st2`, `sc-013#st13`, `sc-013#st14`, `sc-013#st15`
- sty-089 — service des espaces et MongoDB livrés, avec mises à jour conditionnelles et préservation des champs non possédés.
- sty-091 — chiffrement partagé livré, contexte propre à chaque espace et à chaque usage ; les deux jetons se remplacent dans une seule écriture conditionnelle du service des espaces.
- ftr-010, sty-065 — tokens et trois polices déjà livrés dans le front.
- architecture#q29 — l'accord d'hébergement partagé reste distinct de la construction et des tests locaux isolés.

## Décisions

- **d2** · 2026-10-22 · Aucune story existante ne livre la dépendance MongoDB ni l'agrégat espace avant la saisie des jetons : sty-055 n'a donc aucune dépendance à ajouter, et sa dépendance reste à créer. Les stories de ftr-002 (spk-001, sty-017 à sty-030) sont des contrats, des comportements de conversation ou de journaux et aucune ne crée la connexion MongoDB ni le document espace ; celles de ftr-007 (sty-047 à sty-054) ne les créent pas non plus. L'architecture attend MongoDB de ftr-002 « dès sa première story » (ARCHITECTURE, tableau des écarts, ligne adr-018) sans qu'une story le porte. [observé]
  - Raison : Recherche dans les stories de ftr-002, ftr-005 et ftr-007 (tickets.py status, mentions de MongoDB, d'agrégat et de document espace) : seuls sty-030 (journaux copiés dans MongoDB, adr-018) et sty-031 de ftr-003 (service externe injoignable) le nomment, sans le livrer. adr-025 fait créer le document espace au démarrage avec ftr-004, dont aucune story ne le porte non plus. L'accord d'ABD (architecture#q29) reste ouvert et n'est pas tranché ici. Une story à créer est proposée au PM : un back end qui se connecte à MongoDB et porte l'agrégat espace avec le chiffrement des jetons (adr-018, adr-019).
  - Décidé par : business analyst
- **d3** · 2026-11-01 · La préparation demandée fournit désormais sty-089 dans ftr-007 pour la connexion MongoDB et l'agrégat espace ; sty-055 dépend explicitement de cette story.
  - Raison : L'orchestrateur a demandé de préparer les prérequis manquants. La story ne prétend pas livrer la fondation ni obtenir l'accord d'hébergement partagé ; adr-018 et adr-025 séparent cet accord du travail local.
  - Décidé par : exécution headless
- **d4** · 2026-11-01 · Verdict global : bon — Les anciens prérequis absents sont maintenant livrés par sty-089 et sty-091 ; validation des deux jetons avant mise à jour CAS unique, contexte espace/usage, aucune fuite et conservation des anciennes valeurs sur refus sont vérifiables. Accord d'hébergement partagé distinct des tests locaux.
  - Raison : Revue indépendante de la préparation existante, checklist et références lues. Corrections bornées de cette séance explicitement déclarées dans ftr-007#d17 et acceptées par l'orchestrateur ; aucune preuve d'implémentation prétendue.
  - Remplace : sty-055#d1
  - Décidé par : reviewer
_1 décision remplacée, voir l'historique._

- **d5** · 2026-11-01 · Passage au statut ready confirmé pour les stories de ftr-007 : Le titre dit ce qui existe ou fonctionne une fois la story terminée, et la description tient en une phrase. ; Le champ `requirements` n'est pas vide, ou la description dit pourquoi la story ne concerne que la livraison (migration, drapeau, mise en place). ; Les critères d'acceptation sont cités sous la forme `req-<nnn>#acN` (ils se résolvent dans les requirements liés, aucun n'est copié) ou sont des vérifications propres à la story écrites en Gherkin français ; l'un des deux au moins existe. ; La story est une tranche qu'une seule session peut planifier et terminer, et chaque critère est vérifiable sans avoir écrit le code. ; Chaque hypothèse est tranchée avec l'utilisateur ou gardée comme une décision étiquetée `[hypothèse]`. ; La checklist est validée.
  - Raison : confirmé par reviewer
  - Décidé par : reviewer
- **d6** · 2026-11-02 · [mesure] Verdict global : bon — Livraison vérifiée sur agf-studio-back@a56d828 et agf-studio-front@8baf696, intégrés localement. req-043#ac1/ac2/ac3/ac4/ac5/ac6/ac9 et sty-055#c1 sont prouvés : saisie masquée, deux valeurs chiffrées avec version de clé, aucune réaffichage ni fuite, refus atomiques selon les portées, l'expiration et le repository, et saisie vide refusée avant fournisseur. La revue indépendante gitlab_final_review des candidats 905eeda/e47a23e, avec correction CSS b2d95e5 acceptée par l'orchestrateur, est complétée par ma vérification du seul arbre intégré ; aucune seconde revue indépendante ni approbation humaine n'est prétendue.
  - Raison : Preuves conservées dans /tmp/agf-gitlab-integration : 16 groupes desktop avec Spring, MongoDB et GitLab contrôlé utilisant de vraies annonces Git, 1338 tests backend sans échec avec 3 ignorés d'environnement, 21 tests MongoDB credentials, 36 tests du journal durable, package et build réussis, 581 tests desktop à 800 px et 5 de disposition à 1400 px réussis. Le test supplémentaire du bouton de diff à 1400 px échoue également sur la référence fdbc8fd ; historique conservé, sans le déclarer réussi. L'ancien essai large de 1088 tests reste un échec documenté. Contrat public conservé : 52 routes, 72 schémas ; seuls disponibilité optionnelle et descriptions 404 GitLab évoluent. Fixtures contrôlées uniquement : aucun push externe, aucune permission de main protégé ni hébergement partagé prouvés. Périmètre bureau prd#d52. La story ne sera pas remodelée après done.
  - Décidé par : reviewer
- **d7** · 2026-11-02 · Passage au statut done confirmé : Chaque critère cité et chaque vérification propre à la story a été vérifié, ou une exception acceptée est enregistrée dans une décision. ; La story n'est jamais remise au goût d'un template plus récent une fois `done`.
  - Raison : confirmé par reviewer
  - Décidé par : reviewer

## Questions ouvertes
