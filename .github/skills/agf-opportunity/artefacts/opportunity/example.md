---
id: opp-003
type: opportunity
title: "Relances automatiques par e-mail des factures impayées"
status: exploring
horizon: next
template_version: 5
capabilities:
  - cap-relances
  - cap-facturation
outcomes:
  - out: out-001
    delta: "Moins de factures payées en retard, de l'ordre de dix points en six mois"
---

# opp-003 · Relances automatiques par e-mail des factures impayées

## Besoin

Quand une facture est échue et que le client n'a pas payé, je veux que Factura le relance par e-mail à ma place, afin de ne plus y passer une heure par semaine ni de relancer trop tard.

Les gestionnaires de petites entreprises relancent aujourd'hui à la main, par e-mail ou par téléphone, quand ils y pensent.
Relancer plus tôt et de façon régulière raccourcirait les retards de paiement [hypothèse].

## Demandes

- **2026-06-12** · Responsable administrative, agence de communication (5 salariés) · entretien client : « Je passe une heure par semaine à écrire des mails de relance, et j'oublie toujours les mêmes clients. »
- **2026-06-30** · Gérant, entreprise de plomberie (3 salariés) · support : « Est-ce que l'appli peut relancer toute seule quand une facture n'est pas payée ? »
- **2026-07-21** · Experte-comptable, cabinet partenaire (12 clients sur Factura) · réunion partenaires : « Mes clients paient en retard, ils aimeraient un rappel automatique sans que je m'en mêle. »
- **2026-08-27** · Responsable administrative, bureau d'études (8 salariés) · formulaire de contact : « Un rappel automatique après l'échéance nous ferait gagner du temps. »
- **2026-09-18** · Gérante, boutique de décoration (2 salariés) · entretien client : « Je n'ose pas relancer, un mail automatique et poli m'arrangerait. » Nuance : elle craint que la relance froisse ses clients fidèles.

**Échéance déclarée :** v2 [déclaré]

## Ampleur

- **Portée :** les gestionnaires de très petites entreprises et les cabinets comptables partenaires, cinq organisations en quatre mois.
- **Fréquence :** chaque fin de mois, à chaque facture échue.
- **Gravité :** les retards de paiement s'allongent et la relance, quand elle a lieu, arrive trop tard [hypothèse].
- **Preuve :** cinq demandes indépendantes, dont celle d'un cabinet partenaire (voir Demandes).

## Pistes

- **piste-a** : une relance automatique par e-mail, à un délai fixe après l'échéance.
- **piste-b** : un rappel au gestionnaire, qui envoie la relance d'un clic.

## Hypothèses et expériences

| Piste | Hypothèse | Expérience | Seuil fixé avant | Résultat |
| --- | --- | --- | --- | --- |
| piste-a | Un délai de sept jours après l'échéance est jugé acceptable par les clients concernés. | Interroger cinq clients demandeurs sur le délai d'une première relance. | Au moins quatre clients sur cinq acceptent sept jours ou moins. | |
