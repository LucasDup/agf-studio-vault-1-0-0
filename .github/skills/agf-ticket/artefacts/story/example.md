---
id: sty-005
type: story
title: "Une relance part automatiquement 7 jours après l'échéance d'une facture impayée"
status: ready
template_version: 4
requirements: [req-014]
depends_on: [spk-001]
role: builder
repositories: [app]
---

# sty-005 · Une relance part automatiquement 7 jours après l'échéance d'une facture impayée

## Description

Un e-mail de relance part au client dont la facture est restée impayée 7 jours après son échéance, sans action de la gestionnaire, et ne part pas si la facture a été payée entre-temps.

## Critères d'acceptation

- `req-014#ac1` — envoi de la relance à J+7, pour les factures émises avec une échéance (`req-009`)
- `req-014#ac2` — aucune relance pour une facture payée
- `req-014#ac3` — une seule relance automatique par facture

1. **Les relances automatiques sont désactivées par défaut** (`sty-005#c1`)
   **Étant donné** un compte existant avant la mise en production, sans réglage de relances
   **Quand** une facture de ce compte atteint 7 jours après son échéance sans être payée
   **Alors** aucune relance n'est envoyée
   **Et** la gestionnaire peut activer les relances pour son compte depuis ses paramètres
2. **Le traitement quotidien rejoué le même jour n'envoie rien de plus** (`sty-005#c2`)
   **Étant donné** une facture relancée à J+7 par le traitement quotidien du matin
   **Quand** le traitement quotidien est relancé le même jour, après un incident
   **Alors** aucun second e-mail n'est envoyé pour cette facture
3. **Une relance en échec est enregistrée et rejouée** (`sty-005#c3`)
   **Étant donné** un service d'envoi d'e-mails indisponible au moment de la relance
   **Quand** le traitement quotidien suivant s'exécute
   **Alors** la relance est renvoyée
   **Et** l'historique des relances indique l'échec puis l'envoi
4. **L'historique des relances existe pour les factures déjà émises** (`sty-005#c4`)
   **Étant donné** les factures émises avant la mise en production
   **Quand** la migration de l'historique des relances est appliquée
   **Alors** chaque facture existante est lisible et aucune n'apparaît comme déjà relancée

## Limites

- À ne pas modifier : l'échéance et le statut de paiement des factures existantes, ni l'envoi des factures elles-mêmes.

## Références

- adr-003 — les e-mails passent par un service tiers et une file de messages
- spk-001 — évaluation du service d'envoi d'e-mails

## Décisions

- **d1** · 2026-09-14 · Les relances automatiques sont livrées désactivées par défaut et activées compte par compte.
  - Raison : limiter le risque sur out-003 pendant la mise en service.
  - Décidé par : responsable produit

## Questions ouvertes

- **q1** · 2026-09-30 · open · Le traitement quotidien peut-il s'exécuter une fois par jour, avant 9 h, heure de Paris ?
  - Posée par : analyste
  - Responsable : architecte
  - Bloquante : non
- **q2** · 2026-09-30 · open · Un compte sans adresse e-mail pour le client reçoit-il une alerte ?
  - Posée par : analyste
  - Responsable : responsable produit
  - Bloquante : non
