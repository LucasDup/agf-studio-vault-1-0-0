---
id: sty-061
type: story
title: "La page d'un artefact montre son graphe local"
status: done
template_version: 4
requirements: [req-022]
depends_on: [sty-058]
role: builder
repositories: [agf-studio-front]
---

# sty-061 · La page d'un artefact montre son graphe local

## Description

La page d'un artefact affiche dans son panneau latéral le graphe local de l'artefact, avec l'accès à un voisin à la souris et au clavier, pour les product owners et les business analysts (`req-022`).

## Critères d'acceptation

- `req-022#ac1` « L'artefact et ses voisins »
  Partie livrée : l'affichage des points et des traits dans le sens du lien ; la réponse est dans `sty-060`.
- `req-022#ac2` « Aller à un voisin »
- `req-022#ac6` « Des liens indisponibles »
  Partie livrée : le message d'indisponibilité à la place du graphe, le corps de la page restant affiché.
- `req-022#ac7` « Aller à un voisin au clavier »
- `req-022#ac10` « Choisir un point introuvable »

1. **Les listes de liens restent l'équivalent texte du graphe** (`sty-061#c1`)
   **Étant donné** la page d'un artefact relié à d'autres artefacts
   **Quand** la page s'affiche avec son graphe local
   **Alors** les listes de liens sortants et entrants sont toujours affichées
   **Et** chaque voisin du graphe s'y retrouve
2. **Le choix de la bibliothèque de graphe est tranché dans la story** (`sty-061#c2`)
   **Étant donné** que le code du front n'a aucune bibliothèque de graphe
   **Quand** le graphe local est livré
   **Alors** une décision de la story nomme la bibliothèque retenue et pourquoi
   **Et** le nœud, le trait de 1,5 px et la flèche suivent le design
3. **Un voisin écran ou capability n'ouvre pas d'erreur** (`sty-061#c3`)
   **Étant donné** le graphe local de la page d'un artefact A, relié à un écran ou à une capability
   **Quand** l'utilisateur choisit ce point
   **Alors** la page de A reste affichée
   **Et** le système dit que la page de ce point n'est pas encore disponible, sans message d'erreur

## Limites

- À ne pas modifier : l'affichage du corps de la page, des liens et de l'historique de `ftr-003`.
- Hors périmètre : le graphe global (`req-023`).

## Références

- `sc-005` — le panneau latéral de la page d'un artefact
- `design#cp5` — nœud, trait et flèche du graphe
- `architecture#q21` — la question de la bibliothèque de graphe
- `ftr-006#q1` — les clés d'écran et de capability que le contrat `artifact` refuse
- contrat `artifact-graph` (`artifact-graph.yaml`) — route de lecture du graphe d'un artefact
- `agf-studio-front:src/app/artifacts/` — la page, les liens et l'historique d'un artefact

## Décisions

- **d1** · 2026-10-22 · Verdict global : faible. La dimension des hypothèses est cassée : q1 garde l'hypothèse « la page est dans src/app/artifacts/ » comme question ouverte, ce qui bloque ready (D110). Moyenne : req-022#ac2 reste sans issue pour un voisin écran ou capability tant que ftr-006#q1 est ouverte ; la story la cite sans dire ce qu'elle fait d'un tel point. Correction : garder l'hypothèse comme décision [hypothèse] et fermer q1 ; dire dans la story le comportement d'un point sc- ou cap- en attendant ftr-006#q1.
  - Raison : Revue de conception de ftr-006 (ftr-006#d7).
  - Décidé par : reviewer
- **d2** · 2026-10-22 · [hypothèse] La page d'un artefact est supposée dans src/app/artifacts/ de agf-studio-front : le clone est absent du vault, son état n'a pas pu être lu ; la story en vérifie l'emplacement avant de livrer.
  - Raison : Le clone de agf-studio-front n'est pas dans le vault ; l'hypothèse est gardée comme décision plutôt que comme question ouverte (D110).
  - Décidé par : analyst
- **d3** · 2026-10-22 · [hypothèse] Tant que ftr-006#q1 est ouverte, un voisin de type écran ou capability s'affiche dans le graphe comme les autres points, mais le choisir ne mène pas à une erreur : la page de A reste affichée et le système dit que la page de ce point n'est pas encore disponible (sty-061#c3) ; la story ne dépend pas de la réponse de l'architecte.
  - Raison : req-022#ac2 n'a pas d'issue pour ces points tant que le contrat artifact de ftr-003 refuse leurs clés (revue sty-061#d1) ; le comportement est écrit pour que la story soit livrable, et il se remplace quand ftr-006#q1 est tranchée.
  - Décidé par : analyst
- **d4** · 2026-10-22 · Passage au statut ready confirmé pour les stories de ftr-006 : Le titre dit ce qui existe ou fonctionne une fois la story terminée, et la description tient en une phrase. ; Le champ `requirements` n'est pas vide, ou la description dit pourquoi la story ne concerne que la livraison (migration, drapeau, mise en place). ; Les critères d'acceptation sont cités sous la forme `req-<nnn>#acN` (ils se résolvent dans les requirements liés, aucun n'est copié) ou sont des vérifications propres à la story écrites en Gherkin français ; l'un des deux au moins existe. ; La story est une tranche qu'une seule session peut planifier et terminer, et chaque critère est vérifiable sans avoir écrit le code. ; Chaque hypothèse est tranchée avec l'utilisateur ou gardée comme une décision étiquetée `[hypothèse]`. ; La checklist est validée.
  - Raison : confirmé par coordinateur
  - Décidé par : coordinateur
- **d5** · 2026-10-23 · Le trait du graphe local a maintenant un identifiant de test, `artifact-local-graph-edge`, défini sur sc-005 (sc-005#d1) : un par trait, avec `data-source` (ID de l'artefact qui cite) et `data-target` (ID de l'artefact cité) pour le sens. Le tester peut asserter les traits de req-022#ac1. Le build reprend : le front pose cet identifiant et ces deux attributs sur chaque trait du graphe local.
  - Raison : sty-061#q2 bloquait la story faute d'identifiant de test pour les traits (étape tester partielle). Les autres points de la question (scénarios sty-058, sty-059 et sty-061 corrigés, TC-sty-061-07 et TC-sty-061-10 attendus rouges tant que le front n'affiche pas le message « pas encore disponible ») sont des suites pour le builder. Décision prise par le coordinateur par délégation du product owner.
  - Décidé par : coordinateur
- **d6** · 2026-10-23 · Le blocage de sty-061#q3 (« the triage changed the frozen part of agf-studio-acceptance » : sty-058.feature, sty-059.feature et sty-061.feature, « commit none ») venait du contrôle de la partie gelée, qui comparait le triage à l'étiquette d'acceptation de la feature : les commits d'autres features sur main comptaient contre la story. La fabrique est corrigée : agf-orchestrator G-092, fusionné dans `0aca589` (`fix(build): compare a triage with the story's base, not the accepted tag`), déjà sur le worker en cours d'exécution. Le contrôle compare désormais le triage à la base de la story. Les citations des critères de sty-061 ont aussi été rendues lisibles par `links.py` (commit du vault `c5f2744`). Le front et les scénarios ne changent pas pour cela ; la relance reprend le build de sty-061.
  - Raison : Le blocage venait d'un défaut du contrôle de la fabrique, corrigé par G-092 ; il n'y a rien à annuler dans les scénarios.
  - Décidé par : coordinateur
- **d8** · 2026-10-23 · Le conflit de fusion de `main` dans sty-061 est résolu à la main : agf-studio-front, branche `sty-061`, commit `cf5652e` « Merge main into sty-061 » (trailers `AGF-Story: sty-061` et `AGF-Feature: ftr-006`). Le seul conflit était le tableau `imports` de `src/app/artifacts/artifact-page.component.ts` ; il garde les deux côtés, soit `ArtifactLocalGraphComponent` de sty-061 et `LoadingSkeletonComponent`, `StateMessageComponent` de la refonte de ftr-010. Le gabarit fusionné garde le squelette de chargement, les messages d'état, la grille `layout` et tous les identifiants de test de ftr-010, avec le graphe local de sty-061 au-dessus des liens dans un conteneur `side`, dont les règles de colonne collante passent de `app-artifact-links` à `.side`. `ci/build` et `ci/unit` passent (131 sur 131), et les 5 scénarios `@sty-066` passent sur le front fusionné. Il reste, en acceptation réelle, 7 scénarios de sty-061 en échec, avant et après la fusion : le graphe montre 2 points au lieu de 3 (`[points du graphe local, trouvés : 2]` ; le message « un point du graphe local pour « Export » » du rapport 47, dont l'identifiant de fixture est 903 : le voisin entrant « Export » manque), et, après la fusion seulement, « le graphe en échec de lecture → le corps reste affiché » échoue sur `[corps de la page affiché]`. Ce sont des travaux propres à la story, pour le builder. Les pistes du rapport 47 (point d'accès du graphe du back end, fixture, code du graphe du front) sont des pistes, pas des constats : aucune n'est vérifiée.
  - Raison : Le conflit est résolu et la fusion est faite ; les échecs d'acceptation restants sont le travail de la story elle-même, à reprendre par le builder. Remplace d7, qui citait par erreur un identifiant de fixture comme un artefact.
  - Remplace : sty-061#d7
  - Décidé par : coordinateur
_1 décision remplacée, voir l'historique._

- **d9** · 2026-10-23 · Le graphe local n'utilise aucune bibliothèque de graphe : c'est un SVG dessiné par le composant `artifact-local-graph`, avec une mise en page écrite à la main dans `src/app/artifacts/artifact-graph-layout.ts`. Le graphe local ne montre que l'artefact et ses voisins directs, répartis en trois bandes (ceux qui citent l'artefact au-dessus, l'artefact au milieu, les autres voisins dessous) sur deux colonnes au plus, dans le panneau latéral. Le nœud, le trait de 1,5 px et la flèche suivent le design (design#cp5) et sont dessinés exactement avec les jetons du design. Aucune dépendance n'est ajoutée à `package.json`. Cela répond à architecture#q21 pour cette story.
  - Raison : Peu de points à placer, un seul saut, et un dessin qui doit suivre le design à la lettre : un calcul fixe suffit, sans dépendance, sans moteur de mise en page ni code de bibliothèque dans le bundle. Le graphe global (req-023), avec beaucoup de points, pourra demander une bibliothèque : ce choix ne le préjuge pas.
  - Alternatives écartées : Une bibliothèque de graphe comme Cytoscape.js ou D3 : écartée, car elle ajoute une dépendance lourde pour un graphe d'un saut et quelques points, impose son propre rendu qu'il faudrait plier au nœud, au trait de 1,5 px et à la flèche du design, et rend le clavier et l'accessibilité du panneau plus difficiles à tenir. Un placement automatique (par forces ou par couches) : écarté, car la position des points changerait d'un affichage à l'autre, sans intérêt pour si peu de points.
  - Décidé par : Architect
- **d10** · 2026-10-23 · Le plafond de 5 itérations de build (sty-061#q5) vient d'une décision manquante, que le builder ne peut pas écrire : la revue de code a refusé quatre fois parce que la story ne nommait aucune bibliothèque de graphe (sty-061#c2). La décision est écrite : sty-061#d9, aucune bibliothèque, un SVG dessiné par le composant avec une mise en page à la main. Les quatre points mineurs restants de la revue (jetons CSS, zone live, test des traits opposés, largeur du SVG) restent pour le builder de la prochaine exécution, qui reprend le build de sty-061.
  - Raison : Le plafond a été atteint sur un point que seul le vault pouvait lever ; le dernier tour du builder était vide faute de décision à citer.
  - Décidé par : coordinateur
- **d11** · 2026-10-23 · Verdict global : bon (revue du code, tour 1, run code-reviewer-abcc6ab2) : Passé : aucun blocker ni major ; 3 minors (géométrie SVG écrite hors des jetons, identifiant artifact-links-panel qui n'englobe plus le graphe, identifiant du message « pas encore disponible » absent du catalogue de sc-005). Les captures suivent cp4, cp5 et les états st5 et st6 de sc-005.
  - Raison : Every cited criterion and every story-only check has been verified, or an accepted exception is recorded as a decision. | The story is never reshaped to a newer template once `done`.
  - Décidé par : reviewer
- **d12** · 2026-10-23 · Passage au statut done confirmé : Chaque critère cité et chaque vérification propre à la story a été vérifié, ou une exception acceptée est enregistrée dans une décision. ; La story n'est jamais remise au goût d'un template plus récent une fois `done`.
  - Raison : confirmé par reviewer
  - Décidé par : reviewer

## Questions ouvertes

## Trace

- 2026-10-23 · sandbox-product-20261022t235725z-ftr-006-build-sty-061/build-3 · agf-studio-front@fd51913ea28fd2fe20484e9e8f3133c966cfd5e7 · build passed, unit passed, contract skipped, accessibility passed, acceptance failed
- 2026-10-23 · sandbox-product-20261023t003134z-ftr-006-build-sty-061/build-3 · agf-studio-front@0f24b79c255c408937a0865de7b29b13a1c48832 · build passed, unit passed, contract skipped, accessibility passed, acceptance failed
- 2026-10-23 · sandbox-product-20261023t092721z-ftr-006-build-sty-061/build-17 · agf-studio-acceptance@323c140cdfdef82509deae539cf1cf03fbf0a8f3, agf-studio-front@85b7cdb1ace7e68094bf793e3e992d43d2cde893 · build passed, unit passed, contract skipped, accessibility passed, acceptance passed
- 2026-10-23 · sandbox-product-20261023t111246z-ftr-006-build-sty-061/build-3 · agf-studio-front@f2cb2ebc19738125a4e640cca2f5f3d2d8f7c454 · build passed, unit passed, contract skipped, accessibility passed, acceptance passed
