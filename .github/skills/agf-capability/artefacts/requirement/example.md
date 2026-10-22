---
id: req-014
type: requirement
title: Relance automatique 7 jours après l'échéance
status: proposed
template_version: 4
kind: functional
provenance: null
slice: null
opportunities:
  - opp-003
features:
  - ftr-002
replaces: null
adrs:
  - adr-003
---

# req-014 · Relance automatique 7 jours après l'échéance

## Requirement

Quand une facture reste impayée 7 jours après sa date d'échéance, le système doit envoyer une relance par e-mail au client destinataire de la facture.
Si le client n'a pas d'adresse e-mail, alors le système doit signaler la facture à l'utilisateur comme « relance non envoyée ».

## Critères d'acceptation

### ac1 · Relance envoyée à J+7

```gherkin
Étant donné une facture émise, non payée, dont la date d'échéance est le 3 mars
Et un client dont l'adresse e-mail est renseignée
Quand on est le 10 mars
Alors le système envoie une relance par e-mail à l'adresse du client
Et la relance mentionne le numéro de la facture, son montant et sa date d'échéance
```

### ac2 · Pas de relance pour une facture payée

```gherkin
Étant donné une facture dont la date d'échéance est le 3 mars
Et un paiement enregistré le 8 mars
Quand on est le 10 mars
Alors le système n'envoie aucune relance pour cette facture
```

### ac3 · Une seule relance automatique par facture

```gherkin
Étant donné une facture impayée déjà relancée le 10 mars
Quand on est le 11 mars
Alors le système n'envoie pas de seconde relance automatique
```

### ac4 · Adresse e-mail manquante

```gherkin
Étant donné une facture impayée dont la date d'échéance est le 3 mars
Mais dont le client n'a pas d'adresse e-mail
Quand on est le 10 mars
Alors le système n'envoie aucune relance
Et la facture est signalée à l'utilisateur comme « relance non envoyée »
```

## Hors périmètre

- Les relances suivantes (J+15, mise en demeure) ne sont pas couvertes par ce requirement.
- Le contenu et le ton du message sont définis par la feature `ftr-002`, pas ici.
