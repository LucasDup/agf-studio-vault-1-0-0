---
id: cap-nfr
type: capability
title: Non-functional requirements du produit
status: active
template_version: 3
---

# cap-nfr · Non-functional requirements du produit

## Finalité

**Intention :** agf-studio tient, pour tous ses utilisateurs et dans toutes ses capabilities, les qualités qui contraignent toute évolution : il lit un vault par les scripts d'agf-method, son interface est en français, elle se manie au clavier et se lit au lecteur d'écran, et une page s'ouvre vite.

**Réussite :** Chaque requirement non-functional du produit porte un seuil chiffré et sa méthode de vérification.

## Frontière

**Inclut :**

- La lecture d'un vault uniquement par les scripts d'agf-method.
- La langue de l'interface : le français.
- L'accessibilité au clavier et au lecteur d'écran.
- Le temps d'ouverture d'une page.

**N'inclut pas :**

- Toute qualité propre à une seule capability : elle va dans cette capability.
- La chaîne de preuve, la rétention, la copie WORM, le chiffrement du journal et les scénarios d'acceptation réglementaires de l'ancienne direction : ils ne font plus partie du produit (voir `prd#d2`).

## Contraintes

- agf-studio lit un vault par les scripts d'agf-method quand ils existent ; l'analyse du frontmatter ne sert qu'au rendu (source : `prd#d5`).
- Le design system « Agentic Factory » remplace à titre exceptionnel celui de l'entreprise (source : `prd#d6`, `design#q1`).

## Provenance

- Cadrage d'agf-studio, product owner d'agf-studio, 2026-10-20 (`inbox/cadrage-agf-studio-2026-10-20.md`, décisions 6 et 8) `[déclaré]`
- Contraintes d'entreprise : aucun seuil d'accessibilité (recherche « accessibilité » sans résultat) et aucun seuil de performance chiffré (recherche « performance » : listes de contrôle de revue de code seulement) `[document]` : non documenté dans les contraintes d'entreprise.

## Décisions

- **d1** · 2026-10-20 · `cap-nfr` est un identifiant réservé, jamais retiré
  - Raison : Le produit aura toujours des exigences non-fonctionnelles ; il n'est jamais retraité ou fermé.
  - Décidé par : analyste
- **d2** · 2026-10-20 · La capability est réécrite pour agf-studio le 2026-10-20 : elle porte les qualités de tout le produit (lecture d'un vault par les scripts d'agf-method, interface en français, accessibilité au clavier et au lecteur d'écran, ouverture rapide d'une page), à la place des NFR de l'ancienne direction.
  - Raison : Cadrage d'agf-studio [déclaré] (product owner d'agf-studio, 2026-10-20, inbox/cadrage-agf-studio-2026-10-20.md), réorientation prd#d2. Ce qu'on abandonne : les seuils de la chaîne de preuve, de la copie WORM et de la reprise après sinistre du journal.
  - Décidé par : exécution headless
- **d3** · 2026-10-20 · Le squelette réécrit le 2026-10-20 est approuvé au titre de l'analyste par le coordinateur, faute d'analyste dans la boucle ; le product owner relit.
  - Raison : Revue 06r, constat 3 : une capability `active` suppose un squelette approuvé.
  - Décidé par : coordinateur

## Questions ouvertes

- **q3** · 2026-10-20 · open · Quel temps d'ouverture d'une page agf-studio vise-t-il (valeur, centile, taille de vault) ? Aucune source ne donne de seuil : le cadrage demande une expérience « fluide » [déclaré], et les contraintes d'entreprise ne chiffrent pas la performance du front [document] : non documenté. Aucun requirement non-functional n'est écrit tant que le seuil manque.
  - Posée par : exécution headless
  - Responsable : product owner
  - Bloquante : non
- **q4** · 2026-10-20 · open · Quelle norme d'accessibilité agf-studio vise-t-il pour la manipulation au clavier et la lecture à l'écran (par exemple un niveau de WCAG ou le RGAA) ? Le cadrage ne la donne pas et les contraintes d'entreprise ne la couvrent pas [document] : non documenté dans les contraintes d'entreprise. Aucun requirement non-functional d'accessibilité n'est écrit tant que la norme manque.
  - Posée par : exécution headless
  - Responsable : product owner
  - Bloquante : non
