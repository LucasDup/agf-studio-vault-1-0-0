---
id: sty-082
type: story
title: "Relire les fichiers sources du tour et du cumul"
status: draft
template_version: 4
requirements: [req-084, req-085]
depends_on: [sty-081]
role: builder
repositories: [agf-studio-back, agf-studio-front]
---

# sty-082 · Relire les fichiers sources du tour et du cumul

## Description

Présenter le diff source unifié et le patch original, en distinguant un tour de la portée entière de OK.

## Critères d'acceptation

- `req-084#ac1` — Relire un tour modificateur.
- `req-084#ac2` — Choisir un commit antérieur.
- `req-085#ac1` — Relire tous les changements.
- `req-085#ac2` — Ne pas valider seulement le commit consulté.
- `req-085#ac3` — Relire une correction.

### c1 · Fichiers particuliers

```gherkin
Étant donné des changements de frontmatter, création, suppression, renommage pur et binaire
Quand le diff est consulté
Alors chaque fichier est accessible avec sa nature et le patch original reste disponible
```

### c2 · Lecture accessible

```gherkin
Étant donné un diff contenant du HTML hostile et des marqueurs de fin de ligne
Quand il est lu au clavier et au lecteur d’écran
Alors le contenu reste inerte, les commandes sont accessibles et les marqueurs restent lisibles dans le patch original
```

## Limites

Les critères des requirements restent entiers. Cette story ne vaut ni acceptation de la feature ni preuve de ses autres tranches. Les décisions de navigation et de reprise déjà acceptées restent applicables.

## Références

- sc-014
- adr-080
- adr-078
- ftr-011 — conversation-review.yaml

## Décisions

- **d1** · 2026-10-29 · Verdict global : bon pour la revue de spécification de mission 30. Structure correcte, tranche cohérente, critères cités ou vérifications propres décidables, références résolues et hypothèses couvertes par les choix explicites. La checklist documentaire passe ; statut draft conservé tant que la feature n'est pas acceptée.
  - Raison : [document] Sept critères et vérifications ; source de tour/cumul, binaires, renommages, accessibilité et contenu hostile selon adr-080. Dépend de sty-081 ; les essais du paquet ne prouvent pas le rendu Angular du produit. Aucune preuve d'exécution des critères ni autorisation de démarrage ne découle de ce verdict.
  - Décidé par : reviewer
