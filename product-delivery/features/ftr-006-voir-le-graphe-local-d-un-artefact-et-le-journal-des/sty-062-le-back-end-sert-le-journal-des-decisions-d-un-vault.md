---
id: sty-062
type: story
title: "Le back end sert le journal des décisions d'un vault"
status: done
template_version: 4
requirements: [req-026]
depends_on: [sty-059]
role: builder
repositories: [agf-studio-back]
---

# sty-062 · Le back end sert le journal des décisions d'un vault

## Description

La route du journal renvoie les décisions et les questions encore dans les artefacts et celles de l'historique, de la plus récente à la plus ancienne (`req-026`) ; les cas limites de date, de rôle et d'origine sont dans `sty-063`.

## Critères d'acceptation

- `req-026#ac1` « Une décision remplacée »
  Partie livrée : les champs de la ligne dans la réponse ; l'affichage est dans `sty-064`.
- `req-026#ac2` « Du plus récent au plus ancien »
- `req-026#ac3` « Une question qui a reçu une réponse »
- `req-026#ac5` « Une entrée encore dans son artefact »
- `req-026#ac6` « Une question abandonnée ou déplacée »
- `req-026#ac12` « Deux entrées de même ID dans un même artefact »

1. **La lecture qui liste toutes les entrées est provisoire et nommée telle** (`sty-062#c1`)
   **Étant donné** qu'aucun script d'agf-method ne liste toutes les entrées d'un vault
   **Quand** la lecture du journal est livrée
   **Alors** le code nomme cette lecture « provisoire » au sens d'`adr-015`

## Limites

- À ne pas modifier : les routes `artifact-history` et `artifact-diff`.
- Hors périmètre : le filtre, la recherche et l'écriture d'une entrée.

## Références

- contrat `decision-log` (`decision-log.yaml`) — route de lecture du journal des décisions d'un vault
- `adr-015` — le vault se lit par les scripts d'agf-method
- `adr-016` — lecture du journal
- `adr-015` — délais
- `agf-studio-back:src/main/java/fr/bpifrance/agfstudio/infrastructure/in/web/` — les routes de lecture existantes

## Décisions

- **d1** · 2026-10-22 · Verdict global : faible. La dimension des critères est cassée : c1 demande que « la lacune est notée dans une question ouverte de la story », alors qu'aucune question ouverte n'est permise pour ready ni pour done ; la story ne peut pas finir si c1 est tenu, et q1 bloque déjà ready. Moyenne : la référence « adr-015 — délais » doit être adr-015. Correction : retirer la seconde clause de c1 et noter la lacune dans une décision de la story (ou dans la feature, qui la remonte déjà à agf-method), puis fermer q1.
  - Raison : Revue de conception de ftr-006 (ftr-006#d7).
  - Décidé par : reviewer
- **d2** · 2026-10-22 · La lacune de la lecture du journal est notée ici : aucun script d'agf-method ne liste toutes les entrées d'un vault, donc la lecture du journal est provisoire (adr-015) ; elle est à remonter à agf-method. Le critère sty-062#c1 ne porte plus de question ouverte, pour que la story puisse passer ready puis done.
  - Raison : Correction de la revue de conception (sty-062#d1) : c1 exigeait une question ouverte, interdite pour ready et pour done.
  - Décidé par : exécution headless
- **d3** · 2026-10-22 · Verdict global : excellent. Seconde passe après la correction : le critère sty-062#c1 ne demande plus de question ouverte, la lacune est notée dans sty-062#d2 et q1 est close (constat critique de sty-062#d1 corrigé). Critères solide, références correcte. Faible : la référence « adr-015 — délais » mène au délai de 10 s par adr-015 qui porte la règle regroupée ; citer adr-015 directement serait plus net (constat moyenne de sty-062#d1 réduit à faible, laissé tel quel).
  - Raison : Revue de conception de ftr-006, seconde passe sur sty-062 seule.
  - Décidé par : reviewer
- **d4** · 2026-10-22 · Passage au statut ready confirmé pour les stories de ftr-006 : Le titre dit ce qui existe ou fonctionne une fois la story terminée, et la description tient en une phrase. ; Le champ `requirements` n'est pas vide, ou la description dit pourquoi la story ne concerne que la livraison (migration, drapeau, mise en place). ; Les critères d'acceptation sont cités sous la forme `req-<nnn>#acN` (ils se résolvent dans les requirements liés, aucun n'est copié) ou sont des vérifications propres à la story écrites en Gherkin français ; l'un des deux au moins existe. ; La story est une tranche qu'une seule session peut planifier et terminer, et chaque critère est vérifiable sans avoir écrit le code. ; Chaque hypothèse est tranchée avec l'utilisateur ou gardée comme une décision étiquetée `[hypothèse]`. ; La checklist est validée.
  - Raison : confirmé par coordinateur
  - Décidé par : coordinateur
- **d5** · 2026-10-23 · Revue du code : passed au tour 1 (run code-reviewer-6922c379) : Réussite : aucun blocker ni major. La route du journal suit le contrat decision-log (ordre, enveloppe, 404/422/503 avec Retry-After, délai borné sur un exécuteur dédié), et la lecture est bien nommée provisoire (sty-062#c1). Il reste 2 minors : le texte d'une question sans état est tronqué, et la story livre aussi les cas limites prévus pour sty-063.
  - Raison : Every cited criterion and every story-only check has been verified, or an accepted exception is recorded as a decision. | The story is never reshaped to a newer template once `done`.
  - Décidé par : reviewer
- **d6** · 2026-10-23 · Passage au statut done confirmé : Chaque critère cité et chaque vérification propre à la story a été vérifié, ou une exception acceptée est enregistrée dans une décision. ; La story n'est jamais remise au goût d'un template plus récent une fois `done`.
  - Raison : confirmé par reviewer
  - Décidé par : reviewer

## Questions ouvertes

## Trace

- 2026-10-22 · sandbox-product-20261022t230028z-ftr-006-build-sty-062/build-3 · agf-studio-back@b32eacc4a9953478ccd4d8ab84aef84ea0684354 · build passed, unit passed, contract passed, accessibility skipped, acceptance passed
