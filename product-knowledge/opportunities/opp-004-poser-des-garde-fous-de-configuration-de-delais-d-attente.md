---
id: opp-004
type: opportunity
title: "Poser des garde-fous de configuration, de délais d'attente et de ressources"
status: dropped
template_version: 2
capabilities:
  - cap-administration
  - cap-journal-preuve
  - cap-nfr
kpis: []
---

# opp-004 · Poser des garde-fous de configuration, de délais d'attente et de ressources

## Besoin

Des réglages par défaut, des appels sans délai d'attente et des structures sans limite tiennent aujourd'hui grâce à un contexte favorable (un seul projet, contenu contrôlé, usage interne) et non parce qu'une règle les borne.
L'Admin et l'exploitation veulent que le produit échoue clairement au démarrage, ou se protège, plutôt que de tomber en production sur un mot de passe de développement, un serveur Git lent, un Vault qui ne répond plus ou une mémoire qui grossit.
Aucune de ces situations n'a causé d'incident connu [document].

## Demandes

- **2026-09-10** · Revue de code (développement), BMAD-IHM · revue de code, Story 4.1 : `EventLogConfiguration.eventLogDataSource()` retombe sur un mot de passe de développement si `EVENT_LOG_WRITER_DB_PASSWORD` n'est pas positionné ; « un oubli en production utiliserait ce mot de passe faible sans échec explicite au démarrage ». [document]
- **2026-09-10** · Revue de code (développement), BMAD-IHM · revue de code, Story 4.3 : `GitContentFetcherAdapter.fetchAndReadBlob()` n'a pas de timeout réseau explicite ; un serveur Git lent « pourrait bloquer le traitement du webhook plus longtemps que souhaitable ». [document]
- **2026-09-10** · Revue de code (développement), BMAD-IHM · revue de code, Story 4.3 : aucune détection explicite de deux captures de snapshot parallèles sur le même événement (idempotence seulement par `ON CONFLICT`) ; « race condition très improbable ». [document]
- **2026-09-10** · Revue de code (développement), BMAD-IHM · revue de code, Story 4.4 : les artefacts dont `project_id` est NULL sont « silencieusement exclus de verifyProject() » ; à surveiller si une migration de données crée de telles lignes. [document]
- **2026-09-10** · Revue de code (développement), BMAD-IHM · revue de code, Story 4.6 : `bundleStorage` est une `ConcurrentHashMap` sans expiration ni limite de taille : « les bundles restent en mémoire jusqu'au prochain redémarrage » ; renvoyé vers la Story 4.8 (limitation de débit de l'export forensique). [document]
- **2026-09-10** · Revue de code (développement), BMAD-IHM · revue de code, Story 4.6 : « aucun timeout/circuit-breaker sur les appels Vault Transit » de l'Export forensique (calcul et export de la clé publique) ; le timeout par défaut de la connexion HTTP s'applique. [document]
- **2026-09-22** · Revue de code (développement), BMAD-IHM · revue de code, Story 5.1 : la table `system_log_pre_partition_backup` (et son équivalent `event_log`) « reste en place indéfiniment sans mécanisme de nettoyage planifié » ; « nécessite une décision d'ops/runbook couvrant les deux tables ». [document]
- **2026-09-23** · Revue de code (développement), BMAD-IHM · revue de code, Story 5.3 : « `infra/envs/{staging,prod}/` (configuration provider/backend racine) n'existe pas, empêchant un `terraform plan/apply` de bout en bout » ; « aucune story n'est actuellement scopée pour ce travail ». [document]

## Disposition

Abandonnée le 2026-10-20 : le produit est réorienté en agf-studio, une interface de lecture des vaults agf-method ; la demande relevait de la gouvernance de BMAD-IHM, qui n'est plus la direction du produit (inbox/cadrage-agf-studio-2026-10-20.md, section 2).

## Décisions

- **d1** · 2026-10-20 · Passage au statut dropped confirmé : La section Disposition donne la raison.
  - Raison : confirmé par coordinateur
  - Décidé par : coordinateur
