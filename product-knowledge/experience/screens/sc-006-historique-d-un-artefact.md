---
id: sc-006
type: screen
title: "Historique d'un artefact"
status: draft
template_version: 2
journeys: [jrn-008]
prototype: null
---

# sc-006 · Historique d'un artefact

## Rôle

Lire les modifications avec leur date, leur auteur et leur résumé, et le diff en ligne entre deux versions ; la construction affiche le sujet du commit `[observé]` (agf-studio-front:src/app/artifacts/artifact-history.component.html), qui reste `[hypothèse]` (`experience#q33`)

## Accès depuis

La vue Historique de la barre de sc-004, à côté de Contenu, Propriétés, Liens et Journal. L’adresse existante `/artifacts/:key/history` ouvre cette même vue dans l’onglet retenu ; elle ne crée plus une page de lecture distincte.

## États

| ID | État | Traitement |
|---|---|---|
| st1 | Aucune modification enregistrée | Message d'état « Aucune modification n'est enregistrée pour cet artefact. », avec un retour à l'artefact (`req-024#ac3`) |
| st2 | Deux versions identiques | La phrase « Aucune différence entre ces deux versions. » (`req-025#ac3`) |
| st3 | Historique illisible | Message d'état sans modification ni diff ; la méthode n'a pas de script pour l'historique d'un fichier (`cap-historique#q1`, `experience#q15`) |
| st4 | Vault qui n'est pas un repository git | Message d'état « Aucun historique n'est disponible pour ce vault. » ; la page de l'artefact reste accessible (`req-024#ac4`) `[hypothèse]` pour la phrase |
| st5 | Une seule version | La phrase « Première version de l'artefact. » (`req-025#ac5`) `[hypothèse]` |

## Éléments et identifiants de test

| Élément | data-testid |
|---|---|
| Vue Historique conservée dans le lecteur (présent dans le code) | `artifact-history-view` |
| Liste des modifications | `artifact-history-list` |
| Une modification | `artifact-history-entry` |
| Date d'une modification | `artifact-history-entry-date` |
| Auteur d'une modification | `artifact-history-entry-author` |
| Message d'absence de modification | `artifact-history-empty-message` |
| Choix de deux versions | `artifact-history-version-chooser` |
| Message de vault sans repository git | `artifact-history-no-git-message` |
| Message de première version | `artifact-history-first-version-message` |
| Diff en ligne | `artifact-history-diff` |
| Phrase qui date les changements, au-dessus du diff | `artifact-history-diff-heading` |
| Commande Passage suivant | `artifact-history-diff-next` |
| Passage ajouté | `artifact-history-diff-added` |
| Passage retiré | `artifact-history-diff-removed` |
| Changement de statut (groupe des deux pastilles) | `artifact-history-diff-status` |
| Pastille d'un changement de statut | `artifact-history-diff-status-badge` |
| Message d'absence de différence | `artifact-history-no-difference-message` |

## Interactions

La frise montre les versions réelles, de la plus récente à la plus ancienne, avec date, auteur et sujet du commit. Les marqueurs s’alignent sur ceux du Journal ; une version choisie remplit son point en navy, sans encadrer toute l’entrée.

Les cases natives sélectionnent deux versions pour la comparaison ; une version unique conserve le traitement de première version. Le diff reste une comparaison de mots dans le corps rendu : fond vert pour les ajouts, rouge pour les retraits, avec retrait barré et annonces textuelles pour ne pas porter le sens par la seule couleur. Les deux statuts et Passage suivant gardent leurs fonctions. Ce diff ne se confond pas avec les fichiers sources de sc-014.

Le titre et l’onglet de l’artefact restent montés pendant la consultation. Précédent/Suivant et le rechargement rétablissent la vue depuis son adresse ; retourner à Contenu ne crée pas de deuxième onglet. Les sélections de versions conservées en mémoire sont revalidées à la prochaine lecture de l’historique. Une vue inactive ne poursuit pas ses requêtes. Journal reste une vue distincte : aucune correspondance entre commit et décision n’est déduite.

[observé] Front `4140e0b`, composants `artifact-page`, `artifact-history` et `decision-log` ; vérification sur données de test isolées à 800 et 1440 px : vues, navigation précédente/suivante, rechargement, comparaison et absence de débordement. Ces observations ne valent ni acceptation globale des stories ni preuve d’un fournisseur réel.

## Décisions

- **d2** · 2026-10-23 · La phrase qui date les changements au-dessus du diff a un identifiant de test, `artifact-history-diff-heading`, et la commande « Passage suivant » un autre, `artifact-history-diff-next`.
  - Raison : Le juge de test de ftr-010 a marqué à clarifier req-075#ac1 et req-075#ac4, dont les scénarios trouvent la phrase (req-075#ac1) et la commande (req-075#ac4) par des identifiants que le catalogue ne déclarait pas. Les deux éléments sont ajoutés par le nouveau design du diff (design#cp6). Remplace sc-006#d1, dont la raison citait par erreur design#cp16.
  - Remplace : sc-006#d1
  - Décidé par : UX designer
_1 décision remplacée, voir l'historique._

- **d3** · 2026-10-29 · [proposition, non adoptée] La coordination recommande un seul accès Historique en pied de lecture, ouvrant au centre une chronologie filtrable : modifications Git avec date/auteur/sujet puis diff ; décisions de méthode, remplacements et questions résolues vers leur détail. Le retour conserverait la position de lecture. Git resterait la source des versions et aucun lien commit–décision ne serait déduit. Les questions ouvertes et toutes les entrées historiques resteraient accessibles. Le choix entre cette chronologie unifiée et deux vues distinctes reste à confirmer ; les contrôles actuels Historique et Journal sont conservés en attendant.
  - Raison : Provenance : proposition de la coordination après les demandes utilisateur « repenser l’historique » et « Et pour historique ». Aucune préférence explicite n’a confirmé le modèle ; ni nouveau requirement ni feature ni changement de req-024 à req-026.
  - Décidé par : UX designer, correction auteur de mission 36
- **d4** · 2026-11-03 · [observé] Historique est une vue du même artefact : titre et onglet conservés, route /artifacts/:key/history toujours valide, cases de comparaison et diff dans la même lecture. La frise reste distincte du Journal ; aucun rapprochement commit–décision n’est déduit. Le point choisi est rempli en navy, sans contour de toute l’entrée. Les retraits du diff de mots restent barrés sur fond rouge, avec annonces textuelles.
  - Raison : Demande du product owner d’intégrer Historique au lecteur puis vérifications isolées au front 4140e0b : précédent/suivant, rechargement, comparaison et largeur à 800/1440 px. La proposition de chronologie unifiée sc-006#q1 demeure une possibilité future non adoptée, non un blocage de la vue livrée.
  - Décidé par : UX designer, réconciliation des demandes du product owner

## Questions ouvertes

- **q1** · 2026-10-29 · open · Préférez-vous la proposition de chronologie filtrable commune Git/méthode derrière un accès Historique, ou conserver deux vues distinctes Historique et Journal ? Les questions ouvertes doivent rester accessibles, Git reste la source des versions, sans correspondance commit–décision inventée. Ce choix ne bloque ni le footer actuel ni les liens à gauche et les espacements explicitement demandés.
  - Posée par : UX designer, proposition de la coordination
  - Responsable : product owner
  - Bloquante : non
  - À revoir le : 2026-11-05
