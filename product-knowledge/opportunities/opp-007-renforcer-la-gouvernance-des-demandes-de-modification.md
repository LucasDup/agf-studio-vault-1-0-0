---
id: opp-007
type: opportunity
title: "Renforcer la gouvernance des demandes de modification : séparation des tâches organisationnelle et workflow avancé"
status: dropped
template_version: 2
capabilities:
  - cap-validation
  - cap-demandes-modification
kpis: []
---

# opp-007 · Renforcer la gouvernance des demandes de modification : séparation des tâches organisationnelle et workflow avancé

## Besoin

La Séparation des tâches de la première version interdit seulement d'approuver ce dont on est l'auteur du commit.
Le sponsor reconnaît le risque qui reste : pour une modification appliquée par un développeur d'une squad, un autre développeur de la même squad peut l'approuver ; la mitigation attendue est aujourd'hui une politique interne de la banque, hors du produit.
Il veut que le produit sache exiger un Validateur d'un autre groupe fonctionnel que l'auteur et acheminer chaque Demande de modification vers les bons Validateurs selon son impact, surtout pour les modifications critiques en production.

## Demandes

- **2026-10-14** · CTO (sponsor du produit), banque régulée · PRD de planification, section Growth Features : séparation des tâches organisationnelle paramétrable, avec un Validateur « dans un groupe fonctionnel distinct de l'auteur », « particulièrement attendue » pour les modifications critiques en production. La note de périmètre précise que cette règle « demeure v2 — décision assumée ». [document]
- **2026-10-14** · CTO (sponsor du produit), banque régulée · PRD de planification, section Growth Features : workflow avancé de la Demande de modification en quatre parties : classification automatique de l'impact, acheminement vers les Validateurs adéquats (exemple cité : une modification touchant la sécurité exige la Conformité et le RSSI), détection des dépendances entre demandes, fenêtres de modification configurables. [document]

## Disposition

Abandonnée le 2026-10-20 : le produit est réorienté en agf-studio, une interface de lecture des vaults agf-method ; la demande relevait de la gouvernance de BMAD-IHM, qui n'est plus la direction du produit (inbox/cadrage-agf-studio-2026-10-20.md, section 2).

## Décisions

- **d1** · 2026-10-20 · Passage au statut dropped confirmé : La section Disposition donne la raison.
  - Raison : confirmé par coordinateur
  - Décidé par : coordinateur
