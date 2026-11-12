---
type: product-glossary
title: Product glossary — Factura
status: active
template_version: 5
---

# Product glossary — Factura

Ce glossaire donne les mots du domaine de Factura, tels que le produit et ses utilisateurs les emploient.
Il ne décrit pas les données que Factura présente à ses utilisateurs : elles relèvent d'une capability du produit.
Les artefacts utilisent ces termes tels quels, sans synonyme.

### Client

Entreprise ou personne à qui l'utilisateur adresse ses devis et ses factures.
Un client est rattaché à un seul compte Factura.

- **À éviter :** acheteur, débiteur (terme juridique plus restreint)
- **Voir aussi :** Devis (adressé à un client), Facture (adressée à un client)

### Compte

Espace de travail d'une entreprise sur Factura : ses utilisateurs, ses clients et ses documents.

- **À éviter :** organisation, société (désignent l'entreprise, pas son espace dans le produit)
- **Voir aussi :** Client (rattaché à un compte)

### Date d'échéance

Date limite à laquelle le client doit avoir payé une facture.
Elle est fixée à l'émission de la facture (`req-009`).

- **À éviter :** date limite de paiement, date de règlement (le règlement est le paiement effectif)
- **Voir aussi :** Facture (porte la date d'échéance), Facture en retard (dépasse la date d'échéance)

### Devis

Proposition chiffrée envoyée à un client avant la vente.
Une fois accepté, un devis peut être transformé en facture.

- **À éviter :** proposition commerciale, estimation
- **Voir aussi :** Facture (produite à partir d'un devis)

### Expert-comptable

Professionnel qui tient la comptabilité d'une entreprise cliente de Factura et reçoit son export comptable.

- **À éviter :** comptable (ambigu : peut désigner un employé de l'entreprise)
- **Voir aussi :** Export comptable (reçu par l'expert-comptable)

### Export comptable

Fichier des factures et des paiements d'une période, au format attendu par l'expert-comptable.

- **À éviter :** extraction, sauvegarde
- **Voir aussi :** Expert-comptable (destinataire), Facture (contenue dans l'export)

### Facture

Document qui demande à un client le paiement d'une vente et porte une date d'échéance.
Une facture émise ne se modifie plus.

- **À éviter :** note, bon de paiement
- **Voir aussi :** Date d'échéance (portée par la facture), Devis (peut en être à l'origine)

### Facture en retard

Facture émise dont la date d'échéance est dépassée et qui n'est pas payée.

- **À éviter :** impayé (englobe aussi les factures non encore échues), facture échue
- **Voir aussi :** Relance (envoyée pour une facture en retard)

### Gestionnaire

Personne qui émet les devis et les factures d'une petite entreprise et suit leur paiement, en plus d'un autre métier : l'utilisateur principal de Factura.

- **À éviter :** responsable administratif, personne qui émet la facture, utilisateur (désigne tout utilisateur du produit, expert-comptable compris)
- **Voir aussi :** Compte (le gestionnaire y travaille), Relance (partie en son nom)

### Relance

Message envoyé à un client pour lui demander de payer une facture en retard.

- **À éviter :** rappel (désigne ici un rappel interne à l'utilisateur), mise en demeure (acte juridique distinct)
- **Voir aussi :** Facture en retard (motif de la relance), Client (destinataire)

## Modèle conceptuel

```mermaid
erDiagram
    Compte ||--o{ Client : "regroupe"
    Client ||--o{ Devis : "reçoit"
    Client ||--o{ Facture : "reçoit"
    Devis |o--o| Facture : "donne lieu à"
    Facture ||--o{ Relance : "motive si en retard"
```
