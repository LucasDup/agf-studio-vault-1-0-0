# Repository checklist

Findings are reported to the user in French.
Run when a repository is declared, at every update, and when it is retired.
The architect's principles add to this list.

## Structure (deterministic, mirrored in `artefact.toml`)

- [ ] Frontmatter has `id`, `type: repository`, `title`, `status`, `template_version`, `kind`, in this order.
- [ ] `id` is the repository's declared name in lowercase, with no number, and the file is `product-knowledge/architecture/repositories/<id>.md`.
- [ ] `id` is a `[[repositories]]` name of `agf-method/config.toml` (a warning when it is not declared; external mode only).
- [ ] `status` is `active` or `retired`, and the change follows an allowed transition.
- [ ] `kind` is free text or `null`; `acceptance` is the one value the scripts read.
- [ ] The first heading is `# <id> · <titre>`; the sections follow the template order: Contenu, Pile, Contrats, Intégration continue, Tests; an omitted optional one has no empty header.
- [ ] Every contract path is `<repo>:<path>`, never a bare path or a URL to a branch.
- [ ] No template comment, no unresolved placeholder (`<…>`).

## Content (judgment)

- [ ] **Contenu in one line.** It says what the repository holds, not how it works.
- [ ] **Contracts match the architecture.** Each contract listed is a row of the architecture's « Contrats » that names this repository as its owner, and the path was checked in the repository when it is reachable.
- [ ] **Stack by name.** No version here: versions are in « Pile technique ».
- [ ] **CI and tests are entry points.** Commands that exist, not a description of the pipeline.
- [ ] **Acceptance.** A repository marked `acceptance` holds acceptance tests only; a product with none is not asked for one.
- [ ] **Language and vocabulary.** French, the product glossary's terms, people by role only.

## Gates (what a status requires)

### → active

A repository starts `active`, so no transition evaluates these lines: `check.py` does, on every `active` repository file (`file-name`, `repository-undeclared`, `repository-placeholder`).

- [ ] The ID is the file name and a declared repository.
- [ ] No placeholder or template comment is left.
- [ ] Contenu says in one line what the repository holds; the contract paths were checked.

### active → retired

- [ ] The name is no longer declared in `agf-method/config.toml`.
- [ ] No story that is not `done` or `dropped` lists the repository.
