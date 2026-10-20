---
type: experience
title: Experience de Factura
status: active
template_version: 4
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

| ID | Écran | Accès depuis | Rôle | Journeys |
|---|---|---|---|---|
| sc1 | Factures | Menu principal, écran d'accueil | Voir les factures et filtrer celles en retard | jrn-001 |
| sc2 | Détail de facture | Une ligne de la liste Factures | Voir l'échéance, le retard et l'historique des relances | jrn-001 |
| sc3 | Devis | Menu principal | Établir un devis et le transformer en facture | — |
| sc4 | Export comptable | Menu principal | Exporter les écritures pour l'expert-comptable | — |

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
| Badge de retard | Factures, Détail de facture | Affiché dès le lendemain de l'échéance ; jamais cliquable (req-009) |
| Ligne d'historique de relance | Détail de facture | Ajoutée par le système à chaque relance, la plus récente en haut ; jamais modifiable (req-014) |

## États

| ID | Écran | État | Traitement |
|---|---|---|---|
| st1 | Factures | Aucune facture en retard (filtre « En retard ») | Le message « Aucune facture en retard. » remplace la liste (req-009) |
| st2 | Factures | Premier chargement | Lignes vides à l'emplacement des factures, remplacées à l'arrivée des données |
| st3 | Détail de facture | Aucune relance encore | L'historique affiche « Aucune relance pour l'instant. » |
| st4 | Détail de facture | Relance non délivrée | La ligne « Relance non délivrée » s'affiche avec la couleur d'erreur du socle et invite à contacter le client autrement (req-014) |
| st5 | Tous | Session expirée | Retour à la page de connexion, puis à l'écran quitté |

## Identifiants de test

| Écran | Élément | data-testid |
|---|---|---|
| sc1 | Filtre « En retard » | `invoices-late-filter` |
| sc1 | Liste des factures | `invoices-list` |
| sc1 | Message « Aucune facture en retard. » | `invoices-late-empty-message` |
| sc2 | Badge de retard | `invoice-detail-late-badge` |
| sc2 | Historique des relances | `invoice-detail-reminder-history` |
| sc2 | Message « Aucune relance pour l'instant. » | `invoice-detail-reminder-empty-message` |
| sc2 | Ligne « Relance non délivrée » | `invoice-detail-reminder-failed-message` |

## Interactions

- Un clic sur une ligne de la liste ouvre le détail ; il n'y a pas de double clic.
- Les filtres de la liste s'appliquent sans bouton « Valider ».

**Interdit partout :** le défilement infini (la liste est paginée), une action visible seulement au survol.

## Accessibilité

- **Niveau visé :** RGAA 4.1, niveau AA ; la connaissance de l'entreprise n'en dit rien (non documenté), le niveau est une décision de l'équipe (d1).
- L'ordre de tabulation suit l'ordre de lecture sur chaque écran.
- Le badge de retard est lu « en retard de 8 jours » par un lecteur d'écran, pas seulement signalé par sa couleur.

## Décisions

- **d1** · 2026-09-24 · L'interface vise le niveau AA du RGAA 4.1.
  - Raison : les clients publics de l'entreprise le demandent dans leurs appels d'offres [déclaré].
  - Alternatives écartées : aucun niveau fixé (chaque écran l'aurait choisi seul).
  - Décidé par : designer UX
