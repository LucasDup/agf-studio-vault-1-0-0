# Report 05-sty-135-back · GET /api/v1/vaults/{vault}/graph returns the whole vault graph in one read

- **Brief:** 05-sty-135-back
- **Outcome:** `GET /api/v1/vaults/{vault}/graph` answers `{data:{revision,nodes,edges}}` (sorted, merged, missing nodes, 503 `vault-graph-unavailable` with `Retry-After`, 422 `not-a-vault`), documented in `contracts/openapi.yaml`. `ci/unit` fails only on the named bug-007 test; `ci/build` 0; `ci/contract` exit 2 (`yq introuvable`, tool absent on this Mac).
- **Commits:** `build/sty-135-graphe-global` on `repositories/agf-studio-back-wt/sty-135-graphe-global`: see the log below; nothing merged or pushed; worktree clean: yes

Commits (oldest first): 8ed8ae1 Read the whole vault graph from the method in one revision (sty-135); f3b113e Serve the vault graph with a 6 s budget and a 503 when unavailable (sty-135); then "Expose GET /vaults/{vault}/graph and describe it in the contract (sty-135)" and "Freeze the vault graph service among the application's adr-012 exceptions (sty-135)" (hashes in the reply).

## Evidence

| Command | Result |
|---|---|
| `sh ./mvnw test -Dtest='VaultGraphApiTest,OpenApiContractTest,ContractCoverageTest,AgfMethodVaultGraphAdapterTest,GetVaultGraphServiceTest'` | `Tests run: 51, Failures: 0, Errors: 0, Skipped: 0` |
| `ci/unit` (subshell form), final run | `$?=1`; `Tests run: 1935, Failures: 1, Errors: 0, Skipped: 23`; the one failure is `LocalEvolutionGitTest.theTokenReachesGitOnlyThroughTheAskpassChannelAndNowhereElse` (bug-007) |
| `ci/build` | `$?=0` |
| `ci/contract` (once) | `$?=2`, last line `yq introuvable` (missing tool, not the tag gap); contract proven by `OpenApiContractTest` (33) and `ContractCoverageTest` (1) |

## Tests per criterion

| Criterion | Test |
|---|---|
| req-023#ac1, ac3 | `AgfMethodVaultGraphAdapterTest.should_answer_one_node_per_artifact_sorted_by_key` |
| ac2, ac10 | `...should_answer_one_edge_per_oriented_pair_sorted` |
| ac4 | `...should_mark_an_absent_target_as_missing_once` |
| ac5 | `...should_merge_fields_of_the_same_pair` |
| ac6 | `...should_answer_an_empty_graph_for_an_empty_vault` |
| ac7 | `...should_be_unavailable_when_the_read_fails`, `GetVaultGraphServiceTest.should_be_unavailable_on_failure_or_timeout`, `VaultGraphApiTest.should_answer_503_with_retry_after_when_the_read_fails` |
| ac11 | `...should_drop_self_citations` |
| ac12 | `...should_ignore_body_citations` |
| sty-135#c1 | sorting/revision above; `should_reread_once_when_the_revision_changes_then_give_up`, `should_answer_after_one_reread`, `should_refuse_a_folder_that_is_not_a_vault`; `VaultGraphApiTest` (3); `OpenApiContractTest.describesVaultGraphRoute` |

## Findings that changed the plan

1. `ArchitectureRulesTest.application_depends_only_on_domain` uses a frozen violation store; the new `@Service` needed its 3 lines appended to `src/test/resources/archunit/6327d250-...` (same as `GetArtifactGraphService`). Done in its own commit.
2. `ArtifactGraph.Node`/`Edge` fit exactly and are reused (`VaultGraph` holds `revision` + those lists). An artefact with `error` set makes the graph unavailable, as the progress reader does. A frontmatter link whose source is not in the inventory also makes it unavailable. The read lease is thread-bound, so the adapter takes `ReadCloneLocks.read` on the worker thread (as the progress reader does), not the service. The adapter reuses the package-private `fingerprint`/`checkDeadline` of `AgfMethodProgressReader` without changing it.
3. First `ci/unit` also failed `AuxiliaryResolutionTest.aHundredConflictingFilesAreReadInPagesWellInsideTheThreeSecondBudget` (COMPLETED expected, UNKNOWN; 30 s) and passed on the second run with the same parameters: flaky, unrelated to this change.

## Limitations

- No live run of the endpoint on this vault, so no measured response size (the CLI itself measured 407 artefacts / 743 frontmatter rows, 0.5 s).
- Limiter-refusal logging (as `artifact-graph-unavailable` has) is not replicated; a plain 503.
- `ci/contract` could not run (`yq` absent).

## Feedback

- `ci/contract` needs `yq` and `oasdiff` installed on the dev Mac.

Sample (from `VaultGraphApiTest` data):
node `{"key":"ftr-901","type":null,"title":null,"status":null,"family":null,"missing":true}`, `{"key":"req-001","type":"requirement","title":"Un","status":"proposed","family":"upcoming","missing":false}`
edge `{"source":"req-001","target":"ftr-901","fields":["depends_on","features"]}`

Outcome: answered
Report status: complete
