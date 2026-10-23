---
id: sty-061
type: story
title: "La page d'un artefact montre son graphe local"
status: blocked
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

- `req-022#ac1 « L'artefact et ses voisins »`
  Partie livrée : l'affichage des points et des traits dans le sens du lien ; la réponse est dans `sty-060`.
- `req-022#ac2 « Aller à un voisin »`
- `req-022#ac6 « Des liens indisponibles »`
  Partie livrée : le message d'indisponibilité à la place du graphe, le corps de la page restant affiché.
- `req-022#ac7 « Aller à un voisin au clavier »`
- `req-022#ac10 « Choisir un point introuvable »`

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

## Questions ouvertes

- **q2** · 2026-10-23 · open · return 1 to design ended blocked: l'étape tester est partielle : J'ai corrigé les scénarios de sty-058, sty-059 et sty-061, et `ci/dry-run` passe (271 scénarios, steps définis). Les traits du graphe (req-022#ac1) restent sans assertion à l'écran, faute de test ID de trait dans le catalogue. | sty-058 TC-sty-058-01 et sty-059 TC-sty-059-01 : j'ai ajouté le step « le document servi est un contrat OpenAPI valide ». Il passe le document servi au validateur swagger-parser-v3 (2.1.31, test scope, ajouté à pom.xml) et exige zéro erreur. J'ai aussi remplacé la simple présence des chemins existants par leurs paramètres et leurs réponses (200/400/404/422, schéma Problem, paramètres from/to du diff), recopiés des features des stories qui les livrent (ftr-003 sty-004 à sty-007). | sty-061 TC-sty-061-10 (nouveau, @sty-061-c3) : le voisin écran est couvert. La fixture existante suffisait (`screen` est déjà un type connu, `sc-901` est donné en ID explicite). La page du parcours jrn-901 est ouverte et l'écran sc-901 le cite par son champ `journeys`, la méthode stockant le lien côté écran. Choisir ce point laisse la page affichée, avec le message « pas encore disponible » et sans erreur. La question du champ « screens » (ftr-006#q1) est écartée par ce choix. TC-sty-061-07 (voisin capability) est inchangé, sauf l'ancienne mention À CONFIRMER sur l'écran, que j'ai retirée. | TC-sty-061-07 et TC-sty-061-10 sont attendus rouges tant que le front ouvre la page de la capability au lieu d'afficher le message. C'est un défaut du code à renvoyer au builder. | EXPÉRIENCE (à trancher par la conception ou l'expérience, pas devops) : req-022#ac1 reste partielle à l'écran. Le trait du graphe local n'a pas de test ID dans testids.json (sc-005). Il faut un test ID, par exemple `artifact-local-graph-edge`, porteur du sens (source et cible), pour asserter « de l'artefact vers celui qu'il cite » et « du voisin citant vers l'artefact ». Faute de locator légitime, je n'ai écrit aucune assertion sur les traits. Le sens du lien reste prouvé par les listes de liens sortants et entrants (TC-sty-061-08 et 09). Les traits sont exercés côté API par sty-060. Dès que le test ID existe, j'ajoute les deux assertions dans sty-061.feature. | Les scénarios @ecran de sty-061 reconnaissent un point du graphe par son texte et le message « pas encore disponible » par son texte. Aucun test ID ne les désigne (À CONFIRMER, noté dans le .feature).
  - Posée par : exécution headless
  - Responsable : pilote métier
  - Bloquante : oui

## Trace

- 2026-10-23 · sandbox-product-20261022t235725z-ftr-006-build-sty-061/build-3 · agf-studio-front@fd51913ea28fd2fe20484e9e8f3133c966cfd5e7 · build passed, unit passed, contract skipped, accessibility passed, acceptance failed
