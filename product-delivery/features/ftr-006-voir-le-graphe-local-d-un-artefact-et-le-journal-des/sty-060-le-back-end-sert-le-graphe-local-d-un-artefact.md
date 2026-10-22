---
id: sty-060
type: story
title: "Le back end sert le graphe local d'un artefact"
status: in-progress
template_version: 4
requirements: [req-022]
depends_on: [sty-058]
role: builder
repositories: [agf-studio-back]
---

# sty-060 · Le back end sert le graphe local d'un artefact

## Description

La route du graphe d'un artefact renvoie l'artefact et ses voisins directs, dans les deux sens, lus par `links.py`, pour que la page d'un artefact puisse afficher son graphe local (`req-022`) ; c'est la tranche traceur de la feature.

## Critères d'acceptation

- `req-022#ac1 « L'artefact et ses voisins »`
  Partie livrée : la réponse du back end (points et traits dans le sens du lien) ; l'affichage est dans `sty-061`.
- `req-022#ac3 « Un artefact sans lien »`
- `req-022#ac4 « Un lien vers un ID absent du vault `[hypothèse]` »`
  Partie livrée : le point marqué introuvable et son trait dans la réponse.
- `req-022#ac5 « Deux champs qui lient la même paire »`
- `req-022#ac6 « Des liens indisponibles »`
  Partie livrée : l'erreur de lecture ou de délai est renvoyée comme indisponibilité, jamais comme un graphe d'un seul point ; l'affichage est dans `sty-061`.
- `req-022#ac8 « Deux artefacts qui se citent l'un l'autre »`
- `req-022#ac9 « Un artefact qui se cite lui-même »`

## Limites

- À ne pas modifier : la route `artifact-links` et la lecture des liens de `ftr-003`.
- Hors périmètre : les voisins des voisins.

## Références

- contrat `artifact-graph` (`artifact-graph.yaml`) — route de lecture du graphe d'un artefact
- `adr-018` — le vault se lit par les scripts d'agf-method
- `adr-031` — lecture des liens
- `adr-043` — délais
- `adr-058` — schéma Problem
- `agf-studio-back:src/main/java/fr/bpifrance/agfstudio/infrastructure/in/web/` — les routes de lecture existantes

## Décisions

- **d1** · 2026-10-22 · Verdict global : bon. La tranche traceur couvre req-022#ac1, ac3, ac4, ac5, ac6, ac8 et ac9 côté réponse, et chaque part livrée est dite. Moyenne : la référence « adr-043 — délais » désigne l'ADR du conteneur ; les délais sont dans adr-043. Correction : remplacer adr-043 par adr-043.
  - Raison : Revue de conception de ftr-006 (ftr-006#d7).
  - Décidé par : reviewer
- **d2** · 2026-10-22 · Passage au statut ready confirmé pour les stories de ftr-006 : Le titre dit ce qui existe ou fonctionne une fois la story terminée, et la description tient en une phrase. ; Le champ `requirements` n'est pas vide, ou la description dit pourquoi la story ne concerne que la livraison (migration, drapeau, mise en place). ; Les critères d'acceptation sont cités sous la forme `req-<nnn>#acN` (ils se résolvent dans les requirements liés, aucun n'est copié) ou sont des vérifications propres à la story écrites en Gherkin français ; l'un des deux au moins existe. ; La story est une tranche qu'une seule session peut planifier et terminer, et chaque critère est vérifiable sans avoir écrit le code. ; Chaque hypothèse est tranchée avec l'utilisateur ou gardée comme une décision étiquetée `[hypothèse]`. ; La checklist est validée.
  - Raison : confirmé par coordinateur
  - Décidé par : coordinateur
