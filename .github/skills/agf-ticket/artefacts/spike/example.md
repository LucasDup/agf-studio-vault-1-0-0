---
id: spk-001
type: spike
title: "Le service d'envoi d'e-mails tient-il les relances automatiques de Factura ?"
status: ready
template_version: 3
requirements: [req-014]
depends_on: []
role: architect
---

# spk-001 · Le service d'envoi d'e-mails tient-il les relances automatiques de Factura ?

## Description

Peut-on confier l'envoi des relances à un service d'e-mails tiers, derrière une file de messages (adr-003), en respectant le volume, la délivrabilité et les contraintes du RGPD ?
L'architecture retient ce principe sans avoir choisi de service, et `sty-005` (envoyer une relance 7 jours après l'échéance, `req-014`) ne peut pas être affinée tant que le service, ses limites et son format de message ne sont pas connus.
La réponse nourrit la décision qui remplacera `adr-003` et protège `kpi-003`, car des relances mal délivrées ou en double alimenteraient les plaintes.

## Approche

Durée maximale : trois jours. À la fin, la meilleure réponse disponible est consignée, pas une réponse parfaite.

1. Recherche : comparer deux services d'envoi hébergés dans l'Union européenne et l'envoi par le serveur de messagerie existant, sur les critères qui tranchent : hébergement des données, plafond d'envoi par heure, gestion des rebonds et des désinscriptions, coût pour 50 000 relances par mois.
2. Conception : une note d'une page sur le service retenu, le format du message déposé dans la file et le traitement des échecs et des doublons.
3. Prototype : envoyer 500 relances de test depuis un compte de démonstration, en forçant dix adresses invalides et un doublon, et relever le taux de délivrance et le délai.
4. Validation : le responsable technique accepte le service et la note ; le responsable produit accepte le traitement des rebonds et des désinscriptions.

Réponse suffisante : un service est retenu, 98 % des relances de test sont délivrées en moins de cinq minutes, et les rebonds, désinscriptions et doublons ont un traitement défini.

## Critères d'acceptation

1. **Les trois options sont comparées sur les critères qui tranchent**
   Vérification : le tableau de comparaison est dans la note de conception, jointe à ce spike
2. **Le prototype envoie les 500 relances de test et traite les adresses invalides et le doublon**
   Vérification : la trace d'exécution du prototype, avec taux de délivrance et délai, est jointe à ce spike
3. **La réponse et ses conséquences sont consignées là où les tickets en attente la trouveront**
   Vérification : une nouvelle décision qui remplace `adr-003` est acceptée, et `ftr-002` la cite
4. **Les personnes qui doivent l'accepter l'ont fait**
   Vérification : le responsable technique et le responsable produit sont cités par rôle dans la décision de `ftr-002`, avec la date

## Références

- ftr-002 : relances automatiques des factures impayées
- adr-003 : envoi des e-mails par un service tiers via une file de messages
- req-014 : envoyer une relance 7 jours après l'échéance

## Questions ouvertes

- **q1** · 2026-09-29 · open · Le volume visé est-il bien de 50 000 relances par mois ?
  - Posée par : analyste
  - Responsable : responsable produit
  - Bloquante : non
- **q2** · 2026-09-29 · open · Les relances partent-elles du domaine du client ou de celui de Factura ?
  - Posée par : analyste
  - Responsable : responsable produit
  - Bloquante : non
