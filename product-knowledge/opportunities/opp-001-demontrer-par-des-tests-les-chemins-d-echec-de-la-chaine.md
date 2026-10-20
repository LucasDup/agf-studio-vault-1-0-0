---
id: opp-001
type: opportunity
title: "Démontrer par des tests les chemins d'échec de la chaîne de preuve et combler les trous de couverture"
status: dropped
template_version: 2
capabilities:
  - cap-journal-preuve
  - cap-audit
  - cap-nfr
kpis: []
---

# opp-001 · Démontrer par des tests les chemins d'échec de la chaîne de preuve et combler les trous de couverture

## Besoin

La revue de code a laissé de côté plusieurs comportements qu'elle juge « probablement corrects mais non démontrés » : la chaîne de preuve (journal d'approbations, export forensique) n'a pas de test pour ses échecs, et certains contrôleurs ou composants n'ont aucun test au niveau où le risque se situe.
L'équipe de développement veut que ce qui protège la preuve soit prouvé par des tests, pas seulement relu.
Ces trous deviennent un sujet pour le sponsor dès que la Direction des Risques et de la Conformité ou un Auditeur demande ce qui est vérifié [hypothèse].

## Demandes

- **2026-09-10** · Revue de code (développement), BMAD-IHM · revue de code, Story 4.1 : « Aucun test ne simule `VaultTemplate` indisponible/en timeout pendant `EventLogWriter.logAndReturn()` ou le backfill ; le comportement […] est probablement correct mais non démontré. » [document]
- **2026-09-10** · Revue de code (développement), BMAD-IHM · revue de code, Story 4.1 : « Aucun test ne simule un crash à mi-parcours (ex. Vault qui échoue sur l'entrée 5000/10000) suivi d'un redémarrage » du backfill du hachage chaîné, pourtant conçu pour être relançable. [document]
- **2026-09-10** · Revue de code (développement), BMAD-IHM · revue de code, Story 4.3 : le test de la capture de snapshot « prouve AC3 au niveau service+DB mais pas le déclenchement complet depuis un vrai événement webhook HTTP » (test bout-en-bout encore ouvert). [document]
- **2026-09-10** · Revue de code (développement), BMAD-IHM · revue de code, Story 4.5 : le filtre `validationStatus` du service d'artefacts n'a aucun test unitaire, et le rendu fenêtré du défilement virtuel « n'est pas vérifiable sous jsdom », vérifié à la main seulement ; la configuration WireMock partagée de `AuditorForensicCockpitControllerTest` est qualifiée de fragile. [document]
- **2026-09-10** · Revue de code (développement), BMAD-IHM · revue de code, Story 4.6 (confirmée par la seconde revue de la Story 4.7) : « `ForensicExportController` n'a aucun test dédié au niveau contrôleur » ; rien ne prouve qu'un Auditeur hors du périmètre du projet reçoit un 403, ni qu'un claim de groupes absent ne casse pas l'appel. [document]
- **2026-09-11** · Revue de code (développement), BMAD-IHM · revue de code, Story 4.9 : le test de bascule T2 « ne contrôle que l'accessibilité du bucket WORM répliqué et le nombre d'objets, jamais la fraîcheur de la réplication » (prérequis documenté : retard de réplication inférieur à 5 minutes). [document]
- **2026-09-22** · Revue de code (développement), BMAD-IHM · revue de code, Story 5.1 : « Aucun test ne vérifie l'enregistrement du bean `SystemLogRetentionPurgeScheduler`/`RetentionSchedulingConfig` dans le contexte Spring » ; risque jugé faible. [document]
- **2026-09-23** · Revue de code (développement), BMAD-IHM · revue de code, Story 5.4 : la page « À propos » et sa section EULA n'ont « jamais eu de test E2E depuis [leur] création ». [document]

## Disposition

Abandonnée le 2026-10-20 : le produit est réorienté en agf-studio, une interface de lecture des vaults agf-method ; la demande relevait de la gouvernance de BMAD-IHM, qui n'est plus la direction du produit (inbox/cadrage-agf-studio-2026-10-20.md, section 2).

## Décisions

- **d1** · 2026-10-20 · Passage au statut dropped confirmé : La section Disposition donne la raison.
  - Raison : confirmé par coordinateur
  - Décidé par : coordinateur
