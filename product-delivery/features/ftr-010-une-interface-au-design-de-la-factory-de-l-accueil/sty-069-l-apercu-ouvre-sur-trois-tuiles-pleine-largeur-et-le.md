---
id: sty-069
type: story
title: "L'aperçu ouvre sur trois tuiles pleine largeur et le statut se choisit par sa pastille"
status: draft
template_version: 4
requirements: [req-070, req-072]
depends_on: [sty-065, sty-066, sty-067, sty-068]
role: builder
repositories: [agf-studio-front]
---

# sty-069 · L'aperçu ouvre sur trois tuiles pleine largeur et le statut se choisit par sa pastille

## Description

Le product owner ouvre l'aperçu d'un espace sur trois tuiles de chiffres, lit le décompte par type en pastilles et filtre la liste en cliquant la pastille d'un statut.

## Critères d'acceptation

- `req-072#ac1 « Les trois tuiles ouvrent l'écran »`
- `req-072#ac2 « Le décompte par type, en pastilles »`
- `req-072#ac3 « Le statut se choisit par sa pastille »`
- `req-072#ac4 « Lever le choix »`
- `req-072#ac5 « Un espace sans artefact »`
- `req-070#ac1 « La même pastille partout »`
- `req-070#ac4 « Un seul composant »`

## Limites

- À ne pas modifier : les groupes « en cours », « prévu » et « en vigueur » et leur compte (`req-030`) ; les identifiants de test des écrans déjà livrés (`sc-003`).

## Références

- ftr-010 — « Terminé quand » 5
- design#cp15, design#d9
- experience#d11 — « Aperçu du vault »

## Décisions

- **d1** · 2026-10-22 · Verdict global : bon. Revue de spécification : critères req-072#ac1 à ac5 cités et décidables, dépendances justes. Constat moyen : le clavier des pastilles de statut et la conservation du choix, reportés au découpage par ftr-010#d3, n'ont aucune vérification propre à la story ; ajouter un critère de story (une pastille s'atteint au clavier et se choisit par Entrée ou Espace) ou les inscrire en question.
  - Raison : Aucun constat élevé ; une lacune de cas moyenne.
  - Décidé par : reviewer
- **d2** · 2026-10-23 · [déclaré] sty-069 cite aussi req-070#ac1 et req-070#ac4 (la même pastille dans l'aperçu, la liste, les liens et la comparaison ; un seul composant) et ajoute req-070 à ses requirements : elle est la dernière story à mettre la pastille dans un écran, après sty-067 dont elle dépend.
  - Raison : Correction du constat élevé de la revue de spécification sur sty-067 (sty-067#d1, ftr-010#d7) : ces deux critères ne peuvent passer qu'une fois le décompte de l'aperçu écrit en pastilles, ce que fait req-072#ac2 ici.
  - Décidé par : business analyst
