---
id: kpi-001
type: kpi
title: "Part des factures payées à leur échéance"
status: active
template_version: 3
scope: product
contributes_to: null
---

# kpi-001 · Part des factures payées à leur échéance

## Résultat attendu

Le gestionnaire d'une petite entreprise est payé à temps, sans passer ses journées à relancer ses clients.
Ce KPI est le KPI de succès de Factura : il valide que les devis, la facturation et les relances améliorent la trésorerie des clients, pas seulement le volume de documents envoyés.
Il oriente la priorité des features de relance et de facturation.

## Formule

- **Calcul :** nombre de factures réglées intégralement au plus tard à leur date d'échéance, divisé par le nombre de factures dont l'échéance tombe dans la période.
  Si le dénominateur est nul, la valeur n'est pas calculée pour la période.
- **Population :** factures émises (hors brouillons, avoirs et factures annulées) de tous les comptes actifs ; une facture compte une seule fois, même réglée en plusieurs paiements.
- **Période :** mois civil de la date d'échéance, fuseau Europe/Paris ; un règlement saisi jusqu'au 5 du mois suivant compte pour le mois échu.
- **Unité :** pourcentage, une décimale.
- **Sens favorable :** hausse.
- **Source :** tableau de bord « Encaissements » de Factura, requête `factures_payees_echeance` (version 2).
- **Responsable des données :** responsable des données de l'équipe produit Factura.

## Cible

- **Référence :** 58,0 % sur le mois civil précédant la mesure, obtenu par la requête ci-dessus [mesure].
- **Cible :** 70,0 %.
- **Date cible :** 2027-06-30.
- **Justification :** un point de trésorerie gagné par les clients est la raison principale pour laquelle ils demandent des relances automatiques ; `kpi-003` ne doit pas se dégrader pour autant : y arriver au prix de relances jugées abusives ne compte pas.
