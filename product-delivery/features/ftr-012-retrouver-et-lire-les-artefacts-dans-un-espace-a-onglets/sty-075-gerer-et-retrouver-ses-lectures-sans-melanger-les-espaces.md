---
id: sty-075
type: story
title: Gérer et retrouver ses lectures sans mélanger les espaces
status: done
template_version: 1
requirements: [req-077, req-086, req-087]
depends_on: [sty-073, sty-074]
role: builder
repositories: [agf-studio-front]
---

# sty-075 · Gérer et retrouver ses lectures sans mélanger les espaces

## Description

Le membre ferme, retrouve et masque ses lectures sans perdre sa place ni mélanger les espaces, y compris pendant une recherche en attente.

## Critères d'acceptation

- `req-077#ac5` « Recherche avec le panneau central masqué »

- `req-086#ac5` « Fermer un onglet »
- `req-086#ac6` « Accéder aux onglets qui débordent »
- `req-087#ac1` « Masquer puis restaurer la lecture »
- `req-087#ac2` « Donner priorité à la cible explicite »
- `req-087#ac3` « Revalider la lecture restaurée »
- `req-087#ac4` « Isoler les espaces »
- `req-087#ac5` « Faire prévaloir la dernière lecture demandée »
- `req-087#ac6` « Préserver la navigation après une lecture devenue obsolète »

1. **Conserver les accès dans la nouvelle coque** (`sty-075#c1`)
   **Étant donné** l'aperçu, ses comptes et son filtre par statut dans la nouvelle navigation
   **Quand** le membre filtre un statut puis ouvre une ligne et son historique
   **Alors** la liste filtrée conserve titre, type, statut et chemin et la lecture puis l'historique restent accessibles
   **Et** l'aperçu, les repositories et le journal restent joignables depuis la navigation commune.

Vérifier : tests front de fermeture active/inactive/dernière, menu débordant au clavier, focus et positions de deux onglets ; réponses retardées de A après passage à B et suppression pendant masquage. Démonstration intégrée avec deux vaults de test et le back end existant, puis régression des comptes, du filtre, de la lecture et de l'historique. Les tests front peuvent employer les doublures HTTP existantes ; la démonstration intégrée exige des services démarrés, elle n'est pas couverte par le seul test unitaire.

Pour ID04-F1, contrôler séparément l'ordre des réponses HTTP de deux restaurations du même artefact X dans le même espace : laisser R1 en attente, demander R2, puis terminer R2 avant R1. Croiser les trois résultats de R2 (succès avec version 2, absence, erreur réessayable) avec les deux résultats tardifs de R1 (succès avec version 1, erreur), soit six cas ; vérifier que le contenu et l'état restent ceux de R2. Terminer aussi R1 pendant que R2 attend encore : les deux résultats possibles de R1 ne doivent pas terminer l'attente de R2. Dans chaque cas, relever sélection, adresse, focus et position de lecture avant la réponse obsolète et vérifier leur conservation après celle-ci.

Avec une lecture de X en attente, exercer séparément la fermeture de X avec un voisin, la fermeture du dernier onglet vers l'aperçu, la sélection de Y et la fermeture puis réouverture de X. Pour chaque action, livrer ensuite un succès puis, dans un cas distinct, une erreur de l'ancienne lecture ; vérifier l'absence de réouverture ou de sélection imposée, de remplacement du panneau courant et de déplacement du focus ou de la lecture. Pour X rouvert, faire aboutir la nouvelle lecture avant l'ancienne et vérifier que son résultat reste affiché. Conserver le cas déjà prévu de réponse de l'espace A après ouverture de B. Ces contrôles portent sur les résultats visibles, sans imposer de mécanisme de gestion des lectures.

## À préserver

- Aucun stockage persistant ni conversation ajoutée. Le retour navigateur reste fonctionnel après fermeture d'un onglet.

## Références

- ftr-012 ; sc-002 ; sc-003 ; sc-004 ; sc-017 ; design#cp32.
- agf-studio-front:src/app/artifacts/vault-page.component.ts — comptes, filtre et accès existants.
- agf-studio-front:src/app/app.routes.ts — changement de vault et historique navigateur.

## Décisions

- **d1** · 2026-10-29 · Revue indépendante ID04 : la ligne « The checklist passes. » reste non confirmée. La couverture des lectures concurrentes dans le même espace doit être complétée avant un verdict qui confirmerait toutes les lignes de revue de la story.
  - Raison : [document] req-087#ac3 traite la suppression à la restauration et ac4 les réponses tardives de A après passage à B. Aucun critère ne choisit la réponse faisant foi quand R2 affiche une version récente du même artefact puis R1 réussit tardivement avec son ancienne version. Ajouter un critère dans req-087 et le citer ici ; vérifier l'ordre R2 puis R1, les erreurs tardives, la fermeture et le changement de cible sans modifier sélection, adresse, focus ou position. Constat moyen, spécification à compléter ; aucun test exécuté ni statut modifié.
  - Décidé par : reviewer
- **d2** · 2026-10-29 · [document] Correction proposée pour ID04-F1 : citations de req-087#ac5/ac6 et vérification des réponses inversées du même espace et de la même clé, des erreurs tardives et des changements de navigation pendant une lecture. Les critères, prérequis et vérifications antérieurs restent conservés.
  - Raison : Les deux critères ajoutés sont deux frontières du même comportement de restauration déjà porté par cette story ; ses dix critères ne justifient pas un changement de découpage pour cette correction ciblée. Vérifier les six combinaisons de résultat récent/ancien et les lectures obsolètes après fermeture/sélection ; aucun test exécuté ici. La décision indépendante d1 et les gates non confirmées sont préservées.
  - Décidé par : analyste, correction de spécification
- **d3** · 2026-10-29 · Verdict global : bon — relecture indépendante ID08 : ID04-F1 résolu ; critères, limites, prérequis, références et plan de vérification contrôlés ; la checklist passe avec l'exception de taille motivée ci-dessous.
  - Raison : [document] Neuf citations et un contrôle local sont conservés : dix critères, au-delà de la cible habituelle de huit. Exception ciblée retenue : ac5/ac6 ajoutent deux frontières de la même gestion des lectures, sans nouveau périmètre ni repository ; conserver la tranche évite de séparer sa sûreté de sa restauration. La matrice des réponses couvre succès, absence, erreur, attente et changements de navigation. Aucun test exécuté ni verdict PM.
  - Décidé par : reviewer
- **d4** · 2026-10-29 · Passage au statut ready confirmé pour les stories de ftr-012 : Le titre dit ce qui existe ou fonctionne une fois la story terminée, et la description tient en une phrase. ; Le champ `requirements` n'est pas vide, ou la description dit pourquoi la story ne concerne que la livraison (migration, drapeau, mise en place). ; Les critères d'acceptation sont cités sous la forme `req-<nnn>#acN` (ils se résolvent dans les requirements liés, aucun n'est copié) ou sont des vérifications propres à la story écrites en Gherkin français ; l'un des deux au moins existe. ; La story est une tranche qu'une seule session peut planifier et terminer, et chaque critère est vérifiable sans avoir écrit le code. ; Chaque hypothèse est tranchée avec l'utilisateur ou gardée comme une décision étiquetée `[hypothèse]`. ; La checklist est validée.
  - Raison : confirmé par reviewer
  - Décidé par : reviewer
- **d5** · 2026-11-01 · Preuves réunies pour done, passage différé : fermeture d'onglets (voisin de droite puis de gauche, dernier onglet vers l'aperçu), menu « Onglets ouverts » au clavier, masquage et restauration avec positions de lecture, retour sur une lecture fermée, matrices de réponses tardives R1/R2 (req-087#ac5, ac6) couverts par des specs Karma (front main 90bf5b7 ; rapports 16r et 17f) et, hors les matrices, observés dans un navigateur sur le vrai back end (rapport 18). Reste : la démonstration à deux espaces (req-087#ac4) impossible sur le lanceur local, qui n'a qu'un espace ; la matrice R1/R2 prouvée par specs seulement ; la rédaction de sty-075#c1 (« le journal … depuis la navigation commune ») à concilier avec req-076#ac5 ; et la chaîne depends_on (sty-073, sty-074).
  - Raison : [observé] rapports 16r, 17f et 18 ; sous le mandat du product owner pour les lignes de gate des stories.
  - Décidé par : coordinateur (sous mandat du product owner)
- **d6** · 2026-11-01 · Exceptions acceptées pour done : (a) la démonstration à deux espaces (req-087#ac4 et la vérification « deux vaults de test ») est impossible sur la tranche locale : le back n'accepte qu'une seule liaison d'espace exacte (LocalChat, choix de sty-084 et adr-025 ; rapport 28, tentative d'un second espace refusée au démarrage). Le changement d'espace et les matrices de réponses tardives R1/R2 (req-087#ac4–ac6) restent prouvés par specs Karma ; la démonstration intégrée à plusieurs espaces reviendra avec la plateforme partagée. (b) La rédaction de sty-075#c1 « le journal … depuis la navigation commune » est dépassée par experience#d26 (aucun journal global ; le journal s'ouvre depuis la lecture de l'artefact, req-076#ac5), ce que le code fait. Toutes les autres clauses sont prouvées (rapports 16r, 17f, 18, 22).
  - Raison : [observé] rapport 28 (LocalChat refuse deux liaisons) ; [document] experience#d26, req-076#ac5 ; sous le mandat du product owner pour les lignes de gate des stories.
  - Décidé par : coordinateur (sous mandat du product owner)
- **d7** · 2026-11-01 · Passage au statut done confirmé : Chaque critère cité et chaque vérification propre à la story a été vérifié, ou une exception acceptée est enregistrée dans une décision. ; La story n'est jamais remise au goût d'un template plus récent une fois `done`.
  - Raison : confirmé par coordinateur (sous mandat du product owner)
  - Décidé par : coordinateur (sous mandat du product owner)
