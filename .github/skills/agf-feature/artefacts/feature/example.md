---
id: ftr-002
type: feature
title: Relances automatiques des factures impayées
status: validated
opportunity: opp-003
budget_days: 10
template_version: 8
slice: null
outcomes: [out-001, out-003]
depends_on: []
---

# ftr-002 · Relances automatiques des factures impayées

## Pourquoi

opp-003 · piste-a : le retard de paiement pèse directement sur la trésorerie des petites entreprises clientes de Factura, et c'est ce que mesure out-001.
La demande se répète depuis quatre mois, sans mesure encore sur la base de factures [déclaré].

## Résultat attendu

Le gestionnaire n'a plus à relancer lui-même : un rappel part seul après l'échéance, et ses clients paient plus souvent à temps.

## Solution

**Dans le périmètre**

- Un rappel par e-mail est envoyé au client d'une facture restée impayée après son échéance.
- Le gestionnaire peut désactiver les rappels pour une facture donnée.
- La personne voit sur la facture quels rappels sont partis, et quand.

**Exclu**

- Les rappels par SMS ou par courrier : l'e-mail suffit pour vérifier l'effet sur out-001.
- Un calendrier de rappels personnalisable par client : un seul rappel suffit pour mesurer l'effet, la suite sera une autre feature.
- Le rapprochement bancaire automatique, qui marquerait la facture payée : la personne la marque payée elle-même, comme aujourd'hui.

**Contraintes et pièges**

- Un rappel ne part jamais pour une facture marquée payée, même si le marquage a lieu le jour de l'envoi.
- Le texte du rappel respecte les mentions légales d'une relance commerciale entre entreprises.

## Évolutions d'interface

| Interface | Fichier | Nature | Story |
|---|---|---|---|
| Message `email.a-envoyer` | email-a-envoyer.json | compatible | sty-004 |

## Terminé quand

1. Sur une facture échue depuis 7 jours et non payée, le client reçoit un rappel, sans action du gestionnaire (req-014#ac1).
2. Une facture marquée payée ne déclenche aucun rappel (req-014#ac2).
3. Le gestionnaire désactive les rappels sur une facture, et le client n'en reçoit plus (req-015#ac1).
4. La fiche d'une facture affiche la date d'envoi de chaque rappel (req-016#ac1).
5. Pendant les trois mois suivant la mise en service, le taux de clients mécontents des relances (out-003) reste sous 2 %.

## Hypothèses

- Les clients destinataires ont une adresse e-mail valide sur la facture, puisque sa saisie est déjà obligatoire [hypothèse].

## Décisions

- **d1** · 2026-09-22 · Un seul rappel, 7 jours après l'échéance, pour cette feature.
  - Raison : c'est le plus petit changement qui permet de mesurer l'effet sur out-001.
  - Alternatives écartées : une séquence de trois rappels (effet non isolable, risque sur out-003).
  - Décidé par : responsable produit
- **d2** · 2026-09-29 · Les e-mails sont envoyés par un service tiers via une file de messages, conformément à adr-003.
  - Raison : la décision d'architecture existe déjà et couvre ce besoin.
  - Alternatives écartées : envoi direct depuis l'application (non retenu dans adr-003).
  - Décidé par : responsable produit, avec l'architecte
- **d3** · 2026-10-02 · Revue contradictoire (revue « risque pour out-003 ») : verdict favorable, la désactivation par facture étant dans le périmètre.
  - Raison : le principal risque est l'irritation des clients relancés à tort.
  - Décidé par : responsable produit
- **d4** · 2026-10-05 · Découpage en stories : le chemin traceur est « rappel à 7 jours » (sty-005), précédé de l'évaluation du service d'envoi (spk-001) ; la désactivation par facture passe en second.
  - Raison : valider d'abord le risque technique le plus incertain.
  - Alternatives écartées : commencer par l'écran d'historique (aucune valeur sans l'envoi).
  - Décidé par : analyste
- **d5** · 2026-10-08 · Aucune relance n'est envoyée pour une facture dont la désactivation a été demandée, quelle que soit la feature qui relance : la règle est reprise dans un nouvel adr (adr-005), qui ne remplace aucun adr (supersedes: null) et cite ftr-002.
  - Raison : une décision à l'échelle du produit, absente de l'architecture, s'y reporte avant que la feature soit `done`, et un adr accepté ne se modifie pas.
  - Alternatives écartées : la garder dans cette feature (les autres features ne la verraient pas).
  - Décidé par : responsable produit, avec l'architecte

## Questions ouvertes

- **q1** · 2026-09-22 · open · Faut-il mettre le gestionnaire en copie ?
  - Posée par : analyste
  - Responsable : responsable produit
  - Bloquante : non
