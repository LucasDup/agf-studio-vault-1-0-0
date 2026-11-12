---
id: cap-relances
type: capability
title: Relances de paiement
status: active
template_version: 4
without_journey: null
---

# cap-relances · Relances de paiement

## Finalité

**Intention :** Le gestionnaire d'une petite entreprise peut relancer un client dont la facture est échue, sans suivre les échéances à la main, pour être payé à temps.

**Réussite :** Une facture échue et impayée déclenche une relance au client sans action du gestionnaire, et l'historique des relances de chaque facture est consultable.

## Utilisateurs servis

- Office manager d'une petite entreprise : paramètre les relances et suit les factures échues.
- Expert-comptable partenaire : consulte l'historique des relances pour le suivi des créances de ses clients.

## Frontière

**Inclut :**

- Le choix du moment, du canal et du texte des relances d'une facture échue.
- L'historique des relances envoyées et l'arrêt des relances dès le paiement.

**N'inclut pas :**

- La création de la facture et le calcul de son échéance (voir `cap-facturation`).
- Le recouvrement contentieux et les mises en demeure.
- L'écriture comptable du paiement (voir `cap-export-comptable`).

## Contraintes

- Un client ne reçoit pas de relance pour une facture contestée (source : pratique commerciale confirmée par les clients à l'origine de `opp-003`).

## Décisions

- **d1** · 2026-09-14 · Les relances sont une capability distincte de la facturation.
  - Raison : le rythme d'évolution et les outcomes diffèrent (`out-003` ne concerne que les relances), et la facturation reste lisible sans elles.
  - Alternatives écartées : un sous-ensemble de `cap-facturation`, écarté car la frontière avec le recouvrement serait devenue floue.
  - Décidé par : analyste, avec le responsable produit

## Questions ouvertes

- **q1** · 2026-09-14 · open · Faut-il relancer les clients particuliers, ou seulement les clients professionnels ?
  - Posée par : analyste
  - Responsable : responsable produit
  - Bloquante : non
