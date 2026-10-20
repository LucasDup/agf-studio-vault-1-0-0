---
id: sty-003
type: story
title: "Le scénario d'export rejette une archive altérée et échoue en nommant OpenSSL quand il manque"
status: dropped
template_version: 3
requirements: [req-002]
depends_on: [sty-001]
role: builder
repositories: [bmad-ihm]
---

# sty-003 · Le scénario d'export rejette une archive altérée et échoue en nommant OpenSSL quand il manque

## Description

Le scénario d'export vérifiable hors du système prouve qu'un octet modifié dans l'archive la fait rejeter par OpenSSL, et échoue en nommant OpenSSL quand l'outil manque, pour `req-002`.

## Critères d'acceptation

- `req-002#ac2` — la totalité du critère
- `req-002#ac3` — la totalité du critère

1. **L'archive d'origine reste acceptée après la vérification de l'archive altérée** (`sty-003#c1`)
   **Étant donné** une archive d'export acceptée par OpenSSL, dont une copie a un octet modifié dans le journal d'approbations
   **Quand** le scénario vérifie la copie altérée puis l'archive d'origine
   **Alors** la copie est rejetée
   **Et** l'archive d'origine est acceptée avec « Verification successful »

## Limites

- À ne pas modifier : la vérification de l'archive d'origine avec la seule clé publique qu'elle contient, sans appeler le produit.
- À ne pas modifier : le scénario ne devient pas ignoré quand la base du banc est joignable.

## Références

- ftr-001 — Contraintes (vérification hors du système) et Terminé quand 3 et 4
- adr-002 — le journal est signé et sa clé publique voyage avec l'export forensique
- `bmad-ihm:frontend/e2e/tests/acr/acr3-forensic-export-verifiable-offline.spec.ts` — scénario d'export vérifiable hors du système
- `bmad-ihm:frontend/e2e/support/openssl-verifier.ts` — appel d'OpenSSL par le banc

## Décisions

- **d1** · 2026-10-20 · Story abandonnée le 2026-10-20 : la feature ftr-001 est abandonnée, le produit est réorienté en agf-studio, une interface de lecture des vaults agf-method ; la chaîne de preuve de BMAD-IHM sort de la direction du produit.
  - Raison : Décision du product owner d'agf-studio, voir inbox/cadrage-agf-studio-2026-10-20.md, section 2, point 4.
  - Décidé par : coordinateur
- **d2** · 2026-10-20 · Passage au statut dropped confirmé : Une décision enregistre pourquoi le ticket est `dropped` (retiré de la feature, ne sera pas corrigé, doublon).
  - Raison : confirmé par coordinateur
  - Décidé par : coordinateur
