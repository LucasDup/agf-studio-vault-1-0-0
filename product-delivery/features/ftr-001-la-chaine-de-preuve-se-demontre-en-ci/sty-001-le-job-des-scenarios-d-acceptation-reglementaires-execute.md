---
id: sty-001
type: story
title: "Le job des scénarios d'acceptation réglementaires exécute les quatre scénarios sur le runner de la CI"
status: dropped
template_version: 3
requirements: [req-001, req-002]
depends_on: []
role: devops
repositories: [bmad-ihm]
---

# sty-001 · Le job des scénarios d'acceptation réglementaires exécute les quatre scénarios sur le runner de la CI

## Description

Le job de la CI des scénarios d'acceptation réglementaires exécute et réussit les quatre scénarios au lieu de les ignorer, avec OpenSSL installé par le job, pour `req-001` et `req-002`.

## Critères d'acceptation

- `req-001#ac1` — la totalité du critère
- `req-002#ac1` — la partie du job : il installe OpenSSL avant le scénario d'export et le log indique la version utilisée ; le scénario d'export qui l'utilise existe déjà

1. **Les scénarios préparent leurs données dans la base du banc** (`sty-001#c1`)
   **Étant donné** le pipeline de la branche par défaut, avec la base de données du banc de test démarrée comme service du job
   **Quand** un scénario exécute une requête SQL de préparation de ses données
   **Alors** la requête aboutit sur la base du service du pipeline
   **Et** aucun scénario n'est ignoré faute de base joignable
2. **Les outils de la vérification hors système sont installés par le job** (`sty-001#c2`)
   **Étant donné** un runner dont l'image ne fournit ni OpenSSL ni l'outil d'extraction des archives
   **Quand** le job démarre
   **Alors** les deux outils sont installés avant le premier scénario
   **Et** le log du job indique la version d'OpenSSL

## Limites

- À ne pas modifier : le seuil d'accessibilité mesuré par le même job, les autres jobs du pipeline et le contenu des quatre scénarios.

## Références

- ftr-001 — Terminé quand 1 et 3
- adr-009 — la gate E2E bloquante en CI garde la séparation des tâches
- `bmad-ihm:.gitlab-ci.yml` — job `e2e:playwright`
- `bmad-ihm:frontend/e2e/support/db.ts` — accès SQL du banc et réglage de sa commande

## Décisions

- **d1** · 2026-10-20 · Story abandonnée le 2026-10-20 : la feature ftr-001 est abandonnée, le produit est réorienté en agf-studio, une interface de lecture des vaults agf-method ; la chaîne de preuve de BMAD-IHM sort de la direction du produit.
  - Raison : Décision du product owner d'agf-studio, voir inbox/cadrage-agf-studio-2026-10-20.md, section 2, point 4.
  - Décidé par : coordinateur
- **d2** · 2026-10-20 · Passage au statut dropped confirmé : Une décision enregistre pourquoi le ticket est `dropped` (retiré de la feature, ne sera pas corrigé, doublon).
  - Raison : confirmé par coordinateur
  - Décidé par : coordinateur
