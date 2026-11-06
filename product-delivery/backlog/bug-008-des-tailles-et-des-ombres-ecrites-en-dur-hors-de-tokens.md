---
id: bug-008
type: bug
title: "Des tailles et des ombres écrites en dur hors de tokens.css"
status: done
template_version: 3
severity: P3
requirements: [req-068]
depends_on: []
---

# bug-008 · Des tailles et des ombres écrites en dur hors de tokens.css

## Description

Les feuilles de style des composants du front écrivent des tailles, des espacements et des rayons en pixels, et une ombre portée, alors que design#d8, design#d10 et req-068#ac3 veulent que chaque valeur vienne du fichier de tokens. Changer `space-md` dans ce fichier laisse la plupart des écarts inchangés.
Sévérité P3 : tous les écrans s'affichent, l'écart est avec la règle du design.

## Reproduction

1. Compter les tailles écrites en pixels dans les feuilles de style des composants :
   `grep -o '[0-9.]*px' ~/dev/work/agentic-factory/sandbox/agf-studio-vault/repositories/agf-studio-front/src/app/*.css ~/dev/work/agentic-factory/sandbox/agf-studio-vault/repositories/agf-studio-front/src/app/**/*.css | wc -l`
   Mesuré le 2026-11-06 : 1061 littéraux, dont 130 dans `runtime-conversation-pane.component.css`, 111 dans `runtime-workspace-center.component.css` et 87 dans `method-help.component.css`.
2. Compter les ombres : `grep -rn 'box-shadow' ~/dev/work/agentic-factory/sandbox/agf-studio-vault/repositories/agf-studio-front/src/app | wc -l`
   Mesuré : 8, dont une ombre portée `0 4px 16px` dans `src/app/app.css` ; les sept autres sont des anneaux `inset` d'un filet.
3. Attendu : aucune taille en pixels hors de `src/tokens.css`, hormis les points de rupture des `@media`, et aucune ombre portée.

## Hypothèse de cause

Les composants ont été écrits depuis les valeurs en pixels de la maquette, avant que l'échelle de texte nommée et les tokens de mise en page existent dans `tokens.css`. Aucun contrôle de `ci/lint` ne vérifie req-068#ac3.

## Critères d'acceptation

1. **Le comportement attendu est respecté**
   **Étant donné** les feuilles de style des composants du front et son fichier de tokens
   **Quand** on cherche une taille, un espacement ou un rayon en pixels, ou une ombre portée, hors du fichier de tokens
   **Alors** il n'y en a aucune, hors les points de rupture des `@media`, conformément à req-068#ac3
2. **Des tests couvrent la condition trouvée et corrigée**
   **Étant donné** la suite de contrôles du front
   **Quand** elle s'exécute
   **Alors** un contrôle du gate lint du front échoue sur un littéral de taille ou une ombre portée écrit hors du fichier de tokens, échoue avant la correction et passe après
3. **Ou : aucun changement n'est nécessaire, preuve à l'appui**
   **Étant donné** la reproduction
   **Quand** elle est exécutée sur le code actuel
   **Alors** le comportement attendu est déjà respecté, ou le signalement était erroné, avec la preuve consignée dans une décision ; ce critère remplace 1 et 2

## Références

- design#d8, design#d10 — aucune valeur en dur dans un composant, tout vient du fichier de tokens
- src-013 — §2.2 à 2.3 et §2.7
- `agf-studio-front:src/tokens.css` — les tokens
- `agf-studio-front:src/app/app.css` — l'ombre portée

## Décisions

- **d1** · 2026-11-06 · [hypothèse] Le contrôle vit dans le gate lint du front : il échoue sur tout littéral de taille, d'espacement ou de rayon, et sur toute ombre portée, hors de `tokens.css`, les points de rupture des `@media` exceptés (design#d29).
  - Raison : Le coordinateur fixe ce que le builder construit : sans contrôle dans le gate, la dérive revient.
  - Décidé par : analyst, sous délégation du product owner, 2026-11-06
- **d2** · 2026-11-06 · Passage au statut ready confirmé : La reproduction peut être suivie par quelqu'un qui n'était pas dans la conversation, avec les valeurs obtenues et attendues. ; L'hypothèse de cause nomme l'endroit où se trouve probablement le défaut et ne prescrit aucun correctif. ; La sévérité (`severity`) est renseignée, avec une raison en une ligne dans le corps. ; Le champ `requirements` liste le ou les requirements que le bug casse, ou la description dit que le comportement cassé n'est pas encore documenté. ; Les critères d'acceptation sont exécutables et incluent le critère que les tests couvrent le correctif et le critère qu'aucun changement n'est nécessaire.
  - Raison : confirmé par analyst, sous délégation du product owner, 2026-11-06
  - Décidé par : analyst, sous délégation du product owner, 2026-11-06
- **d4** · 2026-11-06 · Passage au statut done confirmé : Soit les critères 1 et 2 sont tenus, soit le critère 3 est tenu et sa preuve est enregistrée dans une décision.
  - Raison : confirmé par analyst (délégation du product owner, 2026-11-06)
  - Décidé par : analyst (délégation du product owner, 2026-11-06)
- **d5** · 2026-11-06 · Preuve de clôture de bug-008 : les merges front `13f463f` (première moitié : 25 feuilles de style, vérificateur `ci/check-tokens.mjs` lancé par `ci/lint`, 720 violations sur la base ramenées à 0) et `c267e5c` (seconde moitié : les six `workspace/*.css`, 174 à 0, exemption retirée). Portes sur `main` du front à `c267e5c` : Karma compact 1569 tests, 0 échec ; Karma large 13, 0 échec ; lint 0 avec `check-tokens: clean` ; build 1,04 Mo pour le bundle initial (budget 1,5 Mo). Revues : R2 (corriger d'abord, puis merge après un tour de correction) et, pour la seconde moitié, la lecture du diff-stat par le coordinateur. [hypothèse] Huit tailles de police passent à l'échelle typographique nommée (48 vers kpi, 24 vers h2, 20 vers h3, 11 et 13 vers label ; liste dans le rapport 02-bug-008 de la coordination du 2026-11-06, section « Font sizes moved to the type scale ») et environ 70 marges intérieures sont arrondies à l'échelle (10 vers 8, 14 vers 16, 22 vers 24, 18 vers 16, 2 px au plus), comme design#d29 l'entend ; rayons 6 vers 8, 5 vers 4, 1,2 vers 1 ; la feuille de style du panneau de conversation est coupée en deux pour tenir sous le budget de 8 ko par feuille de composant ; les conditions `@media` et `@container` restent littérales ; 51 tokens nommés par rôle sont ajoutés à `tokens.css`. Aucune comparaison de captures n'a été faite : suite pour le UX designer, un passage visuel sur les trois plus grands écrans.
  - Raison : Remplace d3 : la même preuve sans le chemin d'un fichier de l'inbox, que la règle evidence-in-inbox refuse. Les critères 1 et 2 sont tenus par le vérificateur (720 puis 174 violations à 0) et par les portes vertes ; les arrondis sont des hypothèses à vérifier à l'œil.
  - Remplace : bug-008#d3
  - Décidé par : analyst (délégation du product owner, 2026-11-06)
_1 décision remplacée, voir l'historique._
