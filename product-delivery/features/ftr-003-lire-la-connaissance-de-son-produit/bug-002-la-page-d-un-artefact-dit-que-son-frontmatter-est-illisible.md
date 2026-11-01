---
id: bug-002
type: bug
title: "La page d'un artefact dit que son frontmatter est illisible"
status: done
template_version: 2
severity: P3
requirements: [req-017]
depends_on: []
---

# bug-002 · La page d'un artefact dit que son frontmatter est illisible

## Description

Quand les propriétés d'un artefact ne peuvent pas être lues, la page de l'artefact (sc-004) affiche « Le frontmatter de cet artefact est illisible. » `[observé]`.
L'expérience veut « Les propriétés de cet artefact sont illisibles. » dans l'état st21, et sa règle de ton interdit le mot « frontmatter » dans l'interface `[document]` (`EXPERIENCE.md`, « Ton et formulations »).
Sévérité P3 `[hypothèse]` : le message est compris d'un lecteur de la méthode et le corps de l'artefact s'affiche quand même ; seul le mot est faux pour un lecteur du métier.

## Reproduction

1. Ouvrir la page d'un artefact dont les propriétés ne sont pas lisibles (état st21 de l'expérience).
2. Lire le message d'état au-dessus du corps.
3. Obtenu : « Le frontmatter de cet artefact est illisible. » Attendu : « Les propriétés de cet artefact sont illisibles. »

La constatation vient de la lecture du code du front par la passe UX du 2026-10-21 `[observé]` (`agf-studio-front:src/app/artifacts/artifact-page.component.html`, ligne 31, et le test qui fige la phrase dans `agf-studio-front:src/app/artifacts/artifact-page.component.spec.ts`, ligne 167) ; elle n'a pas été rejouée dans un navigateur.

## Hypothèse de cause

Le front reprend les mots de `req-017#ac6`, qui dit « frontmatter », au lieu de la phrase de l'expérience `[hypothèse]`.
Le test existant fige l'ancienne phrase, il est à corriger avec elle.

## Critères d'acceptation

1. **Le comportement attendu est respecté**
   **Étant donné** un artefact dont les propriétés sont illisibles
   **Quand** l'utilisateur ouvre sa page
   **Alors** le message « Les propriétés de cet artefact sont illisibles. » s'affiche au-dessus du corps, conformément à req-017#ac6, et aucun mot « frontmatter » ou « YAML » n'apparaît dans l'interface
2. **Des tests couvrent la condition trouvée et corrigée**
   **Étant donné** la suite de tests
   **Quand** elle s'exécute
   **Alors** un test qui échoue avant la correction et passe après couvre la phrase du message, et un test couvre chaque autre texte de l'interface qui porte le mot
3. **Ou : aucun changement n'est nécessaire, preuve à l'appui**
   **Étant donné** la reproduction
   **Quand** elle est exécutée sur le code actuel
   **Alors** le message dit déjà « Les propriétés de cet artefact sont illisibles. », ou le signalement était erroné, avec la preuve consignée dans une décision ; ce critère remplace 1 et 2

## Références

- experience#d7 — règle de ton de l'interface
- EXPERIENCE.md, état st21 et « Ton et formulations »
- req-017#ac6 — propriétés illisibles ; le requirement emploie le mot de la méthode
- agf-studio-front:src/app/artifacts/artifact-page.component.html — `[observé]`
- Rapport de la passe UX du 2026-10-21, constat 3

## Décisions

- **d1** · 2026-11-01 · Passage au statut ready confirmé : La reproduction peut être suivie par quelqu'un qui n'était pas dans la conversation, avec les valeurs obtenues et attendues. ; L'hypothèse de cause nomme l'endroit où se trouve probablement le défaut et ne prescrit aucun correctif. ; La sévérité (`severity`) est renseignée, avec une raison en une ligne dans le corps. ; Le champ `requirements` liste le ou les requirements que le bug casse, ou la description dit que le comportement cassé n'est pas encore documenté. ; Les critères d'acceptation sont exécutables et incluent le critère que les tests couvrent le correctif et le critère qu'aucun changement n'est nécessaire.
  - Raison : confirmé par analyst (mandat du product owner, bug relu en entier)
  - Décidé par : analyst (mandat du product owner, bug relu en entier)
- **d2** · 2026-11-01 · Correction livrée et vérifiée [observé] : la page d'un artefact dit « Les propriétés de cet artefact sont illisibles. » (front a22d9cc spec rouge avant correction, 132a3ff correction ; suite à 426 specs). Aucun texte visible du front ne contient « frontmatter » ou « YAML » : les occurrences restantes sont des commentaires, des identifiants et des noms de tests. Le texte d'origine du code n'était pas « Le frontmatter… » mais « Les métadonnées… » : le signalement décrivait un état déjà modifié, la phrase attendue de l'expérience est maintenant celle de l'écran.
  - Raison : Preuve des critères 1 et 2 ; le critère 3 ne s'applique pas.
  - Décidé par : analyst
- **d3** · 2026-11-01 · Passage au statut done confirmé : Soit les critères 1 et 2 sont tenus, soit le critère 3 est tenu et sa preuve est enregistrée dans une décision.
  - Raison : confirmé par analyst (mandat du product owner, après revue et suite verte)
  - Décidé par : analyst (mandat du product owner, après revue et suite verte)
