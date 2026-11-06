merge

# R5b review: sty-135 back (build/sty-135-graphe-global, 905d853...875c911)

Acceptance verdict: PASS. Deciding criterion: sty-135#c1 / req-023 ac1-ac7, ac9-ac12 are met and every `proves` is green. No P0/P1. Two P2, one P3. Steelman: the adapter copies the progress reader's one-revision discipline faithfully, reuses ArtifactGraph.Node/Edge (so the front's NodeResponse/EdgeResponse shape is identical to the local graph), and the projection is small and deterministic.

## Gates (run by me)
- `AGF_REPORTS_DIR=<wt>/reports/R5b bash ci/unit`: exit 1; `Tests run: 1935, Failures: 1, Errors: 0, Skipped: 23`; the single failure is `LocalEvolutionGitTest.theTokenReachesGitOnlyThroughTheAskpassChannelAndNowhereElse` (bug-007). Nothing else fails, so OpenApiContractTest and ContractCoverageTest (inside this suite) pass with the new operation.
- `ci/build`: exit 0, BUILD SUCCESS.
- `ci/contract` not run (known missing `yq`, per coordinator).
- Real vault, projection only: I ran the real `agf-method links artefacts` (0.26 s) and `links graph` (0.33 s) on ~/dev/work/agentic-factory/sandbox/agf-studio-vault and fed the outputs to `AgfMethodVaultGraphAdapter.project` (compiled against target/classes). Result: 412 nodes (0 missing: no dangling frontmatter target today), 748 edges, 0 self edges, projection 33 ms, serialized graph 117 667 bytes. A python recount of frontmatter, non-self rows gives 748 rows, 748 pairs, 0 targets outside the inventory, 0 artefacts with `error`: it matches. Sample node `{"key":"adr-001","type":"adr","title":"...","status":"accepted","family":null,"missing":false}`; sample edge `{"source":"adr-028","target":"adr-024","fields":["supersedes"]}`. NOT run: the HTTP endpoint end to end, the limiter, the lease and the fingerprint on the real vault (those are covered only by stubbed tests). Expected ~700 edges: 748 fits.

## Front contract check (13f463f)
- Envelope `DataResponse<GraphResponse>` -> `{data:{revision,nodes,edges}}`; node fields key,type,title,status,family,missing and edge fields source,target,fields reuse `ArtifactGraphController.NodeResponse/EdgeResponse` (VaultGraphController.java:23-35). Null type/title/status/family on missing nodes serialize as the local graph's do.
- `Cache-Control: no-store` set (VaultGraphController.java:27) and asserted (VaultGraphApiTest:84).
- 503: ApiExceptionHandler.java:116-122 emits status 503, `code: vault-graph-unavailable`, title "Graphe indisponible", `Retry-After: 1`, plus `reference`; asserted in VaultGraphApiTest:102-109. Detail names only the vault name: no path, token or exception text. 422 `not-a-vault` and 404 asserted (VaultGraphApiTest:114-117).

## Findings

### P2-1 Limiter refusals on the vault graph are logged at ERROR with a stack, unthrottled
- Criterion: brief "one new branch beside the artifact-graph-unavailable one"; consistency with the local graph's refusal handling.
- Location: ApiExceptionHandler.java:116-122 versus :113 (`refused(...)`) and :215-234.
- Evidence: the new branch calls `problem(...)` with `warning=false`, so a 5xx goes to `LOG.error("Erreur {} [{}]", code, reference, cause)` (:229-231). The local graph uses `refused(...)`, which logs one throttled line for a queue-full or deadline refusal (:252-262). `VaultGraphUnavailableException` carries no `limiterRefusal()`. Under load (a whole-vault read is heavier than a local one; 4 slots, queue 16) each refused request writes a full stack at ERROR.
- Remedy: give the exception the same limiter-refusal classification and route it through `refused`, or at least log as a warning.
- Not a blocker: the response itself is correct; this is log noise and a diagnosability difference.

### P2-2 The limiter-refusal paths of the new service have no test of their own
- Criterion: the plan's proves cover timeout and failure but the brief asks for 503 + Retry-After on queue-full and deadline.
- Location: GetVaultGraphServiceTest.java (only a generic `IllegalStateException` and a 100 ms timeout), GetVaultGraphService.java:46-50 (the `RejectedExecutionException` branch).
- Evidence: I searched the new tests for RejectedExecution or a full executor or limiter queue: none. The timeout branch and generic failure branch are exercised; the executor-rejection branch is not.
- Remedy: add one service test with a rejecting executor expecting `VaultGraphUnavailableException`.

### P3 Lease and cancellation notes (no action required)
- The read lease is taken on the worker thread and closed by try-with-resources on the same thread (AgfMethodVaultGraphAdapter.java:56-72), as `ReadCloneLocks.read` requires (closing from another thread throws). It is released on every path: success, the second mismatch, exceptions, InterruptedException. `limiter.execute` runs under the held lease (nested `child` retains it). Tested only with stubs.
- `CompletableFuture.cancel(true)` does not interrupt the worker (GetVaultGraphService.java:57,61), so a timed-out read keeps its lease until the next `checkDeadline`/limiter deadline throws. Bounded by the shared deadline, and the same pattern exists in GetArtifactGraphService. Not a defect.

## Probed and sound
- Archunit freeze (commit 875c911, `src/test/resources/archunit/6327d250-...`): three lines added, identical in kind to those already frozen for GetArtifactGraphService, GetArtifactLinksService, GetVaultActivityService and others (the service is `@Service`, `@Autowired` constructor, `@Qualifier` on the Executor parameter). Pre-existing pattern; the new service follows the existing local-graph shape, so no violation avoidable without diverging from neighbours. Not a finding.
- Fingerprint before and after both reads, one re-read, second mismatch -> `IllegalStateException` -> `VaultGraphUnavailableException` (adapter :55-66); tests at AgfMethodVaultGraphAdapterTest:211 and :231. The returned graph is always from the attempt whose fingerprint matched: never mixed.
- 16 MiB cap (:83) and `version == 1` (:87-89) as in the progress reader. `kind != "frontmatter"` rows skipped (ac12, test :198). Duplicate (source,target,field) deduplicated by `TreeSet`. Self-links dropped before missing-node creation (ac11), so a self-cited absent ID creates no node. Reciprocal pair -> two edges (ac10). Empty inventory -> empty nodes/edges, 200 (ac6, test :157). Artefact `error`, duplicate key and source outside the inventory -> unavailable (coordinator's acceptance). Nodes sorted by key, edges by TreeMap order source then target.
- `NotAVault` (no `agf-method` dir) -> 422 passthrough in the service (:52-54); unknown vault -> 404.
- Untouched list respected: `git diff --stat` shows no change to GetArtifactGraphService, ArtifactGraphController, AgfMethodProgressReader, domain/gitlab, infrastructure/runtime, infrastructure/auxiliary or pom.xml. non_goals respected (no POST/UUID, no filters, no front). It reuses the package-private statics `AgfMethodProgressReader.fingerprint/checkDeadline` without editing that file.
- Frozen-store hygiene: `git status` in the worktree shows only my untracked `reports/` (from AGF_REPORTS_DIR); delete it if undesired.

## What would change the verdict
Nothing here blocks. A defect in the real limiter/lease/fingerprint path on the real vault (not exercised by me) would raise it; P2-1 and P2-2 are fix-when-convenient.
