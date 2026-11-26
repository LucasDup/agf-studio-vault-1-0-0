---
id: sty-080
type: story
title: "Retrouver les quatre accès dans les onglets restaurés"
status: done
template_version: 1
requirements: [req-078, req-079]
depends_on: [sty-074, sty-075, sty-076, sty-079, sty-083]
role: builder
repositories: [agf-studio-front]
---

# sty-080 · Retrouver les quatre accès dans les onglets restaurés

## Description

Composer les quatre accès dans les mêmes onglets, avec restauration de la lecture et priorité à la question ciblée, sur les panneaux et brouillons déjà conservés.

## Critères d'acceptation

- `req-078#ac1` — Même ouverture depuis quatre accès.
- `req-078#ac2` — Rouvrir le panneau central.
- `req-078#ac3` — Atteindre une question.
- `req-078#ac4` — Artefact devenu introuvable.
- `req-078#ac5` — Document vivant.
- `req-079#ac1` — Retrouver les onglets et leur lecture.
- `req-079#ac6` — Une section ciblée prime sur la position restaurée.

### c1 · Invitation puis guidage

```gherkin
Étant donné une invitation encore ouverte et un brouillon sur un autre contexte
Quand l’utilisateur ouvre la question puis choisit Travailler sur cet artefact
Alors la lecture précède toute interaction, le changement demande confirmation et le brouillon proposé reste à envoyer explicitement
```

## À préserver

Les critères des requirements restent entiers. Cette story ne vaut ni acceptation de la feature ni preuve de ses autres tranches. Les décisions de navigation et de reprise déjà acceptées restent applicables.

## Références

- sc-002
- sc-010
- sc-017
- adr-021
- ftr-011

## Décisions

- **d1** · 2026-10-29 · Verdict global : faible pour la porte ready de mission 30. Structure et traçabilité correctes ; checklist de taille non satisfaite : les 14 critères cités de req-078 et req-079, plus c1, font 15 critères, au-delà des 3 à 8 prévus. La couverture complète ne suffit pas à confirmer une seule tranche de travail. Aucun critère n'est retiré et la story reste draft.
  - Raison : [document] Revue indépendante avant promotion. Le propriétaire du découpage doit résoudre le dimensionnement en préservant tous les critères et la preuve de composition des quatre accès et panneaux, puis faire recontrôler la porte. L'acceptation PM de ftr-011 reste également absente ; aucun statut ni contenu auteur n'est corrigé pour fabriquer un résultat positif.
  - Décidé par : reviewer
- **d2** · 2026-10-29 · F3 de revue 30 : l’identité, le fichier canonique, c1 et le verdict indépendant d1 sont conservés. La story garde les cinq critères de req-078, req-079#ac1 et ac6, puis c1 : huit contrôles. Les sept autres critères entiers de req-079 sont livrés par sty-083, désormais prérequis. La preuve finale des quatre accès, de l’invitation puis du contexte et de la restauration reste ici.
  - Raison : Découpage par responsabilité : commandes et état des panneaux avant la composition des accès ; aucun critère supprimé, aucun done ou nouveau verdict indépendant.
  - Décidé par : analyste, correction auteur de mission 36
- **d3** · 2026-10-29 · Autocontrôle auteur du redécoupage : huit contrôles, références et prérequis résolus, composition des quatre accès conservée après sty-083. La tranche n’écrit que le front end et consomme les contrats existants ; aucun nouveau comportement backend ne lui est ajouté. Le verdict indépendant d1 est conservé et attend son recontrôle, la story reste draft.
  - Raison : F3 : borner la session de composition aux ouvertures d’onglets et à la restauration/section ciblée sur des panneaux déjà opérationnels ; ce contrôle auteur n’est pas la porte reviewer.
  - Décidé par : analyste, autocontrôle auteur
- **d4** · 2026-10-29 · Verdict global : bon. Recontrôle indépendant F3 de mission 40 : la checklist est satisfaite après découpage, avec cinq critères de req-078, req-079#ac1/ac6 et c1, soit huit contrôles. La tranche front end compose les quatre accès sur les panneaux déjà livrés par sty-083 ; dépendance ajoutée, c1 et identité canonique inchangés. Le constat de taille de d1 est résolu, son texte historique reste conservé.
  - Raison : [document] Le résultat final conserve ouverture unique, restauration et priorité à la question, invitation puis contexte explicite sans envoi automatique. Références et prérequis résolus, aucun cycle ni critère perdu. Revue de préparation au build seulement ; aucun critère exécuté ou done revendiqué.
  - Décidé par : reviewer
- **d5** · 2026-10-29 · Passage au statut ready confirmé : Le titre dit ce qui existe ou fonctionne une fois la story terminée, et la description tient en une phrase. ; Le champ `requirements` n'est pas vide, ou la description dit pourquoi la story ne concerne que la livraison (migration, drapeau, mise en place). ; Les critères d'acceptation sont cités sous la forme `req-<nnn>#acN` (ils se résolvent dans les requirements liés, aucun n'est copié) ou sont des vérifications propres à la story écrites en Gherkin français ; l'un des deux au moins existe. ; La story est une tranche qu'une seule session peut planifier et terminer, et chaque critère est vérifiable sans avoir écrit le code. ; Chaque hypothèse est tranchée avec l'utilisateur ou gardée comme une décision étiquetée `[hypothèse]`. ; La checklist est validée.
  - Raison : confirmé par reviewer
  - Décidé par : reviewer
- **d6** · 2026-10-29 · Mission53, revue indépendante du périmètre local : Verdict global : bon. Structure et contenu corrects ; checklist de préparation satisfaite, critères finis/vérifiables et tranche bornée.
  - Raison : Huit contrôles de quatre accès/restauration conservés de40 ; aucune livraison navigation/homepage prétendue. Revue de spécification sous délégation, pas exécution des critères ni clôture.
  - Décidé par : reviewer
- **d7** · 2026-10-29 · Passage au statut ready confirmé : Le titre dit ce qui existe ou fonctionne une fois la story terminée, et la description tient en une phrase. ; Le champ `requirements` n'est pas vide, ou la description dit pourquoi la story ne concerne que la livraison (migration, drapeau, mise en place). ; Les critères d'acceptation sont cités sous la forme `req-<nnn>#acN` (ils se résolvent dans les requirements liés, aucun n'est copié) ou sont des vérifications propres à la story écrites en Gherkin français ; l'un des deux au moins existe. ; La story est une tranche qu'une seule session peut planifier et terminer, et chaque critère est vérifiable sans avoir écrit le code. ; Chaque hypothèse est tranchée avec l'utilisateur ou gardée comme une décision étiquetée `[hypothèse]`. ; La checklist est validée.
  - Raison : confirmé par reviewer
  - Décidé par : reviewer
- **d8** · 2026-11-01 · Preuves réunies, passage done différé : req-078#ac2, ac4, ac5 et req-079#ac1, ac6 sont prouvés par specs (front main 30fa759 : clic dans l'arbre panneau masqué, PRD par deux accès en un seul onglet, cible q1 qui prime sur la position restaurée) et observés dans un navigateur sur l'aperçu local (rapport 22) ; req-078#ac3 et c1 sont prouvés par la spec enchaînée invitation → onglet à q1 → « Travailler sur cet artefact » → confirmation → brouillon restauré sans envoi (rapport 21f). Reste : req-078#ac1 dont la rédaction (« un seul onglet de cet artefact ») contredit le choix du code d'un onglet distinct « · conversation » pour un lien de conversation (clé conversationId::key, version du worktree), à trancher par le product owner ; la carte d'invitation non exerçable dans l'aperçu (résumé 503 sans orchestrateur) ; et la chaîne depends_on (sty-074, sty-075, sty-079, sty-083).
  - Raison : [observé] rapports 20r, 21f, 22 ; sous le mandat du product owner pour les lignes de gate des stories.
  - Décidé par : coordinateur (sous mandat du product owner)
- **d9** · 2026-11-01 · Chemin d'invitation exercé dans un navigateur sur l'aperçu local (rapport 24, round 2, après ré-épinglage de l'aperçu sur la méthode 0.11.0 : la lecture du résumé répond 200 et l'accueil montre les cartes d'invitation) : « Ouvrir la question » ouvre l'onglet de l'artefact sur la carte de la question (sty-055#q2) ; dans la conversation, « Travailler sur cet artefact » demande confirmation quand un brouillon existe (« Conserver et changer / Annuler »), puis change le sujet avec le seul appel PUT …/context, sans message envoyé (c1). Sans brouillon, le changement est immédiat (choix du code). Observation à reproduire : le sujet de départ d'une conversation créée depuis l'onglet sty-055 était PRD. Les autres blocages (req-078#ac1 et la chaîne depends_on) restent ceux de d8.
  - Raison : [observé] rapport 24 round 2 ; sous le mandat du product owner pour les lignes de gate des stories.
  - Décidé par : coordinateur (sous mandat du product owner)
- **d10** · 2026-11-01 · Passage à done levé. [observé] Le blocage de sty-080#d8 (req-078#ac1 « un seul onglet de cet artefact » contre l'onglet « · conversation ») est levé : req-078#ac1 est amendé par req-078#d2 (le product owner a choisi l'option A le 2026-11-01), et le livré le prouve déjà : conversation-path.spec.ts (onglet clé conversationId::key libellé « · conversation », lien rouvert sans doublon) et les specs d'ouverture par l'arbre, la recherche et l'invitation (front main a6492d2, 426 specs). Les preuves de sty-080#d8 et #d9 (aperçu navigateur du chemin d'invitation, req-078#ac2, ac4, ac5, req-079#ac1, ac6) restent valables. Exception acceptée : l'aperçu navigateur du lien de conversation avec un vrai agent n'a pas été rejoué [déclaré].
  - Raison : Enregistre les preuves et l'exception demandées pour confirmer le passage à done.
  - Décidé par : analyst
- **d11** · 2026-11-01 · Passage au statut done confirmé : Chaque critère cité et chaque vérification propre à la story a été vérifié, ou une exception acceptée est enregistrée dans une décision. ; La story n'est jamais remise au goût d'un template plus récent une fois `done`.
  - Raison : confirmé par analyst (mandat du product owner, après amendement de req-078#ac1)
  - Décidé par : analyst (mandat du product owner, après amendement de req-078#ac1)
