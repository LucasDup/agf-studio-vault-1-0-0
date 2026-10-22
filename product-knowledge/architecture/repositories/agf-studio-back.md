---
id: agf-studio-back
type: repository
title: "agf-studio-back"
status: active
template_version: 1
kind: "back end"
---

# agf-studio-back · agf-studio-back

## Contenu

Le back end Spring Boot qui lit le vault et sert l'API HTTP décrite par `contracts/openapi.yaml` (`adr-058`) `[déclaré]` ; il a déjà ses routes de lecture des artefacts `[observé]` (`agf-studio-back:src/main/java/fr/bpifrance/agfstudio/infrastructure/in/web/`, `agf-studio-back:contracts/openapi.yaml`). Remote `https://github.com/sandbox/agf-studio-back.git`, branche `main` (`agf-method/config.toml`).

## Contrats

- `agf-studio-back:contracts/openapi.yaml` : `vaults`, `vault-overview`, `artifact-list`, `artifact`, `artifact-links`, `artifact-history`, `artifact-diff`, `vault-graph`, `artifact-graph`, `decision-log`, `repositories`, `refresh`, `conversations`, `conversation-stream`, `conversation-review`, `space-setup`, `space-progress`, `session`, `spaces`, `space-gitlab-tokens`, `neurones-token`, `neurones-links` ; `vault-graph`, `refresh`, `runs`, `neurones-token` et `neurones-links` restent à écrire (architecture, « Contrats »)
