---
id: sty-083
type: story
title: "Masquer les panneaux et retrouver le travail en cours"
status: done
template_version: 1
requirements: [req-079]
depends_on: [sty-075, sty-078]
role: builder
repositories: [agf-studio-front]
---

# sty-083 · Masquer les panneaux et retrouver le travail en cours

## Description

Permettre de masquer les panneaux de lecture et de conversation, de retrouver la conversation et son brouillon, et de continuer à chercher sans interrompre l’agent.

## Critères d'acceptation

- `req-079#ac2` — Retrouver la conversation et le brouillon.
- `req-079#ac3` — L'agent continue pendant le masquage.
- `req-079#ac4` — Utiliser l'espace libéré.
- `req-079#ac5` — Artefact supprimé pendant le masquage.
- `req-079#ac7` — Retrouver les commandes avec deux panneaux masqués.
- `req-079#ac8` — Rouvrir sans notification automatique.
- `req-079#ac9` — Rechercher pendant que seule la conversation est visible.

## À préserver

La mémoire reste limitée à l’espace ouvert ; aucun brouillon n’est promis après rechargement ou reconnexion. Une lecture devenue introuvable ne conserve pas un ancien corps comme contenu courant. Le changement de contexte reste explicite selon adr-021.

## Références

- sc-010 — panneau, contexte et brouillon
- sc-017 — masquage et commandes toujours accessibles
- sc-004 — lecture absente ou en erreur
- adr-021 — état de conversation, brouillon et flux conservés pendant le masquage
- interface conversations (`conversations.yaml`) — opération getConversation du contrat partiel de ftr-011
- interface conversation-stream (`conversation-stream.yaml`) — opération streamConversation du contrat partiel de ftr-011

## Décisions

- **d1** · 2026-10-29 · Cette story reçoit de sty-080 les critères entiers req-079#ac2, ac3, ac4, ac5, ac7, ac8 et ac9 : sept contrôles, sans copie de leur texte. Elle reste draft ; sty-080 compose ensuite les quatre accès avec les panneaux restaurés.
  - Raison : F3 de revue 30 : isoler les commandes de panneaux, la continuité de conversation et la recherche ; réutiliser l’état/flux de sty-078 et la lecture de sty-075.
  - Décidé par : analyste, correction auteur de mission 36
- **d2** · 2026-10-29 · Autocontrôle auteur : sept critères entiers de req-079, une tranche de gestion des panneaux côté front end, prérequis sty-075 et sty-078 existants et sans cycle. Aucun critère supprimé ou regroupé artificiellement. La story reste draft et sa revue indépendante est à faire.
  - Raison : Contrôle de couverture, de dimensionnement et des limites de conservation ; aucune preuve d’exécution ni acceptation PM.
  - Décidé par : analyste, autocontrôle auteur
- **d3** · 2026-10-29 · Verdict global : bon. Revue indépendante de mission 40 : structure, tranche et checklist correctes ; sept critères entiers de req-079, chacun observable, pour les commandes de panneaux et la conservation du travail. La lecture de sty-075 et le contexte/flux de sty-078 sont des prérequis explicites ; sty-080 garde ensuite la composition finale. Aucun critère local déplacé ou renuméroté.
  - Raison : [document] Les limites de mémoire, le brouillon, l'agent continuant pendant le masquage, la lecture devenue introuvable et les commandes accessibles sont conservés. Les références se résolvent ; aucune question ouverte, aucun cycle. Revue documentaire seulement, sans preuve runtime ni début d'implémentation.
  - Décidé par : reviewer
- **d4** · 2026-10-29 · Passage au statut ready confirmé : Le titre dit ce qui existe ou fonctionne une fois la story terminée, et la description tient en une phrase. ; Le champ `requirements` n'est pas vide, ou la description dit pourquoi la story ne concerne que la livraison (migration, drapeau, mise en place). ; Les critères d'acceptation sont cités sous la forme `req-<nnn>#acN` (ils se résolvent dans les requirements liés, aucun n'est copié) ou sont des vérifications propres à la story écrites en Gherkin français ; l'un des deux au moins existe. ; La story est une tranche qu'une seule session peut planifier et terminer, et chaque critère est vérifiable sans avoir écrit le code. ; Chaque hypothèse est tranchée avec l'utilisateur ou gardée comme une décision étiquetée `[hypothèse]`. ; La checklist est validée.
  - Raison : confirmé par reviewer
  - Décidé par : reviewer
- **d5** · 2026-10-29 · Mission53, revue indépendante du périmètre local : Verdict global : bon. Structure et contenu corrects ; checklist de préparation satisfaite, critères finis/vérifiables et tranche bornée.
  - Raison : Sept contrôles de masquage/restauration conservés40 ; runtimeId neuf invalide les anciennes conversations, sans confondre masquage et restart. Revue de spécification sous délégation, pas exécution des critères ni clôture.
  - Décidé par : reviewer
- **d6** · 2026-10-29 · Passage au statut ready confirmé : Le titre dit ce qui existe ou fonctionne une fois la story terminée, et la description tient en une phrase. ; Le champ `requirements` n'est pas vide, ou la description dit pourquoi la story ne concerne que la livraison (migration, drapeau, mise en place). ; Les critères d'acceptation sont cités sous la forme `req-<nnn>#acN` (ils se résolvent dans les requirements liés, aucun n'est copié) ou sont des vérifications propres à la story écrites en Gherkin français ; l'un des deux au moins existe. ; La story est une tranche qu'une seule session peut planifier et terminer, et chaque critère est vérifiable sans avoir écrit le code. ; Chaque hypothèse est tranchée avec l'utilisateur ou gardée comme une décision étiquetée `[hypothèse]`. ; La checklist est validée.
  - Raison : confirmé par reviewer
  - Décidé par : reviewer
- **d7** · 2026-11-01 · Preuves réunies, passage done différé : req-079#ac3, ac5, ac7 (libellés « Afficher la lecture » et « Ouvrir la conversation »), ac8 (événement reçu panneau masqué : lanceur présent, pas d'ouverture ni de notification) et ac9 (recherche avec la seule conversation visible, contexte conservé) sont prouvés par specs (front main 30fa759, rapports 20r et 21f) ; ac4 (largeurs libérées 760/399 → 1120 et 1159 px), ac7 (deux panneaux masqués, commandes atteignables au clavier), ac8 (lanceur fixe en bas à droite, sans badge) et ac9 sont observés dans un navigateur (rapport 22). Défaut trouvé : la position du panneau de conversation n'est pas restaurée après masquage puis réouverture (saut en bas), correction en cours (brief 23f) ; la position d'un vrai transcript n'a pu être testée sans jeton Copilot. Reste aussi la rédaction de req-079#ac7 (la zone centrale dit « Le panneau est masqué. Vos onglets sont conservés. » sans nommer les deux actions).
  - Raison : [observé] rapports 20r, 21f, 22 ; sous le mandat du product owner pour les lignes de gate des stories.
  - Décidé par : coordinateur (sous mandat du product owner)
- **d8** · 2026-11-01 · Défaut D1 levé (req-079#ac2) : la position du panneau de conversation est désormais restaurée après masquage puis réouverture. Cause : l'élément qui défile est la section du panneau (les événements de défilement ne remontent pas, seule la liste des messages était mémorisée) et la prise de focus de la zone de saisie à la réouverture faisait défiler en bas. Correction fusionnée sur main du front (aa23277) : mémorisation du panneau sous sa propre clé, focus sans défilement avant la restauration, ancrage de défilement désactivé ; spec rouge avant la correction, verte après (395 specs). Vérifié dans un navigateur sur l'aperçu local (rapport 11r5) : positions 0, 60, 100 et 120 restaurées exactement après masquage/réouverture et après masquage/affichage de la lecture ; la lecture garde aussi sa position. Reste non testé : un transcript réel avec des messages, faute de jeton Copilot dans l'aperçu.
  - Raison : [observé] rapports 23f et 11r5 ; sous le mandat du product owner pour les lignes de gate des stories.
  - Décidé par : coordinateur (sous mandat du product owner)
- **d9** · 2026-11-01 · req-079#ac7 satisfait à la lettre : la zone centrale, panneau de lecture masqué, propose désormais « Afficher la lecture » et « Aller à la recherche » (ou choisir un artefact dans l'arbre), sans rien lancer (front main 39fa796, rapport 29f, spec tuant la mutation). Avec d7 (preuves specs et navigateur) et d8 (D1 corrigé), chaque critère est prouvé ; limite acceptée : la position d'un transcript réel avec messages n'a pas été observée dans l'aperçu local (un seul tour d'agent, transcript court), la position du panneau l'est.
  - Raison : [observé] rapports 20r, 21f, 22, 11r5, 29f ; sous le mandat du product owner pour les lignes de gate des stories.
  - Décidé par : coordinateur (sous mandat du product owner)
- **d10** · 2026-11-01 · Passage au statut done confirmé : Chaque critère cité et chaque vérification propre à la story a été vérifié, ou une exception acceptée est enregistrée dans une décision. ; La story n'est jamais remise au goût d'un template plus récent une fois `done`.
  - Raison : confirmé par coordinateur (sous mandat du product owner)
  - Décidé par : coordinateur (sous mandat du product owner)
