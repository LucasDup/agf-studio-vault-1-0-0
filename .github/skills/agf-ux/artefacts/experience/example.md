---
type: experience
title: Experience de Factura
status: active
template_version: 6
---

# Experience de Factura

## Fondations

- **Support :** application web, utilisée au bureau sur un poste de travail ; pas d'application mobile (voir le PRD, Hors périmètre).
- **Socle :** voir `design` (Marque et style).

| Standard | Version | S'applique à |
|---|---|---|
| `ck:6-developpement-frontend-angular` | `7599d1c` | Framework de l'interface et design system |
| `ck:7-securite#7-6-oidc-oauth2` | `6630f5f` | Connexion de la gestionnaire |

## Architecture de l'information

| ID | Écran |
|---|---|
| sc-001 | Factures |
| sc-002 | Détail de facture |
| sc-003 | Devis |
| sc-004 | Export comptable |

- Le détail de facture s'ouvre en pleine page ; le bouton « Retour » revient à la liste avec le filtre en cours.
- Une boîte de dialogue ne s'ouvre jamais au-dessus d'une autre.

## Ton et formulations

| À écrire | À ne pas écrire |
|---|---|
| « En retard de 8 jours » | « Facture impayée ! » |
| « Relance envoyée au client le 12 mars » | « Le système a relancé votre débiteur » |
| « Aucune facture en retard. » | « Bravo, tout est à jour ! » |

## Comportement des composants

| Composant | Où | Règles de comportement |
|---|---|---|
| Badge de retard | `sc-001`, `sc-002` | Affiché dès le lendemain de l'échéance ; jamais cliquable (req-009) |
| Ligne d'historique de relance | `sc-002` | Ajoutée par le système à chaque relance, la plus récente en haut ; jamais modifiable (req-014) |

## Interactions

- Un clic sur une ligne de la liste ouvre le détail ; il n'y a pas de double clic.
- Les filtres de la liste s'appliquent sans bouton « Valider ».

**Interdit partout :** le défilement infini (la liste est paginée), une action visible seulement au survol.

## Règles transverses

| Règle | Échoue si | Étend |
|---|---|---|
| Une action qui efface une donnée se confirme avant de s'exécuter | un écran supprime sans demande de confirmation, ou sans proposer l'annulation | Interactions |
| Un état vide propose l'action suivante | un écran affiche « aucun résultat » sans lien ni bouton pour continuer | req-009 |

## Accessibilité

- **Niveau visé :** RGAA 4.1, niveau AA ; la connaissance de l'entreprise n'en dit rien (non documenté), le niveau est une décision de l'équipe (d1).
- L'ordre de tabulation suit l'ordre de lecture sur chaque écran.
- Le badge de retard est lu « en retard de 8 jours » par un lecteur d'écran, pas seulement signalé par sa couleur.

## Décisions

- **d1** · 2026-09-24 · L'interface vise le niveau AA du RGAA 4.1.
  - Raison : les clients publics de l'entreprise le demandent dans leurs appels d'offres [déclaré].
  - Alternatives écartées : aucun niveau fixé (chaque écran l'aurait choisi seul).
  - Décidé par : designer UX
