---
id: opp-012
type: opportunity
title: "Constituer le dossier de conformité du sponsor : registre des tiers ICT, pré-revue de la Direction des Risques et de la Conformité, sign-off sécurité"
status: dropped
template_version: 2
capabilities:
  - cap-nfr
  - cap-audit
kpis: []
---

# opp-012 · Constituer le dossier de conformité du sponsor : registre des tiers ICT, pré-revue de la Direction des Risques et de la Conformité, sign-off sécurité

## Besoin

Plusieurs engagements du produit ne se livrent pas par du code : ils demandent au sponsor de rédiger, de faire valider ou de mobiliser.
Il s'agit du registre des tiers ICT de l'hébergement, de la pré-revue informelle des Scénarios d'acceptation réglementaires par la Direction des Risques et de la Conformité avant la démonstration, du sign-off d'un responsable de la sécurité sur la chaîne de preuve, et de confirmations auprès de l'équipe IAM et de la Direction.
Sans eux, la démonstration devant la Direction des Risques et de la Conformité et le déploiement large restent sans feu vert.
Aucune source ne donne d'échéance ; le PRD du produit la porte en question ouverte (`prd#q7`).

## Demandes

- **2026-09-23** · Revue de code (développement), BMAD-IHM · revue de code, Story 5.3 : « AC#2 (documentation du registre ICT tiers) n'est pas livrée » ; c'est une « action sponsor déjà annoncée », qui « ne peut pas être corrigée par du code » : le contenu du registre (tenant dédié, plan de sortie, localisation eu-west-3) reste à rédiger et à valider. [document]
- **2026-10-14** · CTO (sponsor du produit), banque régulée · PRD de planification, question ouverte TODO #7 : identifier le RSSI ou l'architecte sécurité ; « sign-off hash-chain + WORM + PKIX nécessaire avant déploiement large. Mobilisation dès le sprint 0 recommandée. » [document]
- **2026-10-14** · CTO (sponsor du produit), banque régulée · PRD de planification, question ouverte TODO #8 : « Pré-revue DRC informelle » environ deux semaines avant la démonstration officielle, pour faire valider le banc de test des scénarios d'acceptation par la Direction des Risques et de la Conformité. [document]
- **2026-10-14** · CTO (sponsor du produit), banque régulée · PRD de planification, question ouverte TODO #9 : confirmer avec l'équipe IAM de la banque la rétention des logs de l'IdP, « 1 an minimum requis pour DORA Art. 16.6 ». [document]
- **2026-10-14** · CTO (sponsor du produit), banque régulée · PRD de planification, question ouverte TODO #10 : confirmer l'engagement de la Direction et d'un audit interne après la première version : « Validateurs métier pour la démo + ≥ 1 audit interne dans les 12 mois utilisant l'export forensique. » [document]

## Disposition

Abandonnée le 2026-10-20 : le produit est réorienté en agf-studio, une interface de lecture des vaults agf-method ; la demande relevait de la gouvernance de BMAD-IHM, qui n'est plus la direction du produit (inbox/cadrage-agf-studio-2026-10-20.md, section 2).

## Décisions

- **d1** · 2026-10-20 · Passage au statut dropped confirmé : La section Disposition donne la raison.
  - Raison : confirmé par coordinateur
  - Décidé par : coordinateur
