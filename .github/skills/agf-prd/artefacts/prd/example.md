---
type: prd
title: "Factura"
status: active
template_version: 4
---

# PRD : Factura

## Finalité

Factura aide les petites entreprises françaises à se faire payer à temps, du devis à l'export comptable.
Ce PRD sert de référence aux capabilities, aux features et à l'architecture du produit.

## Vision

Une petite entreprise ne devrait pas avoir à courir après ses clients pour être payée.
Factura prend en charge la chaîne complète, du devis accepté à la facture réglée, et ne demande à l'utilisateur d'intervenir que lorsqu'un client ne paie pas.

Dans deux à trois ans, Factura est l'outil que le gestionnaire d'une petite entreprise ouvre une fois par semaine, et que son expert-comptable consulte directement pour la clôture.
Le produit réussit quand la trésorerie d'une petite entreprise ne dépend plus de la mémoire de son gestionnaire.

## Utilisateurs

- **Gestionnaire d'une petite entreprise** (utilisateur principal) : il émet les devis et les factures en plus d'un autre métier.
  Il veut être payé sans relancer à la main ni se sentir impoli envers ses clients.
  Il a réussi quand une facture échue se règle sans qu'il y pense.
- **Expert-comptable partenaire** (utilisateur secondaire) : il récupère les écritures de ses clients.
  Il veut un export fiable, sans ressaisie.

Non-utilisateurs : les entreprises qui facturent plus de quelques centaines de factures par mois, et celles qui ont besoin d'une comptabilité complète.

## Stratégie

**Diagnostic**

Les petites entreprises perdent de la trésorerie parce que la relance dépend de la mémoire du gestionnaire, qui la repousse par politesse ou par manque de temps.
Les outils existants émettent bien la facture et s'arrêtent là.

**Choix directeurs**

- Faire de la relance automatique le cœur du produit, avant tout enrichissement de l'émission.
- Rester un outil web, au plus près du bureau où se fait l'usage observé.
- S'appuyer sur les experts-comptables comme canal de recommandation plutôt que sur une acquisition payante.

**Ce que nous ne ferons pas**

- Courir après le volume de factures émises : il mesure l'activité, pas la trésorerie.
- Traiter l'encaissement : Factura constate le paiement, il ne le porte pas.

## Périmètre

**Dans le périmètre**

- Établir des devis et les transformer en factures.
- Émettre des factures conformes, avec une date d'échéance.
- Relancer automatiquement les clients dont une facture est échue.
- Exporter les écritures vers les logiciels des experts-comptables.

**Hors périmètre**

- Tenir la comptabilité : l'export alimente le logiciel de l'expert-comptable, il ne le remplace pas.
- Encaisser les paiements : Factura constate le paiement, il ne le traite pas ; à revoir quand l'encaissement sera demandé par plusieurs clients.
- Gérer la paie ou les stocks.
- Application mobile native : reportée, l'usage principal se fait au bureau.

## Ce qui nous différencie

Les outils de facturation existants font bien l'émission et laissent la relance au gestionnaire, qui la fait par courriel depuis sa messagerie, quand il y pense.
Factura traite le paiement à l'échéance comme le résultat à obtenir, pas la facture émise : c'est la relance, et non l'émission, qui structure le produit.
Notre avantage est la vitesse d'exécution et la proximité avec les experts-comptables, pas une technologie propre.

## Outcomes

| Outcome | Rôle | Indicateur | Cible | Échéance |
|---|---|---|---|---|
| out-001 « Les clients de Factura sont payés à l'échéance sans relancer à la main » | north star | v1 · pourcentage, une décimale | 70,0 % | 2027-06-30 |
| out-002 « Part des devis acceptés transformés en facture » | entrée | v1 · pourcentage, une décimale | 60,0 % | 2027-03-31 |
| out-003 « Part de clients mécontents des relances » | garde-fou | v1 · pourcentage, une décimale | ne pas dépasser 2,0 % | permanent |

## Obligations

- Les factures émises portent les mentions obligatoires du code de commerce et du CGI (source : réglementation sur la facturation) [document].
- Les écritures exportées respectent le format des fichiers des écritures comptables fixé par l'administration fiscale [document].

## Décisions

- **d1** · 2026-03-12 · Le produit vise l'encaissement à l'échéance, pas le volume de factures émises.
  - Raison : le paiement à l'échéance est le résultat qui compte pour la trésorerie de nos utilisateurs ; il est suivi par out-001.
  - Alternatives écartées : viser le nombre de factures émises (mesure l'activité, pas la valeur) ; viser le chiffre d'affaires facturé.
  - Décidé par : responsable produit
- **d2** · 2026-03-12 · Factura reste un outil web, sans application mobile native au lancement.
  - Raison : l'usage observé est au bureau, et une application native retarderait la relance automatique, qui est la priorité.
  - Alternatives écartées : application mobile dès le lancement (coût élevé pour un usage marginal) ; application web adaptée aux téléphones, retenue pour plus tard si la demande se confirme.
  - Décidé par : responsable produit
- **d3** · 2026-04-02 · Les relances partent au nom de l'utilisateur, jamais sous l'identité de Factura.
  - Raison : un client répond mieux à une relance qui vient de son fournisseur ; l'identité de Factura augmenterait les plaintes.
  - Alternatives écartées : envoi depuis une adresse Factura (plus simple à mettre en œuvre, mais moins efficace et plus risqué pour la relation client).
  - Décidé par : responsable produit

## Questions ouvertes

- **q1** · 2026-04-02 · open · Faut-il proposer l'encaissement en ligne dans la première année ?
  - Posée par : responsable produit
  - Responsable : responsable produit
  - Bloquante : non
  - À revoir le : 2026-12-15
- **q2** · 2026-04-02 · open · Les experts-comptables veulent-ils un accès direct au produit, ou seulement l'export ?
  - Posée par : responsable produit
  - Responsable : responsable produit
  - Bloquante : non
