---
id: cap-nfr
type: capability
title: Non-functional requirements du produit
status: active
template_version: 3
---

# cap-nfr · Non-functional requirements du produit

## Finalité

**Intention :** Le produit tient, pour tous ses utilisateurs et dans tous ses cas d'usage, les seuils de qualité qui contraignent toute évolution.

**Réussite :** Chaque exigence non-fonctionnelle est mesurée et rapportée, les seuils de performance, de sécurité, de disponibilité, d'accessibilité et de conformité sont atteints et maintenus.

## Frontière

**Inclut :**

- Performance et charge : temps de réponse API, capacité de requêtes, taille de journal, archivage WORM (NFR1-6, NFR23-26).
- Sécurité et chiffrement : authentification OIDC, protection des credentials, chiffrement en transit et au repos (NFR7-15).
- Fiabilité et reprise après sinistre : RTO, RPO, sauvegarde du journal, vérification de chaîne de hash (NFR16-22).
- Accessibilité : normes WCAG 2.1 AA et RGAA 4 pour l'interface utilisateur (NFR27-31).
- Intégrations et observabilité : logs structurés, Prometheus metrics, OpenTelemetry, alertes (NFR32-38).
- Rétention et souveraineté des données : année fiscale, délai légal, données de l'UE `[hypothèse]` (NFR39-44, FR44).
- Qualité de livraison : tests automatisés, couverture de code, scanning de dépendances (NFR45-49).

**N'inclut pas :**

- Toute exigence propre à une seule capability va dans cette capability.
- L'approbation électronique qualifiée : hors périmètre.
- Audit indépendant RGAA : prévu après livraison.

## Provenance

- Code : `bmad-ihm:backend/pom.xml` (Prometheus, OTel, dépendances) `[observé]`
- Code : `bmad-ihm:backend/src/main/resources/application.yml` (configuration Prometheus/OTel) `[observé]`
- Document : `bmad-ihm:_bmad-output/planning-artifacts/audit-rgaa-preliminaire-code-2026-09-07.md` `[document]`
- Code : `bmad-ihm:frontend/src/app/shared/a11y` (directives d'accessibilité) `[observé]`
- Planification : BMAD PRD, NFR1-49, FR44 (2026-10-14) `[document]`

## Décisions

- **d1** · 2026-10-20 · `cap-nfr` est un identifiant réservé, jamais retiré
  - Raison : Le produit aura toujours des exigences non-fonctionnelles ; il n'est jamais retraité ou fermé.
  - Décidé par : analyste
