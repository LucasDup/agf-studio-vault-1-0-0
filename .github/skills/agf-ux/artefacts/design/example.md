---
type: design
title: Design de Factura
status: active
template_version: 2
---

# Design de Factura

## Marque et style

- **Socle :** Propulsion 8.1.0, le design system de l'entreprise, épinglé `ck:6-developpement-frontend-angular` · `7599d1c`.

Factura est un outil de gestion sobre, qu'un gestionnaire ouvre une fois par semaine pour savoir où en sont ses factures.
L'interface reprend Propulsion sans le décorer ; la seule marque propre au produit est la couleur qui signale une facture en retard.
Factura n'est pas un tableau de bord : pas de graphique décoratif, pas d'illustration.

## Couleurs

| Token | Valeur | Usage | Jamais pour |
|---|---|---|---|
| `couleur-retard` | #B3261E (clair) · #F2B8B5 (sombre) | Badge « En retard » et nombre de jours de retard | Les erreurs de saisie, qui gardent la couleur d'erreur du socle |
| `couleur-relance` | #1F5FA8 (clair) · #A8C7FA (sombre) | Lignes « Relance envoyée » de l'historique | Les liens et les boutons |

Les autres couleurs sont celles du socle.

- `couleur-retard` sur le fond du socle : contraste visé 4,5:1.
- `couleur-relance` sur le fond du socle : contraste visé 4,5:1.

## Typographie

Les rôles typographiques sont ceux du socle ; Factura n'en ajoute ni n'en change.

## Mise en page et espacements

Échelle d'espacement du socle, sans changement.
Les listes de factures occupent toute la largeur utile ; le détail d'une facture tient sur une colonne de 960 px au plus.

## Composants

Repris du socle sans changement : bouton, champ, tableau, filtre, notification, boîte de dialogue.

| ID | Composant | Anatomie et tokens | États visuels |
|---|---|---|---|
| cp1 | Badge de retard | Pastille à coins arrondis, texte en majuscules, fond `couleur-retard`, texte de contraste du socle | Un seul état ; jamais cliquable |
| cp2 | Ligne d'historique de relance | Icône d'envoi, date, libellé ; icône et libellé en `couleur-relance` | Normal ; « Relance non délivrée » reprend la couleur d'erreur du socle |

## À faire, à éviter

| À faire | À éviter |
|---|---|
| Réserver `couleur-retard` aux factures dont l'échéance est dépassée | L'employer pour attirer l'attention sur autre chose |
| Garder les composants du socle tels quels | Recolorer un bouton du socle aux couleurs de Factura |

## Décisions

- **d1** · 2026-09-24 · La seule couleur propre à Factura est celle du retard ; tout le reste vient de Propulsion.
  - Raison : le retard est l'information que la gestionnaire cherche en ouvrant Factura (jrn-001).
  - Alternatives écartées : une palette complète aux couleurs du produit (un écart au design system de l'entreprise sans bénéfice pour l'utilisateur).
  - Décidé par : designer UX
