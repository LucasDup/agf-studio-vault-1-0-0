---
id: bug-007
type: bug
title: "Le test du canal askpass de LocalEvolutionGitTest échoue sur ce Mac"
status: draft
template_version: 3
severity: P3
requirements: []
depends_on: []
role: builder
repositories: [agf-studio-back]
---

# bug-007 · Le test du canal askpass de LocalEvolutionGitTest échoue sur ce Mac

## Description

Sur ce Mac, le test qui vérifie que le jeton n'atteint git que par le canal askpass et nulle part ailleurs échoue sur le `main` du back, alors que les autres tests passent.
La suite unitaire complète du back n'est donc jamais entièrement verte ici, ce qui masque une régression réelle.
Sévérité P3 : aucun usage du produit n'est touché, seul le signal de la suite est dégradé.
Le comportement cassé est le signal de la suite de tests elle-même, non une exigence documentée : aucun requirement n'est cité.

## Reproduction

1. Environnement : ce Mac, `main` du back à `a6f131c` intact, puis à `a387127` après la fusion de sty-124.
2. Lancer la suite unitaire complète (`ci/unit`).
3. Obtenu : 1850 tests passent et un échoue, le test du canal askpass, avec le message « the probe never saw this engine's askpass helper in a git child ==> attendu false, obtenu true » (ligne 742 du test).
4. Attendu : le test passe.
5. Sur `a387127` : `Tests run: 1851, Failures: 1, Errors: 0, Skipped: 23`. Le même échec est observé sur `a6f131c`, avant sty-124.

## Hypothèse de cause

Aucune hypothèse : il n'est pas établi si c'est le moteur ou la sonde du test qui est en défaut sur macOS.

## Critères d'acceptation

1. **Le comportement attendu est respecté**
   **Étant donné** le `main` du back sur ce Mac
   **Quand** la suite unitaire complète s'exécute
   **Alors** le test du canal askpass passe, ou son échec est expliqué par une cause établie
2. **Des tests couvrent la condition trouvée et corrigée**
   **Étant donné** la suite de tests
   **Quand** elle s'exécute
   **Alors** un test qui échoue avant la correction et passe après couvre la reproduction, et un test couvre chaque cas voisin touché par la correction
3. **Ou : aucun changement n'est nécessaire, preuve à l'appui**
   **Étant donné** la reproduction
   **Quand** elle est exécutée sur le code actuel
   **Alors** le comportement attendu est déjà respecté, ou le signalement était erroné, avec la preuve consignée dans une décision ; ce critère remplace 1 et 2

## Références

- agf-studio-back:src/test/java/fr/bpifrance/agfstudio/infrastructure/out/evolution/LocalEvolutionGitTest.java, test `theTokenReachesGitOnlyThroughTheAskpassChannelAndNowhereElse`
- sty-124#d3, qui consigne l'échec antérieur à sa fusion
