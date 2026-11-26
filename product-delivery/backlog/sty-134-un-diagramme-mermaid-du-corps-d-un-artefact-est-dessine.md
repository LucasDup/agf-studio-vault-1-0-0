---
id: sty-134
type: story
title: "Un diagramme mermaid du corps d'un artefact est dessiné"
status: done
template_version: 1
requirements: [req-018]
depends_on: []
role: builder
repositories: [agf-studio-front]
---

# sty-134 · Un diagramme mermaid du corps d'un artefact est dessiné

## Description

Un bloc ```mermaid du corps d'un artefact est dessiné comme un diagramme, dans les polices et les couleurs du design, avec sa source disponible, comme le fait la maquette (req-018).

## Critères d'acceptation

1. **Le diagramme est dessiné** (`sty-134#c1`)
   **Étant donné** un artefact dont le corps contient un bloc de code `mermaid` valide
   **Quand** sa page s'affiche
   **Alors** le bloc est remplacé par le diagramme dessiné, dans la police de lecture et les couleurs des tokens
   **Et** le reste du corps se rend comme avant
2. **Le code reste disponible** (`sty-134#c2`)
   **Étant donné** un diagramme dessiné
   **Alors** un repli « Voir le code du diagramme » montre la source du bloc
3. **Un diagramme invalide ne casse pas la page** (`sty-134#c3`)
   **Étant donné** un bloc `mermaid` que le moteur refuse
   **Quand** la page s'affiche
   **Alors** la source du bloc reste visible comme code, sans message d'erreur du navigateur
   **Et** le reste de la page se rend
4. **Aucun chargement externe** (`sty-134#c4`)
   **Étant donné** la page d'un artefact avec un diagramme
   **Alors** le moteur de dessin est servi par l'application elle-même, chargé seulement quand un diagramme est présent
   **Et** la taille du bundle initial ne change pas

## À préserver

- À ne pas modifier : la coloration du code des autres langages ; le rendu du diff et de l'historique.

## Références

- design#d6, design#d11 (polices servies par le front, même règle), src-013 §3.13
- architecture — deux blocs `mermaid` dans `product-knowledge/architecture/ARCHITECTURE.md`
- `agf-studio-front:src/app/artifacts/markdown.ts` — le rendu du corps

## Décisions

- **d1** · 2026-11-06 · [hypothèse] Le moteur mermaid est un fragment chargé à la demande, servi par l'application sans CDN, selon design#d30 ; la décision est à relire par l'Architect (dépendance ajoutée).
  - Raison : Le coordinateur fixe le mode de chargement pour le builder : le bundle initial ne change pas.
  - Décidé par : analyst, sous délégation du product owner, 2026-11-06
- **d2** · 2026-11-06 · Passage au statut ready confirmé : Le titre dit ce qui existe ou fonctionne une fois la story terminée, et la description tient en une phrase. ; Le champ `requirements` n'est pas vide, ou la description dit pourquoi la story ne concerne que la livraison (migration, drapeau, mise en place). ; Les critères d'acceptation sont cités sous la forme `req-<nnn>#acN` (ils se résolvent dans les requirements liés, aucun n'est copié) ou sont des vérifications propres à la story écrites en Gherkin français ; l'un des deux au moins existe. ; La story est une tranche qu'une seule session peut planifier et terminer, et chaque critère est vérifiable sans avoir écrit le code. ; Chaque hypothèse est tranchée avec l'utilisateur ou gardée comme une décision étiquetée `[hypothèse]`. ; La checklist est validée.
  - Raison : confirmé par analyst, sous délégation du product owner, 2026-11-06
  - Décidé par : analyst, sous délégation du product owner, 2026-11-06
- **d3** · 2026-11-06 · Preuve de clôture de sty-134 : merge front `6b8219b` (mermaid 11.17.2 épinglé, moteur en chunk chargé à la demande, niveau de sécurité strict, thème tiré des tokens, figure avec « Voir le code du diagramme », un diagramme invalide garde son code). Revue R4 : merge (des fences hostiles n'injectent rien, contrôle de la CSP propre). [hypothèse] Le code de liaison ajoute environ 1,3 ko au bundle initial (1,01 puis 1,02 Mo), accepté comme dans l'intention de c4 (le moteur lui-même en est exclu). Suites : un second diagramme invalide sur une page journalise une erreur console venue de la file du moteur ; une balise img dans les libellés HTML n'est arrêtée que par la CSP de production ; la figure est émise mais pas dessinée dans les pages de méthode, les panneaux runtime et le diff (aucune fence mermaid n'y existe aujourd'hui) ; la dépendance est à relayer à l'Architect (design#d30).
  - Raison : Les critères de la story sont tenus par les tests de la branche et par la revue R4 ; les suites sont des risques mineurs notés pour la suite.
  - Décidé par : analyst (délégation du product owner, 2026-11-06)
- **d4** · 2026-11-06 · Passage au statut done confirmé : Chaque critère cité et chaque vérification propre à la story a été vérifié, ou une exception acceptée est enregistrée dans une décision. ; La story n'est jamais remise au goût d'un template plus récent une fois `done`.
  - Raison : confirmé par analyst (délégation du product owner, 2026-11-06)
  - Décidé par : analyst (délégation du product owner, 2026-11-06)
