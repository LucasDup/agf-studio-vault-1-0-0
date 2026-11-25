---
id: ftr-018
type: feature
title: Vérifier les garanties de sécurité et de qualité avant mise à disposition
status: draft
template_version: 8
slice: null
budget_days: null
opportunity: null
outcomes: []
depends_on: []
---

# ftr-018 · Vérifier les garanties de sécurité et de qualité avant mise à disposition

## Pourquoi

Les non-functional requirements actifs ont des seuils et des vérifications, mais aucune feature ne porte leur preuve transversale [document].

## Résultat attendu

L'équipe dispose des preuves reproductibles des seuils de qualité et des écarts encore ouverts avant chaque mise à disposition.

## Solution

**Dans le périmètre**

- Vérification des en-têtes, du chiffrement des connexions et des refus de certificat.
- Mesure des délais de page et de conversation ; vérification automatique et manuelle de l'accessibilité.
- Sonde et rapport de disponibilité sur le profil partagé.

**Exclu**

- L'isolation et la persistance du runtime sont réalisées par ftr-015, puis restent des contrôles de régression.

**Contraintes et pièges**

- Les droits de l'espace et les décisions d'architecture en vigueur s'appliquent.
- Les seuils des requirements cités ne sont pas remplacés par le seul succès des tests unitaires.

## Évolutions d'interface

Les interfaces concernées seront précisées par l'Architect avant le découpage ; aucune compatibilité n'est supposée acquise.

## Terminé quand

1. Chaque réponse et chaque connexion satisfont req-034 et req-035 ou un écart explicitement arbitré reste visible.
2. Les mesures de chargement et de conversation satisfont les seuils de req-037 et req-039 sur les parcours et conditions qu'ils définissent.
3. Les parcours passent la vérification automatique et l'audit clavier et lecteur d'écran de req-038.
4. La sonde et le rapport mensuel démontrent le seuil partagé de req-040 ; une mesure locale n'en tient pas lieu.

## Questions ouvertes

- **q1** · 2026-11-01 · open · Comment résoudre la contradiction entre le TLS obligatoire y compris en local de req-035 et les connexions locales décrites par adr-025, avant de déclarer cette garantie satisfaite ?
  - Posée par : exécution headless
  - Responsable : Architect
  - Bloquante : oui
