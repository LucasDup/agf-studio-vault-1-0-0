---
id: jrn-001
type: journey
title: "Relancer un client dont la facture est en retard"
status: active
template_version: 4
capabilities: [cap-relances]
---

# jrn-001 · Relancer un client dont la facture est en retard

## Protagoniste et contexte

La gestionnaire d'une petite entreprise, un lundi matin, prépare sa trésorerie de la semaine.
Une facture envoyée il y a cinq semaines n'est toujours pas réglée et l'échéance est dépassée depuis huit jours.

## Objectif

Obtenir le paiement de la facture sans écrire elle-même au client ni risquer de le froisser.
La journey se termine quand le client a reçu une relance et que la gestionnaire sait où en est la facture.

## Étapes

| Étape | Action de l'utilisateur | Résultat visible | Requirements |
|---|---|---|---|
| s1 | Ouvre la liste des factures et filtre sur « En retard ». | La liste n'affiche que les factures dont l'échéance est dépassée, avec leur date d'échéance. | req-009 |
| s2 | Ouvre la facture concernée. | Le détail affiche la date d'échéance, le nombre de jours de retard et l'historique des relances, encore vide. | req-009 |
| s3 | Aucune, le système agit sept jours après l'échéance. | Une ligne « Relance envoyée au client » apparaît dans l'historique, avec la date d'envoi. | req-014 |
| **s4** | Consulte l'historique de la facture le lendemain. | Elle voit que la relance est partie sans intervention de sa part et que la facture reste « En retard ». | req-014 |
| s5 | Le client règle par virement. | Hors du produit : aucun résultat visible dans Factura à cette étape. | hors produit |

## Moment clé

s4 : la gestionnaire constate que la relance est partie seule, avec une trace datée, et peut passer à autre chose.

## Variantes et échecs

- **s3 · L'adresse e-mail du client est refusée** : la relance n'est pas livrée et l'historique affiche « Relance non délivrée ». La gestionnaire doit contacter le client autrement. Requirements : req-014.
- **s1 · Aucune facture en retard** : la liste affiche un message vide indiquant qu'aucune facture n'est en retard. Requirements : req-009.

## Points de friction

- Aujourd'hui les relances sont écrites à la main, ce qui est demandé par plusieurs clients depuis quatre mois (opp-003).
- Une facture datée du 31 reçoit une mauvaise date d'échéance, ce qui fausse le filtre « En retard » de s1 (bug-002).

## Questions ouvertes

- **q1** · 2026-09-20 · open · La gestionnaire doit-elle pouvoir désactiver la relance pour un client donné ?
  - Posée par : designer UX
  - Responsable : responsable produit
  - Bloquante : non
