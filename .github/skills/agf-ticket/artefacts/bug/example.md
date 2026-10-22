---
id: bug-002
type: bug
title: "L'échéance d'une facture datée du 31 est décalée d'un mois"
status: ready
template_version: 3
severity: P2
requirements: [req-009]
depends_on: []
---

# bug-002 · L'échéance d'une facture datée du 31 est décalée d'un mois

## Description

Quand une gestionnaire de petite entreprise émet une facture datée du 31 avec un délai de paiement de 30 jours, l'échéance affichée est trop tôt de deux jours.
La facture apparaît en retard alors que le client est encore dans les délais, ce qui fausse les relances et le suivi des paiements.
Sévérité P2 : l'échéance peut être corrigée à la main, mais seulement après coup.
Risque faible : le calcul de l'échéance est isolé et utilisé à un seul endroit de la facturation.

## Reproduction

1. Environnement de production, navigateur Chrome récent, compte de test dans `cap-facturation`.
2. Créer une facture datée du 31 janvier 2026, délai de paiement « 30 jours ».
3. Valider la facture et lire l'échéance sur l'aperçu PDF et dans la liste des factures.
4. Obtenu : échéance au 28 février 2026. Attendu : 2 mars 2026 (31 janvier + 30 jours).
5. Une facture datée du 31 mars 2026 avec le même délai donne bien le 30 avril 2026 : seul le passage par février est faux.

Un client a signalé le cas par le support (organisation cliente : cabinet de conseil de 6 personnes).

## Hypothèse de cause

Le calcul semble ajouter « un mois calendaire » quand le délai vaut 30 jours, puis ramener la date au dernier jour du mois d'arrivée.
Le défaut est probablement dans ce calcul d'échéance et non dans l'affichage, puisque l'aperçu PDF et la liste montrent la même date.

## Critères d'acceptation

1. **Le comportement attendu est respecté**
   **Étant donné** une facture datée du 31 janvier 2026 avec un délai de paiement de 30 jours
   **Quand** la facture est validée
   **Alors** l'échéance est le 2 mars 2026, conformément à req-009#ac1
2. **Des tests couvrent la condition trouvée et corrigée**
   **Étant donné** la suite de tests de la facturation
   **Quand** elle s'exécute
   **Alors** un test qui échoue avant la correction et passe après couvre une facture du 31 janvier, et un test couvre une facture du 30 janvier
3. **Ou : aucun changement n'est nécessaire, preuve à l'appui**
   **Étant donné** la reproduction
   **Quand** elle est exécutée sur le code actuel
   **Alors** l'échéance est déjà le 2 mars 2026, ou le signalement était erroné, avec la preuve consignée dans une décision ; ce critère remplace 1 et 2

## Références

- req-009, section Échéance de la facture
- Signalement du support, pièce jointe « capture-echeance.png »

## Décisions

- **d1** · 2026-10-05 · Le correctif ne modifie pas les échéances des factures déjà émises ; leur correction est un sujet à part.
  - Raison : corriger des factures émises touche la comptabilité des clients et demande sa propre analyse.
  - Décidé par : responsable produit

## Questions ouvertes

- **q1** · 2026-10-05 · open · Faut-il lister les factures déjà émises touchées par le défaut, pour prévenir les clients concernés ?
  - Posée par : analyste
  - Responsable : responsable produit
  - Bloquante : non
