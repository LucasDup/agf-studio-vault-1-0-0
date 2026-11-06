# Plan 05-sty-135-back · GET /api/v1/vaults/{vault}/graph (sty-135#c1, req-023)

Worktree `repositories/agf-studio-back-wt/sty-135-graphe-global`, branch `build/sty-135-graphe-global`.

1. Adapter + domain: `VaultGraph` (reusing `ArtifactGraph.Node`/`Edge`, which fit), `VaultGraphPort`, `AgfMethodVaultGraphAdapter` (`links artefacts` then `links graph` under the limiter, fingerprint before/after, one re-read, frontmatter rows only, missing nodes, merged sorted edges, no self-links).
   proves: `sh ./mvnw -q test -Dtest=AgfMethodVaultGraphAdapterTest` green (tags req-023#ac1,2,4,5,6,7,10,11,12 and sty-135#c1 sorting/revision).
2. Service: `GetVaultGraphUseCase` + `GetVaultGraphService` (6 s deadline, read lease, bounded executor, any failure except NotAVault/VaultNotFound -> `VaultGraphUnavailableException`) and the 503 `vault-graph-unavailable` branch in `ApiExceptionHandler`.
   proves: `-Dtest=GetVaultGraphServiceTest` green.
3. Controller + contract: `VaultGraphController`, `openapi.yaml` path `getVaultGraph` and schemas `VaultGraph`, `VaultGraphNode`, `VaultGraphEdge`.
   proves: `-Dtest=VaultGraphApiTest,OpenApiContractTest,ContractCoverageTest` green; then `ci/unit`, `ci/build`, `ci/contract` once.

non_goals (Limites): ftr-016's asynchronous contract (`vault-graph.yaml`: POST/UUID, projection, retention); the local graph of one artefact (req-022); filters; rights of the shared slice (req-023#ac8); the front. Untouched files: `GetArtifactGraphService`, `ArtifactGraphController`, `AgfMethodProgressReader`, `domain/gitlab/**`, `infrastructure/runtime/**`, `infrastructure/auxiliary/**`, `pom.xml`.
