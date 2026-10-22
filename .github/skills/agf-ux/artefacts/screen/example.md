---
id: sc-002
type: screen
title: "Détail de facture"
status: active
template_version: 2
journeys: [jrn-001]
prototype: null
---

# sc-002 · Détail de facture

## Rôle

Voir l'échéance d'une facture, son retard et l'historique des relances.

## Accès depuis

Une ligne de la liste Factures (`sc-001`).

## États

| ID | État | Traitement |
|---|---|---|
| st1 | Aucune relance encore | L'historique affiche « Aucune relance pour l'instant. » |
| st2 | Relance non délivrée | La ligne « Relance non délivrée » s'affiche avec la couleur d'erreur du socle et invite à contacter le client autrement (req-014) |

## Éléments et identifiants de test

| Élément | data-testid |
|---|---|
| Badge de retard | `invoice-detail-late-badge` |
| Historique des relances | `invoice-detail-reminder-history` |
| Message « Aucune relance pour l'instant. » | `invoice-detail-reminder-empty-message` |
| Ligne « Relance non délivrée » | `invoice-detail-reminder-failed-message` |

## Interactions

- Le bouton « Retour » revient à la liste avec le filtre en cours.

## Décisions

- **d1** · 2026-09-24 · Le détail s'ouvre en pleine page, jamais en boîte de dialogue.
  - Raison : l'historique des relances peut être long et se lit mal dans une boîte de dialogue [déclaré].
  - Alternatives écartées : volet latéral, qui masque la liste sur un poste de travail étroit.
  - Décidé par : designer UX
