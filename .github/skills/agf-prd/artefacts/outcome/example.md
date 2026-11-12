---
id: out-001
type: outcome
title: "Les clients de Factura sont payés à l'échéance sans relancer à la main"
status: active
template_version: 1
measurement: available
capabilities: []
---

# out-001 · Les clients de Factura sont payés à l'échéance sans relancer à la main

## Changement visé

Le gestionnaire d'une petite entreprise est payé à temps, sans passer ses journées à relancer ses clients.
Ce changement valide que les devis, la facturation et les relances améliorent la trésorerie des clients, pas seulement le volume de documents envoyés.
Factura peut l'influencer : des factures claires, envoyées tôt et relancées au bon moment sont payées plus souvent à l'échéance.

## Contribution

Les capabilities de facturation et de relance y contribuent directement : une facture émise le jour de la livraison et une relance partie à temps rapprochent le paiement de l'échéance.
Hors du produit, la santé des clients du gestionnaire et la saison (clôtures de fin d'année, congés d'été) font aussi bouger les paiements : une lecture se compare au même mois de l'année précédente avant d'être attribuée à Factura.

## Indicateur

| Version | Formule | Population | Période | Unité | Sens d'amélioration | Source | Depuis |
|---|---|---|---|---|---|---|---|
| v1 | Factures réglées intégralement au plus tard à leur échéance, divisées par les factures dont l'échéance tombe dans la période ; non calculé si le dénominateur est nul | Factures émises (hors brouillons, avoirs et factures annulées) de tous les comptes actifs ; une facture compte une seule fois | Mois civil de la date d'échéance, fuseau Europe/Paris ; un règlement saisi jusqu'au 5 du mois suivant compte pour le mois échu | Pourcentage, une décimale | hausse | Tableau de bord « Encaissements », requête `factures_payees_echeance` (version 2) ; responsable des données de l'équipe produit Factura | 2026-01-01 |
| v2 | Factures réglées intégralement au plus tard à leur échéance, divisées par les factures dont l'échéance tombe dans la période ; non calculé si le dénominateur est nul | Comme v1, et seulement les comptes dont le rapprochement bancaire est actif | Mois civil de la date d'échéance, fuseau Europe/Paris ; la date de règlement est celle du relevé bancaire | Pourcentage, une décimale | hausse | Tableau de bord « Encaissements », requête `factures_payees_echeance` (version 3) ; responsable des données de l'équipe produit Factura | 2026-09-01 |

## Référence

| Indicateur | Valeur de départ | Date | Origine |
|---|---|---|---|
| v1 | 58,0 % | 2025-12 | [mesure] requête `factures_payees_echeance` (version 2) |
| v2 | 54,5 % | 2026-08 | [mesure] requête `factures_payees_echeance` (version 3), recalculée sur le mois d'août |

## Effets pervers

- Des relances plus fréquentes peuvent faire payer plus vite au prix de clients irrités : `out-003` ne doit pas se dégrader pour autant.
- Avancer les échéances sur les factures ferait baisser le taux sans rien changer pour le gestionnaire : une échéance plus courte que celle du contrat ne compte pas.

## Décisions

- **d1** · 2026-08-28 · L'indicateur passe en v2 : la date de règlement est celle du relevé bancaire, et non plus celle saisie à la main.
  - Raison : la date saisie arrivait jusqu'à cinq jours plus tard et gonflait le mois échu ; la cible du PRD est revue sur v2.
  - Alternatives écartées : garder v1 et corriger la saisie (elle reste manuelle et oubliée).
  - Décidé par : PM
